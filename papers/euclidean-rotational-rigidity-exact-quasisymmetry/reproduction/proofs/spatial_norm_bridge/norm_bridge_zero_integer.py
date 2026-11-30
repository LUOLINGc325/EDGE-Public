from norm_bridge_slow_integer import R,l,n,s,w,C,b,B,dd,pp,zero,one,P,physical_strain_rows,torsion_index,sys,fmpq
N=3;G=C;ig=b # G is the d in J=d/z, a positive real constant
def tr(f):return R.from_dict({m:c for m,c in f.to_dict().items() if m[2]<=N})
def rd(f):return (tr(f)%(l*l+n*n-G))%(G*ig-1)
def mul(a,*args):
    for q in args:a=rd(a*q)
    return a
def cf(f,j):return R.from_dict({(*m[:2],0,*m[3:]):c for m,c in f.to_dict().items() if m[2]==j})
def jets(th):
    p=w-s**3*l
    rt=(-mul(th,n),mul(th,l),rd(-s*p),rd(-1-w*w+2*s**3*(n+w*l)+P['A']*s**4))
    X=lambda f:rd(sum((mul(a,f.derivative(i)) for i,a in enumerate(rt)),zero))
    out=[]
    for x in (l,n):
        v=[x]
        for j in range(3):v.append(rd(X(v[-1])+(2*j-1)*mul(p,v[-1])))
        out.append(v)
    return out
def row(q,mx,zz):
    out=zero
    hp=12*G+2+P['A']*P['k1']
    for m,c in q.to_dict().items():
        et=2*mx-(m[0]-m[1])-2*m[2];ys=[]
        for i,grp in enumerate((m[3:7],m[torsion_index:torsion_index+4])):
            for j,ex in enumerate(grp):et-=(2*j-1)*ex;ys.extend([zz[i][j]]*int(ex))
        assert et>=0
        if et>N:continue
        p=c*s**int(et)*w**int(m[2])
        for a,ex in zip(pp,m[9:torsion_index]):
            if ex:p*=(zero if a in (P['m'],P['h03']) else hp if a==P['h12'] else a)**int(ex)
        out+=mul(p,*ys)
    return rd(out)
def go():
    raw=physical_strain_rows();inv=rd(sum((ig/8*(-s**3*n*(1+16*G)*ig/8)**j for j in range(N//3+1)),zero))
    th=mul(-inv,row(raw[0],1,jets(zero)));js=jets(th);assert row(raw[0],1,js)==0
    F,T=[row(p,mx,js) for p,mx in zip(raw[1:],(2,4))]
    print('leading',cf(F,0),cf(T,0),flush=True)
    # W=i is handled over R/(i^2+1); replace W itself by i after polynomial remainder.
    def im(f):return f%(w*w+1)
    W=w
    for h in range(1,N+1):
        images=list(R.gens());images[3]=W
        coeff=im(cf(rd(F.compose(*images)),h));d=im(cf(F,0).derivative(3))
        assert d==32*G*w
        W+=s**h*im(coeff*w*ig/32)
    images=list(R.gens());images[3]=W
    v=im(rd(T.compose(*images)))
    kin=rd(-1-W*W+2*s**3*(n+W*l)+P['A']*s**4)
    rt=(-mul(rd(th.compose(*images)),n),mul(rd(th.compose(*images)),l),rd(-s*(W-s**3*l)))
    drift=im(rd(kin-sum((mul(a,W.derivative(i)) for i,a in enumerate(rt)),zero)))
    assert not cf(v,0) and not cf(v,1) and not cf(v,2)
    assert cf(v,3)==-(768*G+60)*(l*w+n)
    for name,row0 in (('t',v),('transport',drift)):
        for h in range(N+1):
            c=cf(row0,h)
            if c:print(name,h,'degree',len(c),str(c)[:600],flush=True);break
if __name__=='__main__':
    if len(sys.argv)>1:N=int(sys.argv[1])
    go()
