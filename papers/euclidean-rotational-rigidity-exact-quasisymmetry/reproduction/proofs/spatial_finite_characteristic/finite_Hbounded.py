"""Global residue dynamics when J is bounded and nonzero."""
from finite_Hpure import cv,R,x,k,u,v,O,Z
from finite_corner_system import eliminate
from functools import lru_cache

@lru_cache(None)
def field():
    rows=[]
    for (a,b),p in zip(eliminate(),(1,0,1)):
        n=cv(a)[p];d=cv(b)[p if len(b)>1 else (0 if b.is_constant() else p)]
        assert d.is_constant() and d
        rows.append(n/d.leading_coefficient())
    return rows
