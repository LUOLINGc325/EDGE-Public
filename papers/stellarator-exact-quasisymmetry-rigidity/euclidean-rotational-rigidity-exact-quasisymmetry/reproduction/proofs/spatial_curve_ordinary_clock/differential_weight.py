from rankone_drift_certificate import Disk
from orthogonal_axis_certificate import physical_curl_slots
from math import inf
class W:
    def __init__(self,w=None,v=False):self.w=w;self.v=v
    def __bool__(self):return self.w is not None
    @classmethod
    def scalar(cls,g):
        if isinstance(g,W):return g
        return W(0) if g else W()
    def __add__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=W.scalar(o)
        if not self:return o
        if not o:return self
        return W(max(self.w,o.w),self.v or o.v)
    __radd__=__add__
    def __neg__(self):return self
    def __sub__(self,o):return self+o
    def __rsub__(self,o):return self+o
    def __mul__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=W.scalar(o)
        return W(self.w+o.w,self.v or o.v) if self and o else W()
    __rmul__=__mul__
    def __truediv__(self,n):return self
    def derivative(self):return W(self.w+1,True) if self.v else W()
class S(Disk):
    degree_limit=5;coefficient_zero=W();coefficient=staticmethod(W.scalar);simplify=staticmethod(lambda x:x)
    def axis(self):return type(self)({k:y for k,v in self.items() if (y:=v.derivative())})
def bounds():
    v=W(0,True)
    c=W(0)
    result=physical_curl_slots(S,(c,0,c,c,c,c,c,c,0,c,c,c,0,c,c,c),
        (v,W(),v),(v,W(),v),v,first_height=v,fifth_flux={(5-j,j):c for j in range(6)})
    return tuple(slot.w for j,row in enumerate(result) for xy,slot in sorted(row.items())
                 if j and xy[1]!=1)
