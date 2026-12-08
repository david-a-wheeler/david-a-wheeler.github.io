# Build local mirrors of my LinkedIn articles into this directory.
#
# Full workflow for adding and updating articles: README.md.
# The article list is ../presentations.html: each row with a
# linkedin.com/pulse/ link needs a Google Doc URL in the same row,
# either as
#   <!-- google-doc: https://docs.google.com/document/d/<ID>/edit -->
# or as a visible link to the doc.
#
# Generated files (removed by "make clean"):
#   <slug>.md, <slug>.html, images/<slug>/, index.html
#
# make also updates ../presentations.html in place, adding a link to
# the local mirror in each built article's row when missing.
#
# Only articles whose .md file is missing are downloaded.  Delete a
# .md to force a re-download of that article, or use "make force" to
# re-download and rebuild everything.

PYTHON ?= python3

all:
	$(PYTHON) build.py

force:
	$(PYTHON) build.py --force

clean:
	$(PYTHON) build.py --clean

# Report the title of each given Google Doc, and whether it is
# publicly readable:
#   make titles DOCS="https://docs.google.com/document/d/<ID>/edit ..."
titles:
	$(PYTHON) build.py --titles $(DOCS)

.PHONY: all force clean titles
