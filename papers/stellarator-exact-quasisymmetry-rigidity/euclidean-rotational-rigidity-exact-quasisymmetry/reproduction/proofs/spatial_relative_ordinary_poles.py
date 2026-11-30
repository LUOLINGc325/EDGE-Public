"""Finite-z relative ordinary polar exclusions, directly from the original curl rows.

Pass an optional path to Singular as the sole command-line argument.
Polynomial inputs are passed to the installed Singular process.
"""
import sys

def singular(source):
    from certificate_singular import run_singular
    output = run_singular(source, binary=sys.argv[1] if len(sys.argv)>1 else None, options=('--no-stdlib', '-q'))
    return [line.strip() for line in output.splitlines() if line.strip() and not line.lstrip().startswith('//')]

def finite_ordinary():
    from spatial_contact_certificate import physical_strain_rows, torsion_index as ti
    from planar_axis_certificate import ia, w as physical_w, relation, names

    def load():
        D,F,T=physical_strain_rows()
        F=(F+5*ia**2*physical_w**2*D/3)%relation
        return [tuple((tuple(map(int,e)),str(c)) for e,c in row.to_dict().items()) for row in (D,F,T)]
    from flint import fmpq_mpoly_ctx,fmpq
    from functools import lru_cache
    from math import factorial
    import sympy as s
    ctx=fmpq_mpoly_ctx.get(('e','W','A','k1','m','h03','j','rs','os','ds'))
    gen=ctx.gens();ep,W,A,kp,mp,hp,jp,rs,os,ds=gen
    one=ctx.constant(1);zero=ctx.constant(0);mod=ep**3
    profile={'A':(A,2),'k1':(kp,1),'m':(mp,1),'h03':(hp,2)}
    def red(p):return p%mod
    def smul(a,b,N):
        return [red(sum((a[j]*b[k-j] for j in range(k+1) if a[j] and b[k-j]),zero)) for k in range(N+1)]
    def sinv(a,N):
        out=[one];assert a[0]==one
        for k in range(1,N+1):out.append(red(-sum((a[j]*out[k-j] for j in range(1,k+1) if a[j] and out[k-j]),zero)))
        return out
    def spow(a,k,N):
        out=[one]+[zero]*N
        while k:
            if k%2:out=smul(out,a,N)
            k//=2
            if k:a=smul(a,a,N)
        return out
    @lru_cache(None)
    def terms():
        out=[]
        for row,H in zip(load(),(4,5,7)):
            pack=[]
            for e,c in row:
                grade=sum((j+1)*n for group in (e[3:9],e[ti:]) for j,n in enumerate(group))
                gap=H-grade
                if gap>2:continue
                assert gap>=0
                ze=(e[0]-e[1])//2;we=e[2];fw=ze+we-gap;co=ctx.constant(fmpq(c))*ep**gap
                for nm,n in zip(names[9:ti],e[9:ti]):
                    if n: x,sw=profile[nm];co*=x**n;fw+=sw*n
                assert fw in (0,-3)
                if fw:co*=jp
                pack.append((ze,we,tuple(e[3:7]),tuple(e[ti:ti+4]),co))
            out.append(pack)
        return out
    def value(row,N,z,w,l,m):
        zi=sinv(z,N)
        @lru_cache(None)
        def powr(idx,e):
            if idx>=2:
                data,order=(l,m)[int(idx>=6)],(idx-2)%4
                base=[data[j+order]*(factorial(j+order)//factorial(j)) for j in range(N+1)]
            elif idx==0:base=z if e>=0 else zi
            else:base=w
            return spow(base,abs(e),N)
        total=zero
        for ze,we,lj,mj,co in row:
            ints=[(0,ze),(1,we),*[(2+j,e) for j,e in enumerate(lj) if e],*[(6+j,e) for j,e in enumerate(mj) if e]]
            seq=[one]+[zero]*N
            for j,e in ints:
                if e:seq=smul(seq,powr(j,e),N)
            total+=seq[N]*co
        return red(total)
    def jets(ell,ang,nmax=5):
        ell=fmpq(ell);ang=fmpq(ang);J=ell**2+1;r=rs*ep;o=ang+os*ep;d=-2*ell*ang+ds*ep
        Tmax=nmax+3;z=[zero]*(Tmax+1);w=[zero]*(Tmax+1);l=[zero]*(Tmax+4);m=[zero]*(Tmax+4)
        z[0]=one;w[0]=W;l[0]=ctx.constant(ell);m[0]=one;l[1]=ell*r-o;m[1]=r+ell*o
        l[2]=-d/2;m[2]=ell*d/2;dd,ff,tt=terms()
        c=value(dd,0,z,w,l,m)/(16*J);l[2]+=ell*c/2;m[2]+=c/2
        def move(k):
            def cv(a,b):return red(sum((a[j]*b[k-j] for j in range(k+1)),zero))
            z[k+1]=red(2*(ep*cv(z,w)-cv(z,l))/(k+1))
            w[k+1]=red((2*cv(z,m)+ep*(cv(w,w)-cv(z,z)+(A if not k else zero)))/(k+1))
        move(0)
        for k in range(1,nmax+2):
            if k>1:move(k-1)
            radial=value(dd,k,z,w,l,m)/(16*(k+1)*(k+2))
            tangent=-value(ff,k-1,z,w,l,m)/(16*k*(k+1)*(k+2))
            l[k+2]=(ell*radial-tangent)/J;m[k+2]=(radial+ell*tangent)/J
        vals=[value(tt,k,z,w,l,m) for k in range(nmax+1)]
        assert all(all(e[0]==2 for e in p.to_dict()) for p in vals)
        vals=[p//(ep**2) for p in vals]
        sp=s.symbols(' '.join(ctx.names()));ss=[]
        for p in vals:
            total=0
            for e,c in p.to_dict().items():
                v=s.Rational(str(c))
                for j,ex in enumerate(e):
                    if ex:v*=sp[j]**int(ex)
                total+=v
            ss.append(total)
        mat,source=s.linear_eq_to_matrix(ss,sp[-3:]);assert not any(x.free_symbols for x in mat)
        return mat,-source,s.Matrix([s.factor((v.T*(-source))[0]) for v in mat.T.nullspace()])
    def main():
        W=s.Symbol("W")
        for ell,o in [(7,8),(1,0),(-1,0)]:
            mat,source,out=jets(str(ell),str(o),4)
            assert mat.rank()==3
            if ell==7:
                assert s.expand(out[0]-s.Rational(32000000,819)*(686*W-17067))==0
                assert s.expand(out[1]+s.Rational(128000000,9)*(28*W-1041))==0
                assert s.Poly(out[0],W).gcd(s.Poly(out[1],W)).degree()==0
            else:
                assert out[0]==-2048*ell
            print(ell,o,mat.rank(),list(out),flush=True)

    main()

def bounded_torsion_shear():
    from collections import defaultdict
    from math import prod
    import sympy as s
    from flint import fmpq, fmpq_mpoly_ctx
    from spatial_arclength_certificate import reduced_rows
    from spatial_contact_certificate import torsion_index
    from planar_axis_certificate import names,ia,w,relation
    ctx=fmpq_mpoly_ctx.get(('Z','iZ','p0','p1','p2','t0','t1','t2',*names[9:torsion_index]))
    g=ctx.gens();Z,iZ,*_=g;p=g[2:5];t=g[5:8];pr=g[8:];pp=dict(zip(names[9:torsion_index],pr));zero=ctx.constant(0);one=ctx.constant(1)
    def red(v):
        d=defaultdict(lambda:fmpq(0))
        for e,c in v.to_dict().items():
            h=list(map(int,e));j=min(h[0],h[1]);h[0]-=j;h[1]-=j;d[tuple(h)]+=c
        return ctx.from_dict({k:c for k,c in d.items() if c})
    def mult(a,b):
        return tuple(sum((a[j]*b[k-j] for j in range(k+1)),zero) for k in range(3))
    def jets(data,gamma):
        V=pp['A']+Z**2+2*Z*(pp['m']-t[0]);K=(one,zero,V);out=[data]
        for j in range(6):
            data=mult(K,tuple((j-gamma-n)*co for n,co in enumerate(data)))
            out.append(data)
        return out
    def raw(row,ht):
        pj,tj=jets(p,1),jets(t,0);out=[zero,zero,zero]
        for ex,c in row.to_dict().items():
            e=tuple(map(int,ex));pow=e[2]+sum((j-1)*a for j,a in enumerate(e[3:9]))+sum(j*a for j,a in enumerate(e[torsion_index:]))
            gap=ht-pow;assert gap>=0
            if gap>2:continue
            ze=(e[0]-e[1])//2
            base=fmpq(c)*(Z if ze>=0 else iZ)**abs(ze)*prod(a**n for a,n in zip(pr,e[9:torsion_index]) if n)
            coef=(one,zero,-ze*p[0])
            for seq,pat in zip((pj,tj),(e[3:9],e[torsion_index:])):
                for a,n in zip(seq,pat):
                    for _ in range(n):coef=mult(coef,a)
            for n in range(gap,3):out[n]+=base*coef[n-gap]
        return [red(x) for x in out]
    def verify():
        D,F,T=reduced_rows();F=(F+5*ia**2*w*w*D/3)%relation
        d,f,tt=[raw(row,ht) for row,ht in zip((D,F,T),(2,4,6))]
        imgs=list(g)
        for n,(dp,dt) in enumerate([(-56,224),(-16,320),(56,240)]):
            pi,ti=2+n,5+n
            imgs[pi]=imgs[ti]=zero
            fi=red(f[n].compose(*imgs));imgs[ti]=red(-fi/dt)
            di=red(d[n].compose(*imgs));imgs[pi]=red(-di/dp)
            assert red(d[n].compose(*imgs))==red(f[n].compose(*imgs))==zero
            st=red(tt[n].compose(*imgs))
            if n<2:
                assert not st
            if n==2:
                vars=s.symbols('Z iZ '+' '.join(names[9:torsion_index]));z,iz,*prof=vars
                poly=0
                for e,c in st.to_dict().items():
                    poly+=s.Rational(str(c))*z**int(e[0]-e[1])*prod(q**int(k) for q,k in zip(prof,e[8:]) if k)
                num,den=s.fraction(s.factor(poly));print('factorized',num,'/',den,flush=True)
                params=dict(zip(names[9:torsion_index],prof))
                A,m=params['A'],params['m']
                expected=(377600*z**3+25600*m*z**2-(120736*A+28800*m**2)*z
                          +36848*A*m-18424*A*params['k1']+18424*params['h12']-28028)
                assert s.expand(343*poly-expected)==0

    verify()

def local_dimensions():
    from spatial_homogeneous_certificate import build_system
    from flint import fmpq_mpoly_ctx
    ctx=fmpq_mpoly_ctx.get(('x','w','l','r','o','y'))
    x,w,l,r,o,y=ctx.gens();zero=ctx.constant(0);one=ctx.constant(1)
    _,rows=build_system(7)
    for ell in (0,1,-1):
        center=(x,w,l+ell,one,r,o,y-8*ell,zero,zero,zero,zero)
        pp=[p.compose(*center) for p in rows]
        if ell:
            pp=[ctx.from_dict({k:v for k,v in p.to_dict().items() if sum(k)<=7}) for p in pp]
        header='ring R='+('0' if ell else '101')+',(x,w,l,r,o,y),ds;\noption(redSB);\nideal I='+','.join(str(q) for q in pp)+';\n'
        if ell:
            data=singular(header+'vdim(std(I+maxideal(7)));vdim(std(I+maxideal(8)));quit;')
            assert data==['9','10'],data
        else:
            data=singular(header+'ideal G=std(I);dim(G);vdim(G);quit;')
            assert data==['0','72'],data
        print('local',ell,data,flush=True)

def ordinary_shear_curve():
    from spatial_homogeneous_certificate import build_system
    import sympy as s
    from functools import lru_cache
    w,l,m,r,b,y=s.symbols('w l m r b y')
    field,C=build_system(0)
    def expr(p,fac=1):
        imgs=(s.Integer(0),w,l,s.I*m,r,-s.I*b,-s.I*y,0,0,0,0)
        return s.expand(sum(s.Rational(str(c))*s.prod(im**int(n) for im,n in zip(imgs,e) if n) for e,c in p.to_dict().items())*fac)
    basic=[expr(field[j],fc) for j,fc in [(1,1),(2,1),(3,-s.I),(4,1),(5,s.I),(6,s.I)]]
    constraint=expr(C[0])
    def chart(case):
        if case=='L':scale=l;U=(m,r,b,y);st={m:1,r:0,b:2,y:3}
        else:scale=r;U=(l,m,b,y);st={l:0,m:0,b:1,y:-2}
        variables=(w,l,m,r,b,y);q=basic[variables.index(scale)].subs(scale,1)
        rates=[s.expand(basic[variables.index(x)].subs(scale,1)-(2 if x==y else 1)*q*x) for x in U]
        A=(w-q);Q=s.expand(constraint.subs(scale,1));vals={**st,w:0}
        J=s.Matrix([[v.diff(x).subs(vals) for x in U] for v in rates])
        assert A.subs(vals)==2 and all(f.subs(vals)==0 for f in rates) and Q.subs(vals)==0
        return U,st,rates,A,Q,J
    from flint import fmpq_mpoly_ctx,fmpq
    from math import prod
    def calc(case,N):
        U,st,G,A,Q,J=chart(case)
        ctx=fmpq_mpoly_ctx.get(('a','b','c','d','e','g'))
        par=ctx.gens();zs=ctx.constant(0);os=ctx.constant(1);nodes=[(w,0)]+[(x,st[x]) for x in U]
        fs=[s.Poly(p,*(x for x,_ in nodes)) for p in [*G,A,Q]]
        series=[[ctx.constant(v)]+[zs]*N for x,v in nodes]
        series[0][1]=os
        def mult(q,p,k):return [sum((q[i]*p[j-i] for i in range(j+1) if q[i] and p[j-i]),zs) for j in range(k+1)]
        def value(row,k):
            @lru_cache(None)
            def mp(i,m):
                if m==1:return series[i][:k+1]
                return mult(series[i],mp(i,m-1),k)
            ans=zs
            for e,co in row.terms():
                pp=[ctx.constant(fmpq(str(co)))]+[zs]*k
                for i,ep in enumerate(e):
                    if ep:pp=mult(pp,mp(i,ep),k)
                ans+=pp[k]
            return ans
        eq=[];np=0
        for k in range(1,N+1):
            acoef=[value(fs[4],j) for j in range(k+1)]
            rhs=[value(row,k)-sum((acoef[k-j]*j*series[i+1][j] for j in range(1,k)),zs) for i,row in enumerate(fs[:4])]
            B=2*k*s.eye(4)-J;I=B.T.rref()[1];K=B.rref()[1];free=[j for j in range(4) if j not in K]
            for j in free:series[j+1][k]=par[np];np+=1
            rhs=[c-sum((fmpq(str(B[i,j]))*series[j+1][k] for j in free),zs) for i,c in enumerate(rhs)]
            inv=B.extract(I,K).inv()
            pv=[sum((fmpq(str(inv[i,j]))*rhs[rr] for j,rr in enumerate(I)),zs) for i in range(len(K))]
            for i,j in enumerate(K):series[j+1][k]=pv[i]
            comp=[rhs[i]-sum((fmpq(str(B[i,j]))*p for j,p in zip(K,pv)),zs) for i in range(4) if i not in I]
            comp.append(value(fs[-1],k));eq.extend(x for x in comp if x)

        if case=='L':ordinary=series[1][2]
        else:ordinary=(series[1][1]+series[2][1])*(series[1][2]-series[2][2])

        eq.append(par[-1]*ordinary-1)
        source='ring R=0,(a,b,c,d,e,g),dp;\nideal I='+','.join(str(p) for p in eq)+';\nideal G=std(I);G;quit;\n'
        out=singular(source)
        assert out==['G[1]=1'],out
        print('W=1 ordinary projective curve',case,'resonance parameters',np,out,flush=True)
    for branch in ('L','R'):calc(branch,8)

if __name__=='__main__':
    finite_ordinary()
    bounded_torsion_shear()
    local_dimensions()
    ordinary_shear_curve()
