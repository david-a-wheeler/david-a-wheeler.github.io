"""Support static declaration and checking of types.
Developed by David A. Wheeler, using some code snippets from PEP 318.
Licence: Python Software Foundation Licence Version 2 (GNU GPL-compatible).

This module implements a typechecking system that NO changes
to the Python interpreter or virtual machine.

It defines accepts() and returns(), which are function/method decorators
that let you specify their parameter and return type.  To disable
the runtime check, use option -O or set __debug__ False before using it.
Use like this (Python 2.4 or greater, which supports decorators):
 @returns(int)
 @accepts(int,int)
 def int_multiply(x,y):
     return x*y

 @returns(IsOneOf(int,float))
 def mult2(x,y):
     return x*y*2
It can be used with pre-Python 2.4, if you remove all lines
in this file of form "new_f.func_name = f.func_name", and then say:
 def mult2(x,y):
     return x*y*2
 mult2 = returns(IsOneOf(int,float))(mult2)

A declared type in accepts()/returns() can be a descendent of
SpecialTypeCheck; if so, its 'check' method is called to do the
typechecking, enabling users to define how to do typechecking
in arbitrary ways.  This module also defines a small set of
SpecialTypeCheck subclasses to perform common/fundamental type checks:
IsOneOf(), IsAllOf(), IsNot(), IsIsInstanceOf(), and IsOpImplementor().

You can also implement your own subclass of SpecialTypeCheck to
create your own typechecks; this can be useful for implementing 'interfaces'.
"""

# ???: Other kinds of accepts requirements: variable-length, per-argument.

class SpecialTypeCheck(object):
    """SpecialTypeCheck creates special typecheck, using its 'check' method"""
    def check(self, arg):  # Does 'arg' match this type (returns bool)?
        """Returns True if 'arg' matches the type represented by the class"""
        return False   # By default, always fail.

def isextendedinstance(a, t):
    """isextendedinstance(a,t) -> bool.
       Returns True if a is an extended instance of t."""
    if isinstance(t, SpecialTypeCheck):
        return t.check(a)
    else:
        return isinstance(a, t)

# For speed, isextendedinstance is manually inlined into the calls below.

class IsOneOf(SpecialTypeCheck):
    """Returns True if argument matches the type of something in the list"""
    def __init__(self, *list):
        self.typelist = list
    def check(self, arg):
        for t in self.typelist:
            if isinstance(t, SpecialTypeCheck):
                if t.check(arg): return True
            elif isinstance(arg, t): return True
        return False   # Fail if no match

class IsAllOf(SpecialTypeCheck):
    """Returns True if argument matches every type in the list"""
    def __init__(self, *list):
        self.typelist = list
    def check(self, arg):
        for t in self.typelist:
            if isinstance(t, SpecialTypeCheck):
                if not t.check(arg): return False
            elif not isinstance(arg, t): return False
        return True   # Succeed if everything matched

class IsNot(SpecialTypeCheck):
    """Returns True if argument check produces False, else False"""
    def __init__(self, typecheck):
        self.typecheck = typecheck
    def check(self, arg):
        if isinstance(self.typecheck, SpecialTypeCheck):
            return not self.typecheck.check(arg)
        else: return not isinstance(arg, self.typecheck)

class IsIsInstanceOf(SpecialTypeCheck):
    """Returns True if argument is stype; never invokes stype check method"""
    def __init__(self, stype):
        self.stype = stype
    def check(self, arg):
        return isinstance(arg, self.stype) # Do NOT call check method!


class IsOpImplementor(SpecialTypeCheck):
    """Returns True if argument type implements the listed operators"""
    def __init__(self, *list):
        self.operatorlist = list
    def check(self, arg):
        # Not just using "op not in dir(type(arg))", since the exact
        # semantics of 'dir' aren't stable.
        try:
            for op in self.operatorlist:
                # We could call hasattr(), then if it exists call getattr(),
                # but that would unnecessarily search twice.
                f = getattr(arg, op) # Will raise exception on failure.
                if not callable(f):
                    return False
        except NameError:
            return False  # We clearly DIDN'T find something
        else:
            return True   # Succeed if everything matched



# Internal settings to help implement accepts() and returns():
def _return_argument(f): return f  # A pass-through for use as a no-op
_argument_error_message = "arg %r does not match %s"
_return_error_message = "return value %r does not match %s"

# Decorators to implement type-checking:

def accepts(*types):
    if not __debug__: return _return_argument
    def check_accepts(f):
        assert len(types) == f.func_code.co_argcount, \
               "bad number of arguments; given %d, expecting %d" % \
                 (len(types), f.func_code.co_argcount)
        def new_f(*args, **kwds):
            for (a, t) in zip(args, types):
                if isinstance(t, SpecialTypeCheck):
                    assert t.check(a), _argument_error_message % (a,t)
                else:
                    assert isinstance(a, t), _argument_error_message % (a,t)
            return f(*args, **kwds)
        new_f.func_name = f.func_name
        return new_f
    return check_accepts

def returns(rtype):
    if not __debug__: return _return_argument
    def check_returns(f):
        def new_f(*args, **kwds):
            result = f(*args, **kwds)
            if isinstance(rtype, SpecialTypeCheck):
                assert rtype.check(result), \
                       _return_error_message % (result, rtype)
            else:
                assert isinstance(result, rtype), \
                       _return_error_message % (result, rtype)
            return result
        new_f.func_name = f.func_name
        return new_f
    return check_returns

# Use these to document requirements without invoking a runtime check:
def accepts_nocheck(*types): return _return_argument
def returns_nocheck(rtype):  return _return_argument



