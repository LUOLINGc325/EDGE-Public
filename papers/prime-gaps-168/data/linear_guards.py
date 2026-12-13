"""Exact real-linear tests for the mixed modulus/frequency argument."""
from z3 import RealVal as q, Reals, If, SolverFor, Not, And, unsat, sat
from fractions import Fraction as F
assert __debug__
def prove(name,conditions,targets):
    B=SolverFor('QF_LRA')
    B.add(*conditions)
    assert B.check()==sat,name
    for i,claim in enumerate(targets):
        B.push()
        B.add(Not(claim))
        if B.check()!=unsat:
            print(name,i,B.model(),claim)
            raise AssertionError
        B.pop()
    print(name,len(targets),'ok')
