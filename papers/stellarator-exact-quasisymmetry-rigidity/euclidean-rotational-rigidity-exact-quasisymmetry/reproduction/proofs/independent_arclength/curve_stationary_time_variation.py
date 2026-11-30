"""Independent arclength-Taylor check of the two lowest bands of four physical curl slots."""
from collections import defaultdict
from pathlib import Path
from math import factorial
import argparse
import gzip
import re
import sys
from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp
from importlib.util import find_spec

product = Path(find_spec('orthogonal_axis_certificate').origin).resolve().parent
sys.path.insert(0, str(product / 'spatial_curve_strict_slow_fourth'))
import raw_fourth as physical

slots = ((2,1,0),(3,0,2),(3,2,0),(4,0,3))

def read_poly(path):
    indices = {n:i for i,n in enumerate(physical.names)}
    coeffs = {}
    for sign,term in re.findall(r'([+-]?)([^+-]+)', gzip.decompress(path.read_bytes()).decode().replace(' ', '').strip()):
        powers=[0]*len(indices)
        coeff=fmpq(-1 if sign=='-' else 1)
        for x in term.split('*'):
            if x[0].isdigit():
                coeff *= fmpq(x)
            else:
                n,_,j=x.partition('^')
                powers[indices[n]]=int(j) if j else 1
        assert tuple(powers) not in coeffs
        coeffs[tuple(powers)] = coeff
    return physical.R.from_dict(coeffs)

def raw_data(path):
    if path is None:
        original=physical.build()
        assert not original[0]
        return [original[n-1][i,j] for n,i,j in slots]
    return [read_poly(path/('fourthFull_%d_%d_%d.txt.gz'%slot)) for slot in slots]

def by_band(poly):
    bands=defaultdict(dict)
    clean=poly.subs({'h03':0,'h13':0})
    for powers,c in clean.to_dict().items():
        a,ia,*e=powers
        assert (a-ia)%2==0 and a*ia==0
        bands[(a-ia)//2][(0,0,*e)]=c
    return {j:physical.R.from_dict(cs) for j,cs in bands.items()}

def zero_identity(bands):
    g=physical.G
    w,L,A,m,k,h12,h30=[g[i] for i in ('w','L0','A','m','k','h12','h30')]
    O,Z=physical.O,physical.Z
    h=h12+A*(2*m-k)
    c=2*A*A*(2*m-k)-4*A*h12+5*A-6*h30
    d=2*h-4
    expected=(3*w*L+d*w*w+c)-g['L1']
    assert bands[0][-1] == expected
    # Ordinary (not divided-power) Taylor coefficients for the z=0 equations in arclength.
    wj,lj=[w],[L]
    for j in range(8):
        w2=sum((wj[i]*wj[j-i] for i in range(j+1)),Z)
        wl=sum((wj[i]*lj[j-i] for i in range(j+1)),Z)
        wj.append((w2+(A if j==0 else Z))/(j+1))
        lj.append((3*wl+d*w2+(c if j==0 else Z))/(j+1))
    image=[g[n] for n in physical.names]
    for j,r in enumerate(lj):image[3+j]=factorial(j)*r
    for (n,i,j),p in zip(slots,bands):
        assert min(p)==1-n
        assert not p[1-n].compose(*image)
        print('generic leading polynomial identically zero',n,i,j,'terms',len(p[1-n]),flush=True)

def stationary_rows(bands):
    # Distinct target ring. b and chi are independent generators.
    names=['b','chi','v',*physical.names[22:]]
    new=fmpq_mpoly_ctx.get(tuple(names))
    g=dict(zip(names,new.gens()))
    b,u,v=g['b'],g['chi'],g['v']
    m,k,h12=g['m'],g['k'],g['h12']
    O,Z=new.constant(1),new.constant(0)
    A=-b*b
    L=b*(1-u)
    g.update({'a':O,'ia':O,'w':b,'A':A,'h03':Z,'h13':Z,
              'h30':b*b*(h12-1-u/2),**{'L'+str(j):(Z if j else L) for j in range(9)},
              **{'M'+str(j):(Z if j else v) for j in range(9)}})
    image=[g[n] for n in physical.names]
    h=h12+A*(2*m-k)
    constant_D=8*b*L*(L*L+v*v-m*m)-4*A*(L*L+v*v-m*m)+(18-8*h)*v+4*m-k
    assert bands[0][0].compose(*image)==constant_D
    assert not bands[0][-1].compose(*image)
    W,V=[Z],[Z]
    for j in range(1,9):
        exponential=(2*b*u)**(j-1)
        V.append(3*b*V[-1]+(3*L+2*(2*h-4)*b)*W[-1]+constant_D*exponential)
        W.append(2*b*W[-1]+2*v*exponential)
    ans=[]
    for (n,i,kj),row in zip(slots,bands):
        left=row[2-n].compose(*image)
        for j in range(1,9):
            left+=row[1-n].derivative(3+j).compose(*image)*V[j]
        print('arclength variation',n,i,kj,'terms',len(left),flush=True)
        ans.append(sp.sympify(str(left).replace('^','**'),locals={x:sp.Symbol(x) for x in names}))
    assert ans[0]==0
    return ans[1:]

def joint_constraints(rows):
    b,u,v,m,k,h12,h04,h22,h40=sp.symbols('b chi v m k h12 h04 h22 h40')
    F=-12*b*b*h04-3*b*b*k*u+b*b*k+8*b*b*m*u-4*b*b*m-8*b*b*u*u*v+12*b*b*u*v-4*b*b*v+6*h12-2*h22-6
    from stationary_center_identity import third_center
    H=third_center(b*b,u,h12,h04,h22,h40)
    assert sp.expand(rows[0]-F)==0
    assert sp.expand(-2*rows[1]-H+6*b*b*F)==0
    expected=-sp.Rational(2,3)*b**3*(u-1)**2*(2*u-1)
    residual=sp.factor(rows[2]+sp.Rational(2,3)*b*(2*u-1)*(rows[1]+b*b*u*rows[0]))
    assert sp.expand(residual-expected)==0
    assert rows[0].diff(h22)==-2 and rows[1].diff(h40)==-12
    print('Q302 = F; -2 Q320 = H - 6 b^2 F; pivots = -2,-12',flush=True)
    print('Q403 + (2/3)b(2chi-1)(Q320+b^2 chi Q302) =',residual,flush=True)
    return residual,expected

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--raw-cache',type=Path)
    args=p.parse_args()
    bands=[by_band(row) for row in raw_data(args.raw_cache)]
    residual,expected=joint_constraints(stationary_rows(bands))
    zero_identity(bands)
    return residual,expected
if __name__=='__main__':main()
