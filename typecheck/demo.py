"""Demonstrate the typecheck module. By David A. Wheeler."""

from typecheck import *

#### Demo some definitions ###

# Must return an int, and only accepts a pair of ints.
@returns(int)
@accepts(int,int)
def mult(x,y):
    return x*y

# returns either an int or a float.
@returns(IsOneOf(int,float))
def mult2(x,y):
    return x*y*2

# Accepts a single argument whose type must implement '+' and '-' operators;
# notice that you must list the name surrounded by double-underscore.
@accepts(IsOpImplementor("__add__","__sub__"))
def add1(x):
    return x+1

# Argument's type must implement + and -, but it can't be a float:
@accepts(IsAllOf(IsOpImplementor("__add__","__sub__"),IsNot(float)))
def add2(x):
    return x+2

# Argument's type must be within 0..10 inclusive.
@accepts(IsWithinRange(0,10))
def add3(x):
    return x+3

# Argument's type must be within >= 0 inclusive.
@accepts(IsGreaterEqual(0))
def addg(x):
    return x+3

# Argument's type must be within <= 0 inclusive.
@accepts(IsLessEqual(0))
def addl(x):
    return x+3

# Here's an example creating a new typecheck:
class IsDivisibleBy(SpecialTypeCheck):
    """Returns True if argument is odd"""
    def __init__(self, divisor):
        self.divisor = divisor
    def check(self, arg):
        try:
            if (arg % self.divisor ) == 0: return True
        except: # if it fails, it's not divisible by the divisor
            return False
        return False

# Here's an example using the new typecheck; this
# takes one parameter, which MUST be divisible by 3.
@accepts(IsDivisibleBy(3))
def add4(x):
    return x+4

# Here's an advanced example - a function that accepts
# a subclass of SpecialTypeCheck, instead of calling on SpecialTypeCheck
# to check on the type's validity. Use IsIsInstanceOf() to "escape"
# the meaning of SpecialTypeCheck:
@accepts(IsIsInstanceOf(SpecialTypeCheck))
def diddle_with_typechecker(typechecker):
    print type(typechecker)



### Demo some calls ###

print "__debug__'s value is", __debug__

print "Multiplying 3 and 4:"
print mult(3,4)

print "Mult2(1.,2.) = ", mult2(1.,2.)
print "Mult2(1,2) = ", mult2(1,2)

print "Making a call that should fail: mult(3.4,4)"
try:
    print mult(3.4,4)
except:
    print "Hooray, it failed!"
else:
    assert False, "Woops, doesn't work!"

print "add1(5) = ", add1(5)

print "Making a call that should fail: add1('hi')"
try:
    print add1('hi')
except:
    print "Hooray, add1('hi') failed!"
else:
    assert False, "Woops, doesn't work!"

print "add2(5) = ", add2(5)

print "add3(4) = ", add3(4)

print "Making a call that should fail: add3(20)"
try:
    print add3(20)
except:
    print "Hooray, add3(20) failed!"
else:
    assert False, "Woops, doesn't work!"

print "add4(3) =", add4(3)

print "This will fail:"
try:
    print "add4(2) =", add4(2)
except:
    print "Hooray, add4(2) failed!"
else:
    assert False, "Woops, doesn't work!"

print "addg(0) =", addg(0)
print "addl(0) =", addl(0)

