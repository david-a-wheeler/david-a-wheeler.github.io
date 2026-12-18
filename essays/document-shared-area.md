# Document shared area

Printing documents has an annoying problem of inconsistent paper sizes.
The US and Canada use "US letter"; almost everyone else uses A4.

I recommend a solution and a name for it: **document shared area**.
This paper size has width 210 mm (A4's width) and height
279.4 mm (letter's height). These are the smaller values of each.

I'm not the first to think of this, but people keep having to rediscover it,
and there seems to be no standard name for it.
A few reference pages call this the *common area* or the *shared area*.
We propose "document shared area" because it says what the size is for
(documents, not paper in general) and builds on the term those pages use for the
intersection.

## The problem

A4 (210 × 297 mm, ISO 216) and US letter (8.5 × 11 in = 215.9 ×
279.4 mm) are the two dominant paper standards, and neither contains
the other: letter is 5.9 mm wider, A4 is 17.6 mm taller. A document
laid out for one does not fit the other at 100%: printing A4 on letter
scales it down about 6% (height is the limit), letter on A4 about 3%
(width is the limit). "Fit to page" handles that for you, but it
changes every font size, margin, and figure, and not in the same way for all.

No standards body has defined a hybrid to bridge them. Letter is the
everyday standard in the United States and Canada (and in some other
countries in the Americas); most of the rest of the world uses A4
([llion.net](https://www.llion.net/printing/a4-size.html),
[din-formate.info](https://din-formate.info/en/letter-vs-a4/),
[Wikipedia, "Paper size"](https://en.wikipedia.org/w/index.php?title=Paper_size&oldid=1389616535)).

## The size

Set the page to the intersection of the two sheets:

- Width: 210 mm (A4's width, the smaller)
- Height: 279.4 mm (letter's exact height, the smaller)
- In points: 595.28 × 792

The page fits on both papers with nothing scaled: on letter it is
5.9 mm narrower, on A4 17.6 mm shorter. Print viewers and printer
drivers center the smaller page on the larger paper (GNOME's Document
Viewer does this by default), and symmetric margins keep the content
centered on both.

Both numbers are exact, not rounded. The inch has been *defined* as
exactly 25.4 mm since the
[1959 international yard and pound agreement](https://en.wikipedia.org/w/index.php?title=International_yard_and_pound&oldid=1386446727),
so letter's 11 in height is exactly 279.4 mm (and 8.5 in is exactly
215.9 mm); A4's 210 mm width is exact by
[ISO 216](https://en.wikipedia.org/w/index.php?title=International_standard_paper_sizes&oldid=1386553116).
The shared area is the exact intersection of the two standards, one
dimension from each.

Note the asymmetry, which is why the spec is in millimeters: letter is
defined in inches, so its millimeter values come out exact, but A4 is
defined in millimeters, so its inch values are ugly (210 mm = 8.2677 in
and 297 mm = 11.6929 in, both repeating decimals).

## How to set it

Here are examples of how to set it:

- CSS (weasyprint, and browsers that honor `@page`):
  `@page { size: 210mm 279.4mm; margin: 20mm; }`
- LaTeX: `\usepackage[paperwidth=210mm,paperheight=279.4mm,margin=20mm]{geometry}`
- LibreOffice, Microsoft Word, Google Docs, InDesign: custom page size, 210 × 279.4 mm.
- PDF: export without a forced paper size; the MediaBox carries the
  size, and the recipient's viewer centers it.

The exact value is easy to enter: 279.4 mm = 27.94 cm = 11 in are the
same number. If you prefer a rounder figure, round *down*, never up:
any width above 210 mm won't fit A4, and any height above 279.4 mm
won't fit letter at 100%. The tempting 21 × 28 cm is 280 mm tall, 0.6 mm
too tall for letter. Rounding down (e.g., 210 × 279 mm) stays safe.

## Margins

Keep at least 20 mm margins on all sides.
[din-formate.info](https://din-formate.info/en/letter-vs-a4/) suggests
25 mm top and bottom if the document may be mailed across the Atlantic.
Many printers cannot print within about 5 mm of the edge, so keep
anything critical further in than that.

The *defined* page size is exact, but physical paper varies.
For example, ISO 216 allows a small manufacturing tolerance (llion.net cites
±2 mm). In short, a real sheet varies slightly. The margins, not the page
size, are what keep content clear of the printer's non-printable edge.

## Limits

- It does not help when exact trim matters: forms, die-cuts, photo
  prints, posters. Those need one format; ship two files if you must
  serve both markets.
- A recipient who prints "fill page" will still crop or stretch; you
  cannot control their print dialog.

## Names considered

We checked for prior usage on 2026-12-16 (exact-phrase searches). The
document-hinting names below had no established usage; the others are
used by the reference pages cited at the bottom.

| Name | Prior usage | Pros | Cons |
| --- | --- | --- | --- |
| **Document shared area** (proposed) | "shared area" used by din-formate.info for this exact size; full phrase not found | Hints it's for documents; "shared area" is the term the reference pages use for this intersection; descriptively accurate (it is the shared region); no competing technical meaning | Not established as a phrase; "shared" could be misread as "shared document" (collaboration), so define it up front |
| Document safe area | none found; "safe area" appears only inside sellerspec's "shared safe area" | Hints it's for documents; "safe" conveys the no-loss payoff; "safe area" is an established print/video term | In print, "safe area" specifically means the in-page margin inside trim marks, so the name fights an existing meaning |
| Universal page size | none found (ours) | Short; "page" hints at documents; already in our build comments | Not established; "universal" is overloaded (Microsoft Universal Print); can sound like it claims a standard |
| Common area / shared area | llion.net, din-formate.info | Someone uses it; geometrically accurate (the overlap of two rectangles) | Too generic (Venn diagrams, page regions, shared storage); no document hint |
| Shared safe area | sellerspec.com | Someone uses it; "safe" conveys "prints without loss" | Same in-page-margin confusion; no document hint; less precise |
| A4/Letter intersection size | descriptive | Unambiguous, self-documenting | Not a name people would say; goes stale if either standard changes; doesn't generalize to other format pairs |
| Dual-format / cross-compatible page size | none found in this sense | Descriptive; "dual-format" exists elsewhere in tech | Clunky; no usage here; no document hint |
| International document size | none found | Hints documents and cross-border use | Misleading: implies a standard exists; it doesn't |
| 210 × 279.4 mm | n/a | Fully unambiguous, follows the "name sizes by dimensions" convention (A4, Letter) | Not sayable or memorable; no semantic hint |

I recommend "document shared area" because it best satisfies both constraints at
once. It hints at documents, and it builds on "shared area", the term
[din-formate.info](https://din-formate.info/en/letter-vs-a4/) uses for
exactly this intersection, so it's the closest document-hinting name to
something someone has actually used.

It also avoids the "safe area" trap: in print that term means the
in-page margin inside trim marks, which would mislead the very people
most likely to care. We considered "document safe area" (table above)
and dropped a trailing "size" either way: an area is already a size.

## Sources

- **din-formate.info, "Letter vs A4"**
  (<https://din-formate.info/en/letter-vs-a4/>; independent reference
  site operated by kōdōkalabs, page updated 2026-12-07). Its "Documents
  that work on both" section is the closest prior art to this document:
  the shared area is 210 mm wide (like A4) and 279.4 mm tall (like
  Letter); keep at least 20 mm on the sides and at least 25 mm top and
  bottom; A4 scales about 6% down to fit Letter (height is the limit)
  and Letter about 3% down to fit A4 (width is the limit). It is not a
  standards body; the dimensions are just ISO 216 / US-letter
  arithmetic.
- **llion.net, "A4 size"** (<https://www.llion.net/printing/a4-size.html>).
  Corroborates independently: "Common area 210 × 279.4 mm fits on both
  sheets. A layout that stays inside that area, with generous margins,
  prints on either size without scaling."
- **sellerspec.com, "A4 vs US Letter"**
  (<https://sellerspec.com/paper/compare/a4-vs-letter/>). Source of the
  "safe area" phrasing considered in the name table: "the shared safe
  area if you need a single file that works on both."
- **Wikipedia, "Paper size"**
  (<https://en.wikipedia.org/w/index.php?title=Paper_size&oldid=1389616535>;
  permalink to the revision consulted). Supports the country-usage
  claims: Letter became "dominant in the US and Canada," A4 is "adopted
  by all countries in the world except the United States and Canada,"
  and "in Canada, some US paper sizes are de facto standard."
- **Wikipedia, "International standard paper sizes"**
  (<https://en.wikipedia.org/w/index.php?title=International_standard_paper_sizes&oldid=1386553116>;
  permalink). The page "ISO 216" redirects to. Supports the A4
  dimension (210 × 297 mm) and that "the principal countries not
  generally using the ISO paper sizes are the United States and Canada,
  which use North American paper sizes."
- **Wikipedia, "International yard and pound"**
  (<https://en.wikipedia.org/w/index.php?title=International_yard_and_pound&oldid=1386446727>;
  permalink). Supports the exact inch: the 1959 agreement defined the
  yard as exactly 0.9144 m, which makes 1 inch exactly 25.4 mm and so
  11 in exactly 279.4 mm.
