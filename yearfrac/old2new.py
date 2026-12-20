#!/usr/bin/env python3

# by David A. Wheeler.

# Convert old test data format to simple
# date1 date2 basis expected-answer
# format.

# Old format was:
# Accepts data in the form of:
# "YYYY<space>MM<space>DD<tab>YYYY2<space>MM2<space>DD2<tab>basis<tab>Answer".
# repeated 4-5 times/line (different basis each time) with whitespace between.



def convert_year(yyyy):
  year = int(yyyy)
  if year < 100:
    print("Bad year")
    exit(1)
  if year < 100: year + 2000
  return year

def process_row(linedata):
  yyyy1, mm1, dd1, yyyy2, mm2, dd2, basis, answer = linedata[0:8]
  yyyy1 = convert_year(yyyy1)
  yyyy2 = convert_year(yyyy2)
  basis = int(basis)
  answer = answer.strip()
  # answer = float(answer)
  print("%s-%s-%s %s-%s-%s %s %s" % (yyyy1, mm1, dd1, yyyy2, mm2, dd2,
                                     basis, answer))
  linedata = linedata[8:]
  if len(linedata) >= 8:
    process_row(linedata)   # Recurse to handle additional data on row

# Process data

f=open('yearfrac_data.txt')

for line in f:
  linedata = line.split()
  if len(linedata) < 8:
    print("Error - line with wrong number of parameters: ", len(linedata))
  else:
    process_row(linedata)

f.close()

