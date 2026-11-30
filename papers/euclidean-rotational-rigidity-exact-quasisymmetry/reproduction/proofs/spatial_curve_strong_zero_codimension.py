from flint import fmpq
from math import prod
import sympy as s
import sys
import spatial_curve_strong_zero_contact as lo
h=lo.js;c=h.c;G=h.G;U=h.U;V=h.V
def shape(depth):
    answer=[]
    D,F,T=map(lo.series_row,lo.chart.rows())
    S=lo.series_row(lo.chart.elim(depth+4)[0],4)
    q=[c,*U];M=[h.M0,*V];M[1]=48*M[0]*c*q[1]
    def get(row,n):return h.series(n,q[:n+1],M[:n+1]).v(row,n)
    for n in range(3,depth+1):
        d=get(D,n);co=c*(n-1)*(n-2)
        assert d.derivative(G.index(U[n-1]))==co
        q[n]=h.red((d-co*q[n])*(16*c)/((n-1)*(n-2)))
        if n>=4:
            f=get(F,n);co=fmpq(-n*(n-2)*(n-3),16)
            assert f.derivative(G.index(V[n-1]))==co
            M[n]=h.red(-(f-co*M[n])/co)
        data=get(S,n);vs=(U[1],V[1],V[2])
        answer.append(data)
    return answer

j=h;C=j.C;G=j.G
def inv(p):
    assert len(p)==1,(p,)
    [(e,v)]=p.to_dict().items();assert sum(e)==e[0]<=1
    return (-16*c if e[0] else j.one)/v
def cv(p,img):return j.red(p.compose(*img))
def spec(low,shape,params):
    B,U,V,m,k,par=params
    initial=dict(A=1,m=m,k1=k,k2=par,P2=0,h12=5,h03=2,h04=1)
    p0={t:C.constant(a) if isinstance(a,(int,fmpq)) else a for t,a in initial.items()}
    img=list(G);img[1]=C.constant(B);img[2]=C.constant(V);img[4]=C.constant(U)
    for var,s in p0.items():img[18+j.pro.index(var)]=s
    for q,ty in zip(low,('h30','h13','h22','h40')):
        i=18+j.pro.index(ty);piv=q.derivative(i);img[i]=j.red(-cv(q-G[i]*piv,img)*inv(cv(piv,img)))
    free=[j.U[1],j.V[1],j.V[2]]
    res=[]
    for n,p in enumerate(shape,3):
        val=cv(p,img)
        if n<=5:
            i=G.index(free[n-3]);coeff=val.derivative(i)
            if not coeff:
                assert val
                print(params,'on hyperplane',n,'obstruction',val,flush=True);return
            img[i]=j.red(-(val-G[i]*coeff)*inv(coeff))
        else:res.append(j.red(-16*c*val) if val.derivative(0) else val)
    assert res[0]
    if par==j.r:assert res[0].degrees()[3]==2 and res[1].degrees()[3]==4 and res[0].gcd(res[1])==1
    print(params,'S6,S7',[(p.degrees()[3],str(p)[:400]) for p in res],'gcd',res[0].gcd(res[1]),flush=True)

def top_degree(polynomials):
    X=s.symbols(' '.join(j.names));D=dict(zip(j.names,X));u2,v2,v3,c,b,u,v,m,k=[D[t] for t in ('u2','v2','v3','c','W0','u1','M0','m','k1')];h=s.Symbol('h')
    weight={D[t]:v for t,v in dict(P2=1,k2=1,u2=1,v2=2,v3=2).items()};sol={D['P2']:0,D['k2']:1,c:s.I/4}
    for n,data in enumerate(polynomials,3):
      data=[(tuple(map(int,e)),str(v0)) for e,v0 in data.to_dict().items()]
      def wt(e):return sum(e[X.index(k)]*v for k,v in weight.items())
      w=max(wt(e) for e,co in data)
      p=sum(s.Rational(co)*prod(a**i for a,i in zip(X,e) if i) for e,co in data if wt(e)==w)
      p=s.factor(p.subs(sol,simultaneous=True))
      if n<6:
         var=(u2,v2,v3)[n-3];sol[var]=s.factor(-p.subs(var,0)/s.diff(p,var));print('solve',n,sol[var],flush=True)
      elif n==6:assert p==0 and w==3
      else:
         E=(9*b+204*u)*v+(-7*b+100*u)*k+(29*b-530*u)*m
         lead=-64*s.I*b**4*E/((-5*b+3*u)**4*(v+k-5*m)**2*(4*v+2*k-11*m))
         ratio=s.cancel(s.factor(p)/lead)
         assert w==4 and ratio==1
         print('degree and quotient by asserted leading term',w,ratio,flush=True)
         print('Q-leading term S7',p,flush=True)
if __name__=='__main__':
    low=lo.profile_constraints();rows=shape(7)
    top_degree(rows)
    for pt in ((1,fmpq(5,3),1,2,3,4),(1,2,7,2,3,4),(1,2,4,2,3,4),(0,2,1,2,3,4),(1,2,fmpq(1483,417),2,3,4),(1,2,1,2,3,j.r)):
        spec(low,rows,pt)
