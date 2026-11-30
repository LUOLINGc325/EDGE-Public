from collections import defaultdict
from fractions import Fraction
import json
import os
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx
from spatial_null_contact_jets import physical_row
from spatial_contact_certificate import physical_strain_rows
from spatial_null_first_correction import equivalent_rows

NAMES=('L','iL','D','iD','a','E','u','v','q','A','m','k1','h12','H03','h04')
ctx=fmpq_mpoly_ctx.get(NAMES)
L,iL,D,iD,a,E,u,v,q,A,m,k1,h12,H03,h04=ctx.gens(); zero=ctx.constant(0); one=ctx.constant(1)
wt=tuple(map(int,os.environ.get('REG_WEIGHTS','1,3,2,2,2').split(',')))
order=int(os.environ.get('REG_ORDER','6'))
invk=sum(((-a)**n for n in range(order+1)),zero)

def weight(e): return sum(int(i)*j for i,j in zip(e[4:9],wt))

def red(poly):
    d={}
    for ex,c in poly.to_dict().items():
        if weight(ex)>order: continue
        es=list(ex)
        for i in (0,2):
            t=min(es[i],es[i+1]); es[i]-=t; es[i+1]-=t
        e=tuple(es); d[e]=d.get(e,0)+c
    return ctx.from_dict(d)

def conv(raw):
    # E_projective=eta*E, h=(1+a)/eta.  Collect the h/E^0 coefficients before dividing by eta.
    # jet coordinates occur only up to the displayed orders in c,j,f.
    eta=m*m+3*H03; W=D+1-4*L
    r0=L*(W+1)*iD*a;b0=r0+2*(L+1);d0=4*(r0*(L+1)-L*(L+1)+W-L)
    fgens=raw.context().gens();fr=raw.context();
    parts=defaultdict(dict)
    for ex,c0 in raw.to_dict().items():
        en,hp,np=map(int,(ex[11],ex[10],ex[3]));
        if wt[1]*(en+2*np)>order: continue
        e=list(ex); e[11]=e[10]=e[3]=0; powers=tuple(e[7:10]);e[7:10]=[0]*3
        part=parts[hp,en,np,powers];part[tuple(e)]=c0
    base=(W,L,iL,zero,r0+u,b0+v,d0+q,zero,zero,zero,zero,zero,A,m,k1,h12,H03,h04)
    answer={}
    for (hp,en,np,powers),terms in parts.items():
        F=red(fr.from_dict(terms).compose(*base))
        if hp and not en: F=F/eta
        else: F=red(F*eta**(en-hp))
        factor=(1+a)**hp * E**en * (-eta**3*iL*E**2*invk/2)**np
        answer[powers]=answer.get(powers,zero)+red(F*factor)
    return answer

def build():
    rawrows=[physical_row(p,ht,phase) for p,ht,phase in zip(equivalent_rows(physical_strain_rows()),(4,5,7),(0,1,1))]
    rows=list(map(conv,rawrows))
    W=D+1-4*L; eta=m*m+3*H03; N=red(-eta**3*iL*E**2*invk/2)
    r0=L*(W+1)*iD*a;b0=r0+2*(L+1);d0=4*(r0*(L+1)-L*(L+1)+W-L)
    r=r0+u;b=b0+v;d=d0+q
    dx=2*(W-L);dl=red(L*(r-b-dx)+b*N);dw=red(W*W+1+2*(L-N)-A*eta**2*E**2-W*dx); dD=4*dl+dw
    field=list(map(red,(dl,-iL**2*dl,dD,-iD**2*dD,-2*r*(1+a),-dx*E,zero,zero,zero)))
    def along(g): return red(sum((red(g.derivative(i)*velocity) for i,velocity in enumerate(field) if velocity),zero))
    def subst(row,jets):
        out=zero
        for powers,z in row.items():
            for j,n in enumerate(powers):
                for _ in range(int(n)):
                    z=red(z*jets[j])
            out+=z
        return red(out)
    assert rows[0].get((1,0,0))==-16 and rows[1].get((0,0,1))==16
    radial=subst(rows[0],(zero,zero,zero))/16
    field[6]=red(radial-r*r-b*b-r*dx-along(r0));field[7]=red(d-2*r*b-b*dx-along(b0))
    third=red(along(radial)+(2*dx+r)*radial+b*d);ang=-subst(rows[1],(radial,third,zero))/16
    field[8]=red(ang-b*radial-r*d-2*dx*d-along(d0))
    residual=-subst(rows[2],(radial,third,ang))/32
    assert all(all(weight(e)>=wt[i] for e in f.to_dict()) for i,f in enumerate(field[4:]))
    return field,residual
