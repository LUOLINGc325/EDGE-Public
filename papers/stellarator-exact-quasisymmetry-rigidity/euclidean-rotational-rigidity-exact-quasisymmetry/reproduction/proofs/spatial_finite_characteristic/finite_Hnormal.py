"""Regular H-face branches and their transverse linearization at i*j*H/16=1."""
from finite_conic_normal import *
from finite_central import at
from spatial_vertical_transport import ring as jr,sigma as ii,H as HH,k as kk,u as uu,v as vv,zero as jz,one as jo,reduce as jrred
import ast
def halfbranches():
    def load(q,t):return jr.from_dict({a:fmpq(c) for a,c in ast.literal_eval(Path('corner-H-'+q+'-'+t+'.json').read_text())})
    us,ud=load('U','num'),load('U','den');vn,vd=load('V','num'),load('V','den');cc=load('C','num')
    x=ii*HH/16;dr=HH*(2-x)
    for b in (0,fmpq(1,2),1):
        ky=-2+b*x;uy=2+(1-b)*x;vy=jrred(b*x*(2-x));sub={3:ky,4:uy,5:vy}
        ans=(jrred(at(us,sub)-ud*uy.derivative(8)*dr),jrred(at(vn,sub)-vd*vy.derivative(8)*dr),at(cc,sub))
        print('H exact branch',b,[len(s) for s in ans],flush=True)
        assert not any(ans)
def hconv(q):
    terms=defaultdict(lambda:Z)
    for m,c in q.to_dict().items():
        a,b,h=map(int,m[6:9]);j=int(m[0]-m[1]);base=a+2*b+h-j;la=a
        if base<0:b-=base;h-=base;la+=2*base;base=0
        assert la>=0
        if base+la+b>deg:continue
        key=tuple(map(int,(m[3],m[4],m[5],h,base,la,b,m[2])));co=c*(-16*i)**h*i**int(m[9])
        for p,s in zip(pars,m[13:]):
            if s:co*=p**int(s)
        terms[key]+=red(co)
    return [(tuple((j,n) for j,n in enumerate(k) if n),red(v)) for k,v in terms.items() if v]
@lru_cache(None)
def hdata():return [(hconv(a),hconv(b)) for a,b in eliminate()]
def material(branch,x0=1):
    x0=fmpq(x0);k0=-2+branch*x0;u0=2+(1-branch)*x0;v0=branch*x0*(2-x0);st=[[cst(k0)+ed*K],[cst(u0)+ed*U],[cst(v0)+ed*V],[cst(x0)],[ed*T],[ed*L],[ed*P],[W]];cs=[];raw=hdata()
    for n in range(nmax+1):
        ev=jexp(n,st);du,dv,cons=(ev(*row) for row in raw);cs.append(cons[n])
        if n==nmax:break
        k,u,v,x,t,la,q,w=st
        def cv(a,b):return conv(a,b,n)
        def sm(a,b):return [red(s*b) for s in a]
        def add(*vs):return [red(sum(a,Z)) for a in zip(*vs)]
        def add0(a,b):a=a[:];a[0]+=b;return a
        a=add0(add(sm(q,-2*i),sm(cv(t,la),-2),sm(cv(la,w),2*i)),2);den=inverse(cv(x,add(a,sm(k,-1),sm(u,-1))),n)
        rs=[v,du,dv,None,sm(cv(t,a),-1),sm(cv(la,k),-1),cv(q,add(u,sm(k,-1))),add(sm(cv(la,add0(cv(w,w),pars[0])),-i),sm(cv(t,q),2))]
        for idx,vs in enumerate(rs):st[idx].append((O if n==0 else Z) if idx==3 else cv(den,vs)[n]/(n+1))
    return cs
def hreport(cs,b):
    ext=Path(f'h0-{str(b).replace("/","_")}-d{deg}-n{nmax}.dat');ext.write_text(repr([[(tuple(map(int,m)),str(c)) for m,c in x.to_dict().items()] for x in cs]));un=S.symbols('K U V');d=S.Symbol('d')
    a=[spoly(q).expand().coeff(d,1) for q in cs];A,Y=S.linear_eq_to_matrix(a,un);rk=A.rank();cols=list(A.T.rref()[1]);print('alpha',b,'normal rank',rk,'pivot rows',cols,flush=True)
    for row in A.T.nullspace():print('transverse',S.factor((row.T*Y)[0],extension=S.I),flush=True)
    if deg>=2:
        piv=list(A.rref()[1]);minor=A.extract(cols,piv);inv=minor.inv();fixed=[un[j] for j in piv];tmpY=Y[cols,:]-(A[cols,:]*S.Matrix(un)-minor*S.Matrix(fixed));sl=dict(zip(fixed,[S.expand(a) for a in inv*tmpY]));quad=S.Matrix([spoly(s).expand().coeff(d,2).xreplace(sl).expand() for s in cs]);h=S.Matrix([quad[j] for j in cols]);allrows=quad-A[:,piv]*inv*h
        t,l,p,w=S.symbols('T L P W');free=tuple(v for v in un if v not in fixed)
        for j,v in enumerate(allrows):
            if j in cols:continue
            px=S.Poly(S.expand(v),*free,t,l,p)
            print('quad H',b,j,[(m,S.factor(c,extension=S.I)) for m,c in px.terms()],flush=True)
if __name__=='__main__':
    halfbranches()
    for branch in (fmpq(0),fmpq(1,2),fmpq(1)):hreport(material(branch),branch)
