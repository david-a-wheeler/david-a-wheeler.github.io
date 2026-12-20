#!/usr/bin/env python3

# by David A. Wheeler.
# Version as of 2008-04-15

# csv2flat BASIS < file-to-convert
# Read in csv file of 2x2 matrix and convert to flat format:
#     date date basis expected value
# The 2x2 matrix is of this form:
#    col-headers
#    row*
# Where row is DATE entries*
# Each entry is the expected value.  It should be YEARFRAC(row,col,basis).

# We presume that there are no quote marks in the CSV file.
# The CSV is comma-separated, of course.

import sys

basis = int(sys.argv[1])

sys.argv = sys.argv[1:]

import fileinput

firstline=True

for line in fileinput.input():
  line = line.strip()
  linedata = line.split(',')
  if len(linedata) < 3:  # Skip junk lines
    pass
  if firstline:
    headers = [x.strip() for x in linedata]
    firstline=False
  else:
    rowdate = linedata[0].strip()
    position = 1
    if rowdate != "":
      for value in linedata[1:]:
        cleanvalue = value.strip()
        if headers[position] != "" and cleanvalue != "":
          print("%s %s %d %s" % (rowdate, headers[position], basis, cleanvalue))
        position += 1

