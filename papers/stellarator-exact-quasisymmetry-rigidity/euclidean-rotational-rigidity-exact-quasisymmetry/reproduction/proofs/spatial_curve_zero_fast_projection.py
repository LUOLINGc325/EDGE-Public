import spatial_curve_projection_scale as f
import spatial_curve_projection_fibers as c
from math import prod
from flint import fmpq
def lin(p,k):
    return -(p-p.derivative(k)*c.gg[k]),p.derivative(k)
def res(u,v,k):
    v=c.prim(u.resultant(v,k));print('res',k,v.degrees(),len(v),flush=True);return v
def gcdall(L):
    z=L[0]
    for q in L[1:]:z=z.gcd(q)
    print('gcd degree',z.degrees(),flush=True);return z
def at(p,k,n):
    im=list(c.gg);im[k]=n if isinstance(n,type(c.z)) else c.r.constant(n)
    return c.prim(p.compose(*im))
def root(p,k):
    b,a=lin(p,k);assert a.is_constant() and b.is_constant()
    return (b/a).leading_coefficient()
def verify(raw,mode):
    pp,scale=f.equations(mode,raw);par=next((ww,oo) for ww in (0,1) for oo in (0,1) if all(c.val(q,ww,oo) is not None for q in pp.values()))
    P={k:c.val(q,*par) for k,q in pp.items() if k in ('o30','o31','j3','o40','o41','j4','j2')}
    a,d=lin(P.pop('j2'),2);v0=root(d,0)
    for k0 in (0,1,2):
        if k0==0:
            q0=at(a,0,v0);s0=root(q0,1)
            print('special D',v0,s0,flush=True)
            v={k:at(at(q,0,v0),1,s0) for k,q in P.items()}
            n,q=lin(v.pop('o30'),3);print('h pivot',str(q),flush=True);assert q.is_constant() and q
            v={k:c.plug(p,3,n,q) for k,p in v.items()}
            assert gcdall([v['o31'],v['j3']]).is_constant()
        if k0==1:
            v={k:c.trim(c.plug(p,2,a,d),d) for k,p in P.items()}
            nn,qq=lin(v['o30'],3);fac=c.trim(qq,d);v1=root(fac,0)
            print('special H',v1,flush=True)
            vs={k:at(p,0,v1) for k,p in v.items()};z=vs.pop('o30');assert not z.derivative(3)
            n,q=lin(vs['o31'],3);v3=c.plug(vs['j3'],3,n,q)
            assert gcdall([z,v3]).is_constant()
        if k0==2:
            v={k:c.trim(c.plug(p,2,a,d),d) for k,p in P.items()}
            nn,qq=lin(v.pop('o30'),3);v={k:c.trim(c.plug(p,3,nn,qq),d*qq) for k,p in v.items()}
            o31,j3=v.pop('o31'),v.pop('j3')
            z0=res(o31,j3,1)
            n,q=lin(v['o41'],4)
            r1=c.prim(q*v['j4']-v['j4'].derivative(4)*v['o41'])
            r2=c.prim(q*v['o40']-v['o40'].derivative(4)*v['o41'])
            assert not r1.derivative(4) and not r2.derivative(4)
            rr=[z0]
            r3=c.prim(v['o40'].derivative(4)*v['j4']-v['j4'].derivative(4)*v['o40'])
            for j,r in enumerate((r1,r2)):
                r=c.trim(r,d*qq*c.s);print('new row',j,r.degrees(),len(r),flush=True)
                rr.append(res(o31,r,1))
            g=gcdall(rr);g=c.trim(g,d*qq)
            print('after the two linear pivot fibers, remaining eliminant degree',g.degrees()[0],flush=True)

            if mode=='t':
                import spatial_curve_projection_number_field as ex
                yf=c.trim(g,c.v);gm=ex.check([o31,j3,r1,r2],yf)

                if len(gm)>1:
                    assert ex.inspect(yf,gm,a,d,scale,(o31,j3,r1,r2))
                else:assert len(gm)==1
            else:assert c.trim(g,c.v).is_constant()
            g0=gcdall([at(z,0,0) for z in (o31,j3,r1,r2)])
            assert c.trim(g0,c.s).is_constant()
    # G=0 and M!=0 from the original U formula.
    v={k:p for k,p in pp.items() if k in ('j2','j3','o30','o31','o40','o41','j4')}
    def scale(p):
        terms=[]
        for e,q in p.to_dict().items():
            if e[1]:continue
            n=int(e[0]-e[2]+par[0]*e[4]+par[1]*e[5])
            terms.append((n,(int(e[2]),int(e[4]),int(e[5])),q))
        if not terms:return c.z
        b=min(n for n,k,q in terms)
        return c.prim(c.r.from_dict({(0,(n-b)//2,*k):q for n,k,q in terms}))
    v={k:scale(p) for k,p in v.items()};c0=root(v.pop('j2'),1);print('G zero',c0,flush=True)
    v={k:at(p,1,c0) for k,p in v.items()}
    n,q=lin(v.pop('o30'),3);assert q.is_constant() and q
    assert gcdall([c.plug(v[k],3,n,q) for k in ('o31','j3')]).is_constant()
if __name__=='__main__':
    from spatial_curve_zero_fast_projection_rows import projected
    all_rows=projected()
    for kind in ('j','t'):
        verify(all_rows,kind)
        print('The two conjugate fast germs are separated by the',kind,'projection.',flush=True)
