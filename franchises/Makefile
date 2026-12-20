# Makefile for creating franchise graphs
# (C) Copyright 2010 David A. Wheeler
# Released under the GNU General Public License (GPL) version 2 or later.

# Could be "fdp" instead:
GENGRAPH=neato

# Could be gnome-open, xdg-open, etc:
VIEWER=evince

DISTRIBUTION_CONTENTS=Makefile actors makegraph.py README COPYING \
 franchises.pdf franchises.ps


all: franchises.pdf franchises.tgz


franchises.dot: actors makegraph.py Makefile
	./makegraph.py actors > franchises.dot

franchises.ps: franchises.dot
	$(GENGRAPH) -Tps franchises.dot > franchises.ps

franchises.pdf: franchises.ps
	ps2pdf franchises.ps franchises.pdf

franchises.tgz: $(DISTRIBUTION_CONTENTS)
	rm -fr franchises
	mkdir franchises
	cp -p $(DISTRIBUTION_CONTENTS) franchises/
	tar cvzf franchises.tgz franchises/
	rm -fr franchises


view: franchises.ps
	$(VIEWER) franchises.ps

tarball: franchises.tgz

clean:
	rm -f franchises.dot franchises.ps franchises.pdf

stats:
	@echo "Top linked actors:"
	@grep -v '^%' actors | grep '^.' | cut -d '|' -f 1 | sort | uniq -c | sort -n -r | head -10
	@echo
	@echo "Top linked franchises:"
	@grep -v '^%' actors | grep '^.' | cut -d '|' -f 3 | sed -e 's/^ //' | sort | uniq -c | sort -n -r | head -10


print: franchises.ps
	lp franchises.ps

.PHONY: view tarball clean stats print

