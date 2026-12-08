#!/usr/bin/env python3
"""Build local mirrors of David A. Wheeler's LinkedIn articles.

The article list comes from ../presentations.html.  A row is an
article when it contains a link to a linkedin.com/pulse/ page plus a
Google Doc URL in the same row, given either as a comment,

    <!-- google-doc: https://docs.google.com/document/d/<ID>/edit -->

or as a visible link to a docs.google.com/document/d/<ID> URL.

For each article this downloads Google's Markdown export (clean text;
its images are downscaled base64 data URIs) and its docx export
(full-resolution images in word/media/, whose file names match the
Markdown image reference names).  The HTML body promotes heading
levels so the doc's top-level sections are H1, because paper.css
numbers H1 as top-level sections and the page header already
supplies the title H1; the stored Markdown keeps the doc's own
levels.  It then writes:

    <slug>.md         cleaned Markdown, kept as the committed source
    <slug>.html       the page, styled by ../paper.css
    images/<slug>/    image files
    index.html        a list of the mirrored articles

It also updates ../presentations.html in place: each built article's
row gets a link to its local mirror, inserted after the row's
LinkedIn anchor when one is not already present.

Only articles whose .md file is missing are downloaded.  Delete a .md
to force a re-download, or run with --force to rebuild everything.
--clean removes all generated files.
"""

import argparse
import html as html_mod
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from io import BytesIO

HERE = os.path.dirname(os.path.abspath(__file__))
PRESENTATIONS = os.path.join(os.path.dirname(HERE), "presentations.html")
IMAGES_DIR = os.path.join(HERE, "images")

USER_AGENT = "dwheeler.com linkedin article mirror (build.py)"

ROW_RE = re.compile(r"<tr>(.*?)</tr>", re.S)
DATE_RE = re.compile(r"<td>([^<]*)</td>")
DATE_OK_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PULSE_RE = re.compile(
    r'<a\s+href="(https://www\.linkedin\.com/pulse/[^"]+)"[^>]*>(.*?)</a>', re.S)
DOC_COMMENT_RE = re.compile(
    r"<!--\s*google-doc:\s*https://docs\.google\.com/document/d/([A-Za-z0-9_-]+)")
DOC_LINK_RE = re.compile(
    r'<a\s+href="https://docs\.google\.com/document/d/([A-Za-z0-9_-]+)')
SLUG_RE = re.compile(r"^[a-z0-9-]+$")
DOC_URL_RE = re.compile(r"docs\.google\.com/document/d/([A-Za-z0-9_-]+)")
H1_RE = re.compile(r"^# +(.+?)\s*$")
IMG_DEF_RE = re.compile(
    r"\[([A-Za-z0-9._-]+)\]:\s*<data:image/([a-z0-9.+-]+);base64,[A-Za-z0-9+/=]+>")
IMG_REF_RE = re.compile(r"(!\[[^\]]*\])\[([A-Za-z0-9._-]+)\]")

PAGE = """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html lang="en-US">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{title}">
<meta name="generator" content="build.py">
<link rel="stylesheet" type="text/css" href="../paper.css">

<body>

<h1 class="title">{title}</h1>
<h2 class="author">David A. Wheeler</h2>
<h2 class="date">{date} (<a href="{pulse_url}">originally posted on LinkedIn</a>)</h2>

{body}
<hr>
<p class="center"><a href="index.html">David A. Wheeler's LinkedIn articles</a></p>

</body>
</html>
"""

INDEX = """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html lang="en-US">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>David A. Wheeler's LinkedIn Articles</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="generator" content="build.py">
<link rel="stylesheet" type="text/css" href="../paper.css">

<body>

<h1 class="title">David A. Wheeler's LinkedIn Articles</h1>
<h2 class="author">David A. Wheeler</h2>

<p>Local mirrors of articles I posted on
<a href="https://www.linkedin.com/in/dr-david-a-wheeler/recent-activity/articles/">LinkedIn</a>;
each page links to the LinkedIn version.</p>

<h1 class="unnumbered">Articles</h1>

<ul>
{entries}
</ul>

</body>
</html>
"""


def fail(msg):
    print(f"build.py: error: {msg}", file=sys.stderr)
    sys.exit(1)


def fetch(url, tries=3):
    last = None
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except Exception as e:
            last = e
            if attempt < tries:
                time.sleep(2 * attempt)
    raise RuntimeError(f"could not download {url}: {last}")


def parse_articles():
    """Return (articles, skipped) from presentations.html."""
    try:
        text = open(PRESENTATIONS, encoding="utf-8").read()
    except OSError as e:
        fail(f"cannot read {PRESENTATIONS}: {e}")
    articles, skipped = [], []
    for m in ROW_RE.finditer(text):
        row = m.group(1)
        pulse = PULSE_RE.search(row)
        if not pulse:
            continue
        date = DATE_RE.search(row)
        date = date.group(1).strip() if date else ""
        title = re.sub(r"\s+", " ", html_mod.unescape(pulse.group(2))).strip()
        url = pulse.group(1).rstrip("/")
        slug = url.rsplit("/", 1)[-1]
        if not SLUG_RE.match(slug):
            skipped.append((title, f"unsafe slug {slug!r}"))
            continue
        doc = DOC_COMMENT_RE.search(row) or DOC_LINK_RE.search(row)
        rec = dict(date=date, title=title, pulse_url=url + "/", slug=slug,
                   doc_id=doc.group(1) if doc else None)
        if doc:
            articles.append(rec)
        else:
            skipped.append((title, "no Google Doc annotation in row"))
    return articles, skipped


def export_url(doc_id, fmt):
    return f"https://docs.google.com/document/d/{doc_id}/export?format={fmt}"


def report_doc(spec):
    """Print a doc's title and whether it is publicly readable."""
    m = DOC_URL_RE.search(spec)
    if not m:
        print(f"{spec}: not a Google Docs document URL")
        return 1
    doc_id = m.group(1)
    req = urllib.request.Request(export_url(doc_id, "markdown"),
                                 method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            final_url = resp.geturl()
            cd = resp.headers.get("Content-Disposition", "")
    except Exception as e:
        print(f"{doc_id}: request failed: {e}")
        return 1
    if "accounts.google.com" in final_url or not cd:
        print(f"{doc_id}: NOT publicly readable (redirects to login)")
        return 1
    title = None
    for part in cd.split(";"):
        if part.strip().startswith("filename*="):
            enc = part.split("=", 1)[1].strip().rsplit("''", 1)[1]
            title = urllib.parse.unquote(enc)
    if title is None:
        m2 = re.search(r'filename="([^"]+)"', cd)
        title = m2.group(1) if m2 else "unknown"
    print(f"{doc_id}: {title}")
    return 0


def download_article(doc_id):
    md = fetch(export_url(doc_id, "markdown")).decode("utf-8").lstrip("\ufeff")
    docx = fetch(export_url(doc_id, "docx"))
    media = {}
    with zipfile.ZipFile(BytesIO(docx)) as z:
        for name in z.namelist():
            if name.startswith("word/media/"):
                media[os.path.basename(name)] = z.read(name)
    return md, media


def process_markdown(md, media, slug):
    """Return (title, cleaned_md, body_md, {ref: media_file}).

    cleaned_md keeps the title H1 and rewrites image references to
    local files; body_md drops the title H1 (it goes into the page
    header).  Raises RuntimeError on a problem that needs a human.
    """
    lines = [l for l in md.split("\n")
             if not IMG_DEF_RE.fullmatch(l.strip())]
    text = "\n".join(lines)
    used = {}
    for _, ref in IMG_REF_RE.findall(text):
        candidates = [f for f in media if os.path.splitext(f)[0] == ref]
        if not candidates:
            raise RuntimeError(
                f"image reference '{ref}' has no matching file in the "
                f"docx media {sorted(media)}")
        used[ref] = candidates[0]

    def replace_ref(m):
        return f"{m.group(1)}(images/{slug}/{used[m.group(2)]})"

    text = IMG_REF_RE.sub(replace_ref, text)
    if "data:image/" in text:
        raise RuntimeError("an image data URI remains in the Markdown; "
                           "only the reference-style form is handled")
    title = None
    for line in lines:
        if line.strip():
            h1 = H1_RE.match(line)
            if not h1:
                raise RuntimeError("first non-blank Markdown line is not an H1 "
                                   f"title: {line[:60]!r}")
            title = h1.group(1).strip()
            break
    if title is None:
        raise RuntimeError("Markdown export is empty")
    body = re.sub(r"^# .*\n", "", text, count=1)
    return title, text, body, used


def promote_headings(body):
    """Promote the body's ATX headings so the top-level sections are
    H1.  paper.css numbers H1 as top-level sections, and the page
    header already supplies the title H1; a doc that uses H2 for its
    sections would otherwise number as "0.1", "0.2", ...  Fenced
    code blocks are left alone."""
    lines = body.split("\n")

    def fence_char(line):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        return m.group(1)[0] if m else None

    def step_fence(line, fence):
        ch = fence_char(line)
        if ch == fence:
            return None
        return ch if fence is None else fence

    first = None
    fence = None
    for line in lines:
        fence = step_fence(line, fence)
        if fence is not None:
            continue
        m = re.match(r"^(#{1,6})\s", line)
        if m:
            first = len(m.group(1))
            break
    if first is None or first == 1:
        return body
    extra = first - 1
    fence = None
    out = []
    for line in lines:
        fence = step_fence(line, fence)
        if fence is None:
            m = re.match(r"^(#{1,6})\s", line)
            if m:
                line = line[extra:]
        out.append(line)
    return "\n".join(out)


def pandoc_convert(md_text):
    pandoc = shutil.which("pandoc")
    if not pandoc:
        fail("pandoc is not in PATH")
    p = subprocess.run([pandoc, "-f", "markdown", "-t", "html5"],
                       input=md_text, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"pandoc failed: {p.stderr.strip()}")
    return p.stdout


def write_atomic(path, data):
    mode = "wb" if isinstance(data, bytes) else "w"
    kwargs = {} if isinstance(data, bytes) else {"encoding": "utf-8"}
    tmp = path + ".tmp"
    with open(tmp, mode, **kwargs) as f:
        f.write(data)
    os.replace(tmp, path)


LINKEDIN_MARKER_PREFIX_RE = re.compile(
    r"^(?:\(\s*LinkedIn\s*\)\s*:?\s*|LinkedIn\s*:\s*)")
LINKEDIN_MARKER_SUFFIX_RE = re.compile(r"\s*\(\s*LinkedIn\s*\)\s*:?\s*$")


def sanitize_title(t):
    """Clean a doc title: remove zero-width characters, strip a
    'LinkedIn' marker (historical forms include '(LinkedIn): X',
    '(LinkedIn) X', 'LinkedIn: X', and 'X (LinkedIn)'), and collapse
    whitespace."""
    t = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", t).strip()
    t = LINKEDIN_MARKER_PREFIX_RE.sub("", t)
    t = LINKEDIN_MARKER_SUFFIX_RE.sub("", t)
    return re.sub(r"\s+", " ", t).strip()


def normalize_title(t):
    return sanitize_title(t).casefold()


def check_doc_title(doc_title, a):
    """Sanitize a doc's H1 and warn if it differs from the canonical
    (presentations.html) title.  Returns the sanitized title."""
    doc_title = sanitize_title(doc_title)
    if normalize_title(doc_title) != normalize_title(a["title"]):
        print(f"  warning: doc title {doc_title!r} differs from the "
              f"canonical title {a['title']!r}; fix the Google Doc's "
              f"title line", file=sys.stderr)
    return doc_title


def build_article(a, force):
    """Build one article.  Returns 'built' or 'uptodate'."""
    md_path = os.path.join(HERE, a["slug"] + ".md")
    html_path = os.path.join(HERE, a["slug"] + ".html")
    img_dir = os.path.join(IMAGES_DIR, a["slug"])
    if not DATE_OK_RE.match(a["date"]):
        raise RuntimeError(f"row date is not YYYY-MM-DD: {a['date']!r}")
    downloaded = False
    if not os.path.exists(md_path) or force:
        if os.path.isdir(img_dir):
            shutil.rmtree(img_dir)
        md, media = download_article(a["doc_id"])
        doc_title, cleaned, body, used = process_markdown(md, media, a["slug"])
        check_doc_title(doc_title, a)
        os.makedirs(img_dir, exist_ok=True)
        for fname in set(used.values()):
            write_atomic(os.path.join(img_dir, fname), media[fname])
        write_atomic(md_path, cleaned)
        downloaded = True
    else:
        cleaned = open(md_path, encoding="utf-8").read()
        if not os.path.isdir(img_dir):
            # Images were lost; re-fetch just the docx for them.
            _, media = download_article(a["doc_id"])
            refs = re.findall(r"\)\(images/%s/([^)]+)\)" % re.escape(a["slug"]),
                              cleaned)
            missing = [r for r in refs
                       if not os.path.exists(os.path.join(img_dir, r))]
            if missing:
                os.makedirs(img_dir, exist_ok=True)
                for r in missing:
                    if r not in media:
                        raise RuntimeError(
                            f"image {r!r} no longer in the docx media")
                    write_atomic(os.path.join(img_dir, r), media[r])
        doc_title = None
        for line in cleaned.split("\n"):
            if line.strip():
                h1 = H1_RE.match(line)
                if not h1:
                    raise RuntimeError("stored Markdown no longer starts "
                                       "with an H1 title")
                doc_title = h1.group(1).strip()
                break
        if doc_title is None:
            raise RuntimeError("stored Markdown is empty")
        check_doc_title(doc_title, a)
        body = re.sub(r"^# .*\n", "", cleaned, count=1)
    # The LinkedIn post's title (the presentations.html row) is
    # canonical, so the page header uses it even if the doc's H1
    # has drifted.
    page = PAGE.format(title=html_mod.escape(a["title"]),
                       date=a["date"], pulse_url=a["pulse_url"],
                       body=pandoc_convert(promote_headings(body)).rstrip())
    write_atomic(html_path, page)
    return "downloaded" if downloaded else "rebuilt"


def clean():
    removed = 0
    for name in os.listdir(HERE):
        if name.endswith((".md", ".html")):
            os.remove(os.path.join(HERE, name))
            removed += 1
    if os.path.isdir(IMAGES_DIR):
        shutil.rmtree(IMAGES_DIR)
        removed += 1
    print(f"removed {removed} generated file(s) from {HERE}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--force", action="store_true",
                    help="re-download and rebuild every article")
    ap.add_argument("--clean", action="store_true",
                    help="remove all generated files and exit")
    ap.add_argument("--titles", nargs="+", metavar="URL",
                    help="report the title of each Google Doc URL and "
                         "whether it is publicly readable, then exit")
    args = ap.parse_args()
    if args.titles:
        rc = 0
        for spec in args.titles:
            rc |= report_doc(spec)
        sys.exit(rc)
    if args.clean:
        clean()
        return
    if not os.path.exists(PRESENTATIONS):
        fail(f"cannot find {PRESENTATIONS}")
    articles, skipped = parse_articles()
    for title, why in skipped:
        print(f"skipped: {title}: {why}")
    if not articles:
        fail("no annotated articles found in presentations.html")
    results, failures = [], []
    for a in articles:
        try:
            what = build_article(a, args.force)
            results.append(a)
            print(f"{a['slug']}: {what}")
        except Exception as e:
            failures.append((a, e))
            print(f"FAILED: {a['title']}: {e}", file=sys.stderr)
    # Regenerate the index from the articles we have pages for.
    have = [a for a in results
            if os.path.exists(os.path.join(HERE, a["slug"] + ".html"))]
    have.sort(key=lambda a: (a["date"], a["title"]), reverse=True)
    entries = "\n".join(
        f'<li>{a["date"]}. <a href="{a["slug"]}.html">{html_mod.escape(a["title"])}</a> '
        f'(<a href="{a["pulse_url"]}">LinkedIn</a>)</li>' for a in have)
    write_atomic(os.path.join(HERE, "index.html"),
                 INDEX.format(entries=entries))
    print(f"index.html: {len(have)} article(s)")
    update_mirror_links(have)
    if failures:
        sys.exit(1)


def update_mirror_links(have):
    """Ensure each built article's presentations.html row links to the
    local mirror.  When a row lacks 'href=\"linkedin/SLUG.html\"',
    insert ' (<a href=\"linkedin/SLUG.html\">local mirror</a>)' after
    the row's LinkedIn anchor and nothing else.  Idempotent."""
    text = open(PRESENTATIONS, encoding="utf-8").read()
    changed = 0
    for a in have:
        slug = a["slug"]
        if re.search(r'href="linkedin/%s\.html"' % re.escape(slug), text):
            continue
        pat = re.compile(
            r'(<a\s+href="https://www\.linkedin\.com/pulse/%s/"[^>]*>.*?</a>)'
            % re.escape(slug), re.S)
        m = pat.search(text)
        if not m:
            print(f"  warning: could not find the LinkedIn anchor for "
                  f"{slug}; did not add its mirror link", file=sys.stderr)
            continue
        frag = m.group(1) + f' (<a href="linkedin/{slug}.html">local mirror</a>)'
        text = text[:m.start(1)] + frag + text[m.end(1):]
        changed += 1
    if changed:
        write_atomic(PRESENTATIONS, text)
        print(f"presentations.html: added mirror link to {changed} row(s)")
    else:
        print("presentations.html: mirror links up to date")


if __name__ == "__main__":
    main()
