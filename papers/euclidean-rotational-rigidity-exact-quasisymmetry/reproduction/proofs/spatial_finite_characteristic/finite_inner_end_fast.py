"""Actual material rows through the two x=r+2 mixed sheets."""
import os
os.environ.setdefault('FD','2');os.environ.setdefault('FN','6')
from finite_conic_normal import *
import sys,ast
from fractions import Fraction
def wrap(z):
    out=defaultdict(lambda:Z)
    for m,c in z.to_dict().items():
        a,b,h=map(int,m[6:9]);p=int(m[0]-m[1]);l=3*a+4*b+2*h-2*p
        if not 0<=l<=deg:continue
        er=p-a-b-h;ex=p-a-2*b;key=tuple(map(int,(m[3],m[4],m[5],er,ex,l,m[2])));val=c*int((-16)**ex)*i**int((m[9]+er+ex)%4)
        assert min(er,ex)>=0
        for pwr,par in zip(m[13:],pars):val*=par**int(pwr)
        out[key]+=val
    return [(tuple((a,z) for a,z in enumerate(ws) if z),red(c)) for ws,c in out.items() if red(c)]
@lru_cache(None)
def physical():return [(wrap(n),wrap(d)) for n,d in eliminate()]
def make(sheet,r0):
    r0=fmpq(str(r0));x0=r0+2
    if sheet=='far':k0=0;u0=x0;v0=0
    else:k0=-2*(1+r0);u0=4+r0;v0=-6*r0*(r0+2)
    st=[[cst(k0)+ed*K],[cst(u0)+ed*U],[cst(v0)+ed*V],[cst(r0)],[cst(x0)+ed*P],[ed*L],[W]];raw=physical();cs=[];db=[]
    for n in range(nmax+1):
        ev=jexp(n,st);du,dv,C=(ev(*parts) for parts in raw);cs.append(C[n]);k,u,v,r,x,la,w=st
        def cv(b,c):return conv(b,c,n)
        def sm(b,s):return [red(t*s) for t in b]
        def add(*ls):return [red(sum(a,Z)) for a in zip(*ls)]
        def add0(b,s):q=b[:];q[0]+=s;return q
        dr=cv(r,add(u,sm(k,-1)));den=inverse(dr,n)
        a=add0(add(sm(r,2),sm(cv(la,w),2*i)),2) # t lambda begins at degree 3.
        dx=cv(x,add(a,sm(k,-1),sm(u,-1)));db.append(add(dx,sm(dr,-1))[n])
        if n==nmax:break
        dw=add(sm(cv(la,add0(cv(w,w),pars[0])),-i),sm(cv(cv(la,la),inverse(x,n)),i/8))
        for j,f in enumerate([v,du,dv,None,dx,sm(cv(la,k),-1),dw]):
            if j==3:st[j].append(O if n==0 else Z)
            else:st[j].append(cv(den,f)[n]/(n+1))
    return cs,db
def ana(sheet,r0):
    f=Path('inner-end-'+sheet+'-'+str(r0)+'.dat')
    if f.exists():cs,db=[[ctx.from_dict({m:fmpq(c) for m,c in row}) for row in v] for v in ast.literal_eval(f.read_text())]
    else:
        cs,db=make(sheet,r0);f.write_text(repr([[[(tuple(map(int,m)),str(c)) for m,c in z.to_dict().items()] for z in v] for v in (cs,db)]))
    raw=[spoly(z).expand() for z in cs];ed=S.Symbol('d');Q,L,W,A=S.symbols('P L W A');vs=S.symbols('K U V')
    lin=S.Matrix([z.coeff(ed,1) for z in raw]);M=lin.jacobian(vs);mi=M[:3,:].inv();sol={t:S.expand(b) for t,b in zip(vs,-mi*lin[:3,:].subs({t:0 for t in vs}))};assert all(q==0 for q in lin.xreplace(sol).applyfunc(S.expand))
    quad=S.Matrix([q.coeff(ed,2).xreplace(sol).expand() for q in raw]);R=(quad[3:,:]-M[3:,:]*mi*quad[:3,:]);sub={A:-W*W,L:1};qq=[S.expand(z.subs(sub)) for z in R];base=qq[0].diff(Q);
    if os.getenv('INNER_QUIET'):return qq,sol
    print('section',sheet,r0,'Wcolumn',S.factor(base,extension=S.I),flush=True);ds=[S.cancel(z-S.cancel(y.diff(Q)/base)*qq[0]) for z,y in zip(qq[1:],qq[1:])];print('after',ds,flush=True);print('first',S.cancel(qq[0]/base*W),flush=True)
    return qq,sol
if __name__=='__main__':
    for st in sys.argv[1:] or ('far','near'):
        for rr in (1,2,3):ana(st,rr)
