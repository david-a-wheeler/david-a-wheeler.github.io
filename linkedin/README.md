# LinkedIn article mirrors

Local mirrors of my LinkedIn (Pulse) articles, served as a static
site. Everything in this directory is generated except `Makefile`,
`build.py`, and this README.

## Source of truth for the article list

`../presentations.html`. Each article is a table row whose Topic cell
holds the link to the LinkedIn post plus a comment with the Google
Doc URL:

    <!-- google-doc: https://docs.google.com/document/d/<ID>/edit -->

Row conventions:
- First cell: posting date, YYYY-MM-DD.
- Link text: the post's exact title. The LinkedIn post is the
  canonical source for the title, and the Google Doc's title line
  (its first line, an H1) should be kept equal to it.
- A `(<a href="linkedin/<slug>.html">local mirror</a>)` link is
  inserted and maintained by the build; do not add it by hand
  (adding it by hand is harmless; the build won't duplicate it).
- The slug is the last path segment of the Pulse URL and names the
  generated files.
- Third cell: a link to the LinkedIn article list, followed by
  `(<a href="linkedin/index.html">mirror</a>)`. The LinkedIn list
  needs a login, so the mirror link gives logged-out readers the same
  list locally.

## Building (from this directory)

    make            build any articles that are missing
    make force      re-download and rebuild everything
    make clean      remove all generated files
    make titles DOCS="URL ..."
                    report each Google Doc's title and whether it is
                    publicly readable (triage new doc URLs with this)

`build.py` (Python 3 standard library plus pandoc) reads
`../presentations.html` and, for each annotated row whose
`<slug>.md` is missing, downloads the doc's Markdown export (clean
text) and docx export (full-size images; the Markdown export's own
images are downscaled base64 data URIs), then writes `<slug>.md`,
`<slug>.html` (styled by `../paper.css`), `images/<slug>/`, and
`index.html`.  It prints a warning when a doc's H1 title differs
from the row's title; fix the doc's title line in that case.
Downloads need the doc shared as "anyone with the link" (viewer);
no login is used.

## Adding a new article (after posting to LinkedIn)

1. Share the doc as "anyone with the link" and check it with
   `make titles DOCS="https://docs.google.com/document/d/<ID>/edit"`.
2. Add a row to `../presentations.html` in date order, per the
   conventions above.
3. Run `make` here. It downloads and builds the article, adds the
   "local mirror" link to the row, and regenerates `index.html`.
4. Review the diff, commit, push.

## Updating an article after the doc changes

Delete the article's `.md` (plus `images/<slug>/` and `<slug>.html`
for a full rebuild) and run `make`.  Local edits to a `.md`
regenerate its page on the next `make`, but any re-download
overwrites them.
