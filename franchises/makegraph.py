#!/usr/bin/python

# Make graph.  Read in this format from given filenames (or standard input):
#  ACTOR_NAME | ROLE | FRANCHISE
# and output "neato" format to standard outuput.
# The first two lines label the graph and give the paper size.
# Lines beginning with "%" are comments.

# (C) Copyright 2010 David A. Wheeler
# Released under the GNU General Public License (GPL) version 2 or later.

import fileinput

# 'q' is the double-quote character; let's make it easier to understand:
q='"'
indent = "  "

linenumber=0

for line in fileinput.input():
  if line[0] == '%': continue
  linenumber += 1

  # For fileinput.input() to work, we need to embed header processing:
  if (linenumber == 1):
    graphlabel=line.strip()
    continue
  if (linenumber == 2):
    settings=line.strip()
    print """
strict graph franchises {
  rotate=90; center=1; margin=0.25;
  mclimit=10.0; overlap=false; splines=true; epsilon=0.05;
  node [fontsize=26];
  %s;
  "%s" [shape=box];
""" % (settings, graphlabel)
    continue
  # Process rest of data:
  if '|' not in line: continue
  actor, role, franchise = line.split("|")
  actor = actor.strip()
  role =  role.strip()
  franchise =  franchise.strip()
  print indent + q + actor + q + ' [shape=none];'
  print indent + q + role + q + ' [shape=none fontname="Palatino-Italic"];'
  print indent + q + actor + q + ' -- ' + q + role + q + ' -- ' + q + franchise + q + ';'

print "}"
