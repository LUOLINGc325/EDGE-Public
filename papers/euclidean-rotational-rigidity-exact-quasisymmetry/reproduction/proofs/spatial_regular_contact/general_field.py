from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json
import os
from flint import fmpq,fmpq_mpoly_ctx
from spatial_null_contact_jets import physical_row
from spatial_contact_certificate import physical_strain_rows
from spatial_null_first_correction import equivalent_rows
ctx=fmpq_mpoly_ctx.get(('L','iL','D','iD','k','iK','E','u','v','q','A','m','k1','H','h04'))
L,iL,D,iD,k,iK,E,u,v,q,A,m,k1,H,h04=ctx.gens();z=ctx.constant(0);o=ctx.constant(1)
eta=m*m+3*H;W=D+1-4*L;h12=(41+16*A*k1-32*A*m)/16
r0=L*(W+1)*iD*(k-1);b0=r0+2*(L+1);d0=4*(r0*(L+1)-L*(L+1)+W-L)
r,b,d=r0+u,b0+v,d0+q;N=-eta**3*iL*iK*E**2/2
order=2

def weight(es):return sum(es[6:10]);

def red(poly):
    out={}
    for ex,c in poly.to_dict().items():
        if weight(ex)>order:continue
        e=list(ex)
        for i in (0,2,4):
            h=min(e[i],e[i+1]);e[i]-=h;e[i+1]-=h
        ee=tuple(e);out[ee]=out.get(ee,0)+c
    return ctx.from_dict(out)

def conv(raw):
    groups=defaultdict(dict)
    for ex,coef in raw.to_dict().items():
        e=list(ex);en,hp,np=map(int,(e[11],e[10],e[3]));
        if en+2*np>order:continue
        e[11]=e[10]=e[3]=0;powers=tuple(e[7:10]);e[7:10]=[0]*3;groups[en,hp,np,powers][tuple(e)]=coef
    out={};base=(W,L,iL,z,r,b,d,z,z,z,z,z,A,m,k1,h12,H,h04)
    for (en,hp,np,powers),terms in groups.items():
        g=red(raw.context().from_dict(terms).compose(*base));g=g/eta if hp and not en else g*eta**(en-hp)
        out[powers]=out.get(powers,z)+red(g*k**hp*E**en*N**np)
    return out

def build():
    rows=[conv(physical_row(g,height,phase)) for g,height,phase in zip(equivalent_rows(physical_strain_rows()),(4,5,7),(0,1,1))]
    dx=2*(W-L);dl=red(L*(r-b-dx)+b*N);dw=red(W*W+1+2*(L-N)-A*eta**2*E**2-W*dx);dD=4*dl+dw
    field=list(map(red,(dl,-iL*iL*dl,dD,-iD*iD*dD,-2*r*k,2*r*iK,-dx*E,z,z,z)))
    def along(g):return red(sum((red(g.derivative(i)*v) for i,v in enumerate(field) if v),z))
    def subst(row,jets):
        out=z
        for ex,v in row.items():
            for j,n in enumerate(ex):
                for _ in range(int(n)):v=red(v*jets[j])
            out+=v
        return red(out)
    assert rows[0][1,0,0]==-16 and rows[1][0,0,1]==16
    radial=subst(rows[0],(z,z,z))/16
    field[7]=red(radial-r*r-b*b-r*dx-along(r0));field[8]=red(d-2*r*b-b*dx-along(b0));third=red(along(radial)+(2*dx+r)*radial+b*d)
    ang=-subst(rows[1],(radial,third,z))/16;field[9]=red(ang-b*radial-r*d-2*dx*d-along(d0))
    res=-subst(rows[2],(radial,third,ang))/32
    assert all(all(weight(e)>=1 for e in v.to_dict()) for v in [*field[6:],res]);return field,res

def band(g):
    out=[{} for _ in range(order+1)]
    for e,c in g.to_dict().items():out[weight(e)][e]=c
    return [ctx.from_dict(d) for d in out]

def evolve(field,res,last):
    yield res
    fs=list(map(band,field))
    for j in range(1,last+1):
        out=[z]*(order+1)
        for dg,p in enumerate(band(res)):
            if not p:continue
            for i,parts in enumerate(fs):
                derv=p.derivative(i)
                if not derv:continue
                n=dg-int(i>=6)
                for j2 in range(max(0,-n),min(order,order-n)+1):
                    if parts[j2]:out[n+j2]+=derv*parts[j2]
        res=sum(map(red,out),z);print('Lie',j,len(res),flush=True);yield res
