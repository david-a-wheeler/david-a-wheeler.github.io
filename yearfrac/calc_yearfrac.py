#!/usr/bin/env python3

# by David A. Wheeler.
# Version as of 2008-04-19

# Recalculates YEARFRAC values, and determines if they match "correct" values,
# in order to determine what the CORRECT algorithm is.
# This version shows algorithms that match the Excel 2007 algorithms,
# and shows how they differ from the Ecma spec.

# It reads data from file "yearfrac_data_basis.txt" in the current directory.
# You should make that a link to your REAL data.
# This must be in "version 2" format, which is a bunch of
# Unix text lines; each line is whitespace-separated date1, date2, basis, and
# expected result.  date1 and date2 are in YYYY-MM-DD format;
# basis is the integer number.
# It does NOT read the old "version 1" format, which was:
# "YYYY<space>MM<space>DD<tab>YYYY2<space>MM2<space>DD2<tab>basis<tab>Answer".
# repeated 4-5 times/line (different basis each time) with whitespace between.

# It ignores data in year 1900; Excel has a leap year bug in that year.

# Note: This version accepts time-of-day information in ISO format, i.e.,
# 2001-01-01T18:00:00.  The time-of-day is IMMEDIATELY thrown away and
# ignored when reading.  This will have to be changed if there are any
# basis values that actually pay attention to time-of-day, instead of
# simply throwing that information away.

# For other documents on dates, see:
# http://www.isda.org/c_and_a/pdf/mktc1198.pdf defines 3 actual/actual systems:
# - ISMA (euro-denominated bonds, also US Treasury)
# - AFB
# - ISDA (1991 ISDA definitions)
#
# Comments regarding OpenOffice.org:
#   http://www.openoffice.org/issues/show_bug.cgi?id=84934

# Released under MIT license:
# Copyright (c) 2008 David A. Wheeler
# 
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
# 
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.


# On April 4, 2008, Robert Weir posted this excerpt of Ecma's YEARFRAC
# definition:
#
# The fractional number of years represented by the number of whole days
# between two dates, start-date and end-date., according to basis. If the
# Actual/actual basis is used, the year length used is the average length of
# the years that the range crosses, regardless of where start-date and
# end-date fall in their respective years. However, if the value of basis
# is out of range, #NUM! is returned.
# 
# [Rob's observation -- I wouldn't count on this definition for dates ranges
# in 1900, especially ones before February 28th. There are probably some
# Excel leap year bug interactions there that are not fully defined in
# OOXML].
# 
# And here is the new language for the date counting conventions:
# 
# Basis 0 (default) == US (NASD) 30/360.
# 
# Assumes that each month has 30 days and the total number of days in the
# year is 360 by making the following adjustments:
# If the date is 28 or 29 February, it is adjusted to 30 February.
# For months with 31 days, if the first date has a day value of 31, the date
# is converted to day 30. If the second date has a day value of 31, it is
# changed to 30 days as long as the first date was not 28 or 29 February, in
# which case it does not change.
# 
# Basis 1 == Actual/actual.
# 
# The actual number of days between the two dates are counted. If the date
# range includes the date 29 February, the year is 366 days; otherwise it is
# 365 days.
# 
# [Rob's observation -- Yes, this does contradict what they say for
# YEARFRAC, where they say the year length is the average of the years in
# the ranges crossed. I guess we'll need to test this to find out which is
# really correct].
# 
# Basis 2 == Actual/360.
# 
# Similar to Basis 1, but only has 360 days per year.
# 
# Basis 3 == Actual/365.
# 
# Similar to Basis 1, but always has 365 days per year.
# 
# Basis 4 == European 30/360.
# 
# The European method for adjusting day counts. Assumes that each month has
# 30 days and the total number of days in the year is 360 by making the
# following adjustments:
# If the date is 28 or 29 February, it is adjusted to 30 February.
# For months with 31 days, all dates with a day value of 31 are changed to
# day 30, including 28 and 29 February.
# [Rob's observation -- Your guess is as good as mine on that second bullet.
# Can 28 February or 29 February ever have a date value of 31? I'm having
# difficulties parsing this in any way that makes sense. Anyone else have
# better luck?]

# These descriptions do NOT describe what Excel 2007 does with
# basis 0, 1, or 4.  Summary below.
#
# Basis 0:
# The _ACTUAL_ rule followed by Excel 2007 is radically different than
# the Ecma definition.
# (It'd be a good idea for Excel 2007 to support US (NASD) 30/360, but Excel
#  does not actually do so - at least not with basis=0.)
# For example, Excel 2007 takes 2000-01-01...2000-01-31
# in basis 0 and returns "0.083333333", which is 30/360.
# The Ecma rules would produce 0.080555555555555561 (29/360.).
# In other words, Excel DOES NOT change Jan. 31 into Jan. 30.
#
# For another example,
# 2000 01 01 - 2000 02 28 basis=0 gives (in Excel 2007) 0.158333333
#   which is 57/360, but the Ecma rule would have you do compute
# "2000 01 01 to 2000 02 30" which would be 59/360.


# Basis 1:
# Neither of Microsoft's definitions correctly reflect Excel 2007.
# The first:
# > The fractional number of years represented by the number of whole days
# > between two dates, start-date and end-date., according to basis. If the
# > Actual/actual basis is used, the year length used is the average length
# > of the years that the range crosses, regardless of where start-date and
# > end-date fall in their respective years. However, if the value of
# > basis is out of range, #NUM! is returned.
# 
# This statement is not true (all dates below are in U.S. MM/DD/YYYY format):
# * Given dates 01/01/2000 and 01/01/2001, YEARFRAC returns
#   1.0000000000, which is 366/366 - and NOT 366/((366+365)/2).
#   Note that only the FIRST year counts.
# * It is NOT true that the Jan 1. as an end-date means that that year
#   is ignored. Given dates 01/01/2000 and 01/01/2002, it returns
#   2.0009124090, which is =(731)/((366+365+365)/3). If Jan 1. were
#   ignored as an end-date, it would be (731)/((366+365)/2) = 2 exactly.
# 
# 
# Their older posted rules for basis=1, Actual/actual, are:
# > The actual number of days between the two dates are counted. If the date
# > range includes the date 29 February, the year is 366 days; otherwise it
# > is 365 days.
# 
# This statement is also untrue.
# * Given dates 01/01/2000 and 01/02/2000, the Excel result
#   is 0.0027322400, which is 1/366, and NOT 1/365.
# * Given dates 01/01/2000 and 01/31/2004, Excel produces 4.080459770,
#   which is =(diff)/((366+365+365+365+366)/5)... Note that there are TWO,
#   not ONE, 366's in there. Replacing a 366 with 365
#   (as that rule would suggest) gives the wrong answer.
#
# Excel 2007's basis=1 actual algorithm first determines if the two dates
# "appear to be less than or equal to a year"; if they are, it uses one
# algorithm, else it uses a different one. The two different sub-algorithms
# are similar to the two algorithms that Microsoft described. But this
# should show why the Microsoft XML spec is inadequate; Microsoft (1) failed
# to document that BOTH were in use, (2) failed to document the algorithm
# for determining which one to use when, and (3) incorrectly described
# at least one of the algorithm fragments (at least, if two dates are in
# the SAME year, then you ALWAYS use that year's leap-year-length even if
# date1-date2 doesn't cross Feb. 29; that contradicts their description).
#
#
# For basis=2 and basis=3, Excel 2007 matches the published spec
# To be fair, these are trivial algorithms, and it's not clear that they're
# widely used.
#
# Basis 4: Excel 2007 and Ecma spec disagree again.
# ECMA:
# The European method for adjusting day counts. Assumes that each month has
# 30 days and the total number of days in the year is 360 by making the
# following adjustments:
# If the date is 28 or 29 February, it is adjusted to 30 February.
# For months with 31 days, all dates with a day value of 31 are changed to
# day 30, including 28 and 29 February.
# [Rob's observation -- Your guess is as good as mine on that second bullet.
# Can 28 February or 29 February ever have a date value of 31? I'm having
# difficulties parsing this in any way that makes sense. Anyone else have
# better luck?]

# Patrick Durusau and Wheeler worked on basis=4, and found that
# the spec text above does NOT describe Excel 2007. In particular, it
# NEVER adjusts a date to "Feb 30" if it started at Feb 28 or Feb 29.
#
# Excel 2007 produces:
# 1999-01-05 2000-02-28 4 1.147222222
#   but the spec would produce:
#   ((2000*360 + 2*30 + 30) - (1999*360 + 1*30 + 5))/360. = 1.1527777777777777
# 1999-01-05 2000-02-29 4 1.15
#   but the spec would produce:
#   ((2000*360 + 2*30 + 30) - (1999*360 + 1*30 + 5))/360. = 1.1527777777777777



from sys import exit

from datetime import date
from datetime import timedelta
# A "date" stores fields "year", "month", and "day".

# Results must differ no more than "epsilon" to be considered correct.
# We need to get the right denominator, i.e.
# 1/365. - 1/366., so epsilon must be less than that: 7.5e-06.
# We'll choose a value 1/75th of that, to be VERY sensitive to subtle errors.
# We can't make it TOO small, or trivial recalculation differences
# will be reported as errors.
epsilon = 1e-07

correct   = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
incorrect = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}


# Note: date(year, month, day) constructs a "date" object containing the
# attributes "year", "month", and "day".

def from_to(start, end):
  return range(start, end+1)

def diffdays(ldate1, ldate2):
  # Report the exact number of days different between ldate1 and ldate2, i.e.,
  # 0 if ldate1==ldate2, 1 if ldate1+1 == ldated2, etc.
  # Requires ldate1 <= ldate2.
  return (ldate2 - ldate1).days * 1.0

def days_in_year(year):
  return diffdays(date(year, 1, 1), date(year, 12, 31)) + 1

def is_leap_year(year):
  return (days_in_year(year) == 366)

def last_day_of_month(mydate):
  nextday = mydate + timedelta(days=1)
  if nextday.month == mydate.month:
    return False
  return True

def feb29_between(date1, date2):
  # Returns True if "Feb 29" is between the two dates (date1 may be Feb29).
  # Requires (date1.year == date2.year) or (date1.year + 1) == date2.year.
  if is_leap_year(date1.year):
    mar1_date1_year = date(date1.year, 3, 1)
    if (date1 < mar1_date1_year) and (date2 >= mar1_date1_year):
      return True
  if is_leap_year(date2.year):
    mar1_date2_year = date(date2.year, 3, 1)
    if (date1 < mar1_date2_year) and (date2 >= mar1_date2_year):
      return True
  return False


# From here on are definitions to be shown to the world
# =====================================================

def appears_le_year(date1, date2):
  # Returns True if date1 and date2 "appear" to be 1 year or less apart.
  # This compares the values of year, month, and day directly to each other.
  # Requires date1 <= date2; returns boolean.
  if date1.year == date2.year:
    return True
  if (((date1.year + 1) == date2.year) and
         ((date1.month > date2.month) or
         ((date1.month == date2.month) and (date1.day >= date2.day)))):
    return True
  return False


def basis0(date1,date2):
  # Swap so date1 <= date2 in all cases:
  if date1 > date2:
    date1, date2 = date2, date1
  if date1 == date2:
    return 0.0
  # Change day-of-month for purposes of calculation.
  date1day, date1month, date1year = date1.day, date1.month, date1.year
  date2day, date2month, date2year = date2.day, date2.month, date2.year
  if (date1day == 31 and date2day == 31):
    date1day = 30
    date2day = 30
  elif date1day == 31: date1day = 30
  elif (date1day == 30 and date2day == 31): date2day = 30
  # Note: If date2day==31, it STAYS 31 if date1day < 30.
  # Special fixes for February:
  elif (date1month == 2 and date2month == 2 and last_day_of_month(date1)
      and last_day_of_month(date2)):
     date1day = 30  # Set the day values to be equal
     date2day = 30
  elif date1month == 2 and last_day_of_month(date1):
     date1day = 30 # "Illegal" Feb 30 date.

  daydiff360 = ( (date2day + date2month * 30 + date2year * 360) -
                 (date1day + date1month * 30 + date1year * 360))
  return daydiff360 / 360.


# Note: On 2008-04-18 basis 1 was fixed using the newest (massive) dataset

def basis1(date1,date2):
  # Swap so date1 <= date2 in all cases:
  if date1 > date2:
      date1, date2 = date2, date1
  if date1 == date2:
      return 0.0
  if appears_le_year(date1, date2):
    if (date1.year == date2.year and is_leap_year(date1.year)):
      year_length = 366.
    elif (feb29_between(date1, date2) or
           (date2.month == 2 and date2.day == 29)): # fixed, 2008-04-18
      year_length = 366.
    else:
      year_length = 365.
    return diffdays(date1, date2) / year_length
  else:
    num_years = (date2.year - date1.year) + 1
    days_in_years = diffdays(date(date1.year, 1, 1), date(date2.year+1, 1, 1))
    average_year_length = days_in_years / num_years
    return diffdays(date1, date2) / average_year_length


def basis2(date1,date2):
  # Swap so date1 <= date2 in all cases:
  if date1 > date2:
      date1, date2 = date2, date1
  return diffdays(date1, date2) / 360.

def basis3(date1,date2):
  # Swap so date1 <= date2 in all cases:
  if date1 > date2:
      date1, date2 = date2, date1
  return diffdays(date1, date2) / 365.



def basis4(date1,date2):
  # Swap so date1 <= date2 in all cases:
  if date1 > date2:
    date1, date2 = date2, date1
  if date1 == date2:
    return 0.0
  # Change day-of-month for purposes of calculation.
  date1day, date1month, date1year = date1.day, date1.month, date1.year
  date2day, date2month, date2year = date2.day, date2.month, date2.year
  if date1day == 31: date1day = 30
  if date2day == 31: date2day = 30

  # Remarkably, do NOT change Feb. 28 or 29 at ALL.

  daydiff360 = ( (date2day + date2month * 30 + date2year * 360) -
                 (date1day + date1month * 30 + date1year * 360))
  return daydiff360 / 360.

def basis5(date1,date2):
  return 0.0




# ============================================================




def compare_results(date1, date2, basis, answer):
  # Compute expected value and compare.
  global correct, incorrect

  if (basis < 0) or (basis > 4):
    print("Bad basis")
    exit(1)

  if   basis==0:  result=basis0(date1,date2)
  elif basis==1:  result=basis1(date1,date2)
  elif basis==2:  result=basis2(date1,date2)
  elif basis==3:  result=basis3(date1,date2)
  elif basis==4:  result=basis4(date1,date2)
  elif basis==5:  result=basis5(date1,date2)
  else:
    print("ERROR: No such basis:", basis)
    result = 0

  if abs(result - answer) > epsilon:
    print("ERROR: Computed ", result, "expected", answer, "for basis=", basis, "dates", str(date1), str(date2))
    incorrect[basis] += 1
  else:
    print("CORRECT")
    correct[basis] += 1


# def convert_year(yyyy):
#   year = int(yyyy)
#   if year < 100:
#     print("Bad year")
#     exit(1)
#   if year < 100: year + 2000
#   return year

# Old version 1 format:
# def process_row(linedata):
#   yyyy1, mm1, dd1, yyyy2, mm2, dd2, basis, answer = linedata[0:8]
#   yyyy1 = convert_year(yyyy1)
#   yyyy2 = convert_year(yyyy2)
#   basis = int(basis)
#   answer = float(answer)
#   print("Read:", yyyy1, mm1, dd1, "-", yyyy2, mm2, dd2, "basis=", basis, answer)
#   if yyyy1 == 1900 or yyyy2 == 1900:
#      print("Skipping year 1900 tests - Excel gets them wrong")
#      return
#   date1 = date(yyyy1, int(mm1), int(dd1))
#   date2 = date(yyyy2, int(mm2), int(dd2))
#   compare_results(date1, date2, basis, answer)
#   linedata = linedata[8:]
#   if len(linedata) >= 8:
#     process_row(linedata)   # Recurse to handle additional data on row

def convert_date(textdate):
  # NOTE: This throws away the time-of-day, notated with "T" followed by time
  year, month, day = textdate.split("-")
  if "T" in day:
    day = day[0:2] # extract just the two digits of the day
  return [int(year), int(month), int(day)]

def process_row(linedata):
  textdate1, textdate2, basis, answer = linedata
  yyyy1, mm1, dd1 = convert_date(textdate1)
  yyyy2, mm2, dd2 = convert_date(textdate2)
  basis = int(basis)
  answer = float(answer)
  if yyyy1 == 1900 or yyyy2 == 1900:
     # Quietly skip each 1900 row
     # print("Skipping year 1900 tests - Excel gets them wrong")
     return
  print("Read: %04d-%02d-%02d %04d-%02d-%02d basis=%d  %s" % (yyyy1, mm1, dd1, yyyy2, mm2, dd2, basis, answer))
  date1 = date(yyyy1, int(mm1), int(dd1))
  date2 = date(yyyy2, int(mm2), int(dd2))
  compare_results(date1, date2, basis, answer)

def show_results():
  print("FINAL TALLY")
  print("Correct:")
  for x in range(0,5):
    print(correct[x], end=" ")
  print()
  print("Incorrect:")
  for x in range(0,5):
    print(incorrect[x], end=" ")
  print()

# Process data

f=open('yearfrac_data_basis.txt')
print("Starting.  Note: Skipping year 1900 tests - Excel gets them wrong")

for line in f:
  linedata = line.split()
  if len(linedata) < 4:
    print("Error - line with wrong number of parameters: ", len(linedata))
  else:
    process_row(linedata)

f.close()
show_results()

