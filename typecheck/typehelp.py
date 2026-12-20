"""Helper file to support static declaration and checking of types.
Developed by David A. Wheeler, using some code snippets from PEP 318.
Licence: Python Software Foundation Licence Version 2 (GNU GPL-compatible).

This is a helper module that predefines common types for users of the
the typecheck module.
"""

from typecheck import *

# Here are some predefined extended types that you may find useful
# to include in requires() or accepts():

class IsWithinRange(SpecialTypeCheck):
    """Returns True if argument is within (min,max) inclusive"""
    def __init__(self, min, max):
        self.min = min
        self.max = max
    def check(self, arg):
        try:
            if (arg >= self.min and arg <= self.max): return True
        except: # if >= or <= aren't implemented, it's NOT in range.
            return False
        return False

class IsGreaterEqual(SpecialTypeCheck):
    """Returns True if argument >= min"""
    def __init__(self, min):
        self.min = min
    def check(self, arg):
        try:
            if (arg >= self.min): return True
        except: # if >= isn't implemented, it's NOT in range.
            return False
        return False

class IsLessEqual(SpecialTypeCheck):
    """Returns True if argument <= min"""
    def __init__(self, max):
        self.max = max
    def check(self, arg):
        try:
            if (arg <= self.max): return True
        except: # if <= isn't implemented, it's NOT in range.
            return False
        return False


# ??? Other possibilities: IsMutable(), IsImmutable(), etc.
# ??? NOTE: Interfaces should inherit from SpecialTypeCheck, too.

