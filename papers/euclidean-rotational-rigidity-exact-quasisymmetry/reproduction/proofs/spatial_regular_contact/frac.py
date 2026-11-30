from flint import fmpq, fmpq_mpoly_ctx
R=fmpq_mpoly_ctx.get(('A','m','k1','P','H','h04'))
O=R.constant(1);Z=R.constant(0)
class Rat:
    __slots__=('num','den')
    def __init__(self,n=0,d=1):
        if isinstance(n,Rat):self.num=n.num;self.den=n.den;return
        if not hasattr(n,'to_dict'): n=R.constant(n)
        if not hasattr(d,'to_dict'): d=R.constant(d)
        if not d:raise ZeroDivisionError
        if not n:self.num=Z;self.den=O;return
        if d!=1:
            if not d.is_constant():
                g=n.gcd(d)
                if g!=1:n//=g;d//=g
            lc=d.leading_coefficient()
            if lc!=1:n/=lc;d/=lc
        self.num=n;self.den=d
    def __add__(self,b):
        if not isinstance(b,Rat):b=Rat(b)
        if b.den==self.den:return Rat(self.num+b.num,self.den)
        if not self.num:return b
        if not b.num:return self
        return Rat(self.num*b.den+b.num*self.den,self.den*b.den)
    __radd__=__add__
    def __neg__(self):return Rat(-self.num,self.den)
    def __sub__(self,b):return self+-Rat(b)
    def __rsub__(self,b):return Rat(b)+-self
    def __mul__(self,b):
        if not isinstance(b,Rat):b=Rat(b)
        return Rat(self.num*b.num,self.den*b.den)
    __rmul__=__mul__
    def __pow__(self,k):return Rat(self.num**k,self.den**k)
    def __truediv__(self,b):
        b=Rat(b);return Rat(self.num*b.den,self.den*b.num)
    def __bool__(self):return bool(self.num)
    def __str__(self):return str(self.num) if self.den==1 else f'({self.num})/({self.den})'
    __repr__=__str__
