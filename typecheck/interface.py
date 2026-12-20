"""Define 'interface' concept; an interface is implemented by types/classes.
Developed by David A. Wheeler, using some code snippets from PEP 318.
Licence: Python Software Foundation Licence Version 2 (GNU GPL-compatible).

An Interface is a descendent of SpecialTypeCheck, so it supports
the 'typecheck' module's typechecking.

Note that although it imports typecheck, you can use Interfaces and
NOT use static typechecking.  This simply makes the pieces
work together well, if you want to do so.
"""

import typecheck

# This is a trivial "Interface" type; it only looks at which
# operations exist, and doesn't support inter-Interface relations.
# But it proves the point.

class Interface(typecheck.SpecialTypeCheck):
    """An interface; types/classes can implement an interface.
    The expected use is to create a subclass, then set class.operatorlist
    to the required operators, then call Interface.implements(typename)."""
    operatorlist = ()
    implementsinterface = ()
    def check(self, arg):  # Does 'arg' match this type (returns bool)?
        if type(arg) in implementsinterface: return True
        if op in self.operatorlist: return True
        return False

