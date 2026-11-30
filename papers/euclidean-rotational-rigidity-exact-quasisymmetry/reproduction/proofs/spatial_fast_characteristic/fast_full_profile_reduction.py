from fast_universal_physical import *
import sympy as S
def audit():
 xx=S.symbols(' '.join(str(n) for n in profile));d={str(p):p for p in xx}
 A,m,k,h12,h03,h04,h22,h30=[d[k] for k in ('A','m','k1','h12','h03','h04','h22','h30')]
 P=h12-A*k+2*A*m
 f= A**2*k**2/4-A**2*k*m+A**2*m**2-9*A*h03**2/4+3*A*h04/2+A*h12*k/4-A*h12*m/2+S.Rational(7,96)*A*k-S.Rational(7,48)*A*m+h12**2/4-S.Rational(19,96)*h12-h22/4+3*h30*k/4-3*h30*m/2
 H=S.expand(P*P-S.Rational(19,24)*P-4*f)
 mp={p:0 for p in xx};mp.update({h12:P,h22:H});num=0
 for row in data():
  for pp in row:
   gr=defaultdict(lambda:0)
   for k0,c in pp.to_dict().items():
    m0=tuple(map(int,k0));gr[m0[:8]]+=S.Rational(str(c))*S.prod(x**u for x,u in zip(xx,m0[8:]) if u)
   for expr in gr.values():assert S.expand(expr.xreplace(mp)-expr)==0
   num+=len(gr)
 print('all',num,'coefficients agree after the two exact effective-profile substitutions',flush=True)
if __name__=='__main__':audit()
