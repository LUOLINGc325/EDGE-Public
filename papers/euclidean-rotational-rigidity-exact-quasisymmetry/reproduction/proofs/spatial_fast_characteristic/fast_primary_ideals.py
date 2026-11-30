"""Characteristic-zero ideals on the multiple faces of the characteristic divisor."""
import os,re
from collections import defaultdict
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx
from fast_universal_physical import prod
from finite_singular import sg
import sys
R=fmpq_mpoly_ctx.get(('c','d','q','g','P','H'))
c,d,q,g,P,H=R.gens();Z=R.constant(0);O=R.constant(1)
def read(case):
    txt=Path('fast-wall-'+case+'.sing').read_text().split('ideal I=')[1].split(';')[0].split(',')
    axes={'c':(0,2),'d':(1,3),'Q':((2,3) if 'q' in case else (4,0)),'G':(3,0),'A':(4,0),'B':(5,3 if 'b' in case else 0)}
    rows=[]
    for row in txt:
        if 'inv' in row:continue
        parts=[defaultdict(fmpq),defaultdict(fmpq)]
        for item in re.finditer(r'([+-]?)\s*([^+-]+)',row):
            sign,mon=item.groups();co=fmpq(-1 if sign=='-' else 1);v=[0]*6;phase=0
            for factor in mon.strip().split('*'):
                pair=factor.strip().split('^');tag=pair[0];degree=int(pair[1]) if len(pair)>1 else 1
                if tag=='i':phase+=degree
                elif tag in axes:
                    idx,twist=axes[tag];v[idx]+=degree;phase+=twist*degree
                else:co*=fmpq(factor.strip())
            if case in ('gab','qga'):v[3]-=v[4]
            if case=='qga':v[2]-=v[5];v[3]-=2*v[5]
            assert min(v)>=0
            phase%=4;parts[phase%2][tuple(v)]+=co*(-1)**(phase//2)
        re0,im0=(R.from_dict(v) for v in parts);assert not (re0 and im0);rows.append(re0+im0)
    return rows
def run(case,plain=False):
    rows=read(case);f=rows[0]
    assert f.derivative(0).derivative(0).is_constant() and f.degrees()[0]==2
    coef=rows[2].derivative(5);assert coef and coef.is_constant()
    hval=-rows[2].compose(c,d,q,g,P,Z)/coef.leading_coefficient()
    seq=[f/f.leading_coefficient()]
    for idx,y in enumerate(rows):
        if idx in (0,2):continue
        k=y.compose(c,d,q,g,P,hval)%f
        if k:seq.append(k/k.leading_coefficient())
    if case in ('qab','qgb'):sat=q*(hval%f)
    elif case=='gab':sat=g
    else:sat=q*g
    active=[str(v) for j,v in enumerate(R.gens()) if any(r.degrees()[j]>0 for r in [*seq,sat])]
    src=[str(k) for k in seq]
    # Saturation is invariant under scaling the nonzero test by a rational unit.
    if not plain:active+=['iv'];src+=['iv*('+str(sat/sat.leading_coefficient())+')-1']
    target='size(J)==1 && J[1]==1'
    comparison=''
    if plain:
        comparison=('ideal K=1824*c+228+649*g-320*P,304*d+152-189*g+96*P,'
                    '1216*q+123*g-48*P,g^2,g*P,P^2;K=std(K);')
        target='size(reduce(K,J))==0 && size(reduce(J,K))==0 && vdim(J)==3 && reduce(q*g,J)==0'
    basis='std(I)' if os.environ.get('QS_DIRECT_BASIS')=='1' else 'modStd(I,1)'
    cmd='LIB "modstd.lib";ring R=0,('+','.join(active)+'),dp;option(redSB);ideal I='+','.join(src)+';ideal J='+basis+';'+comparison+'if('+target+'){"CHECKED";};quit;'
    out=sg(cmd);assert 'CHECKED' in out,(case,out[-600:])
    print('exact multiple-face ideal',case,'verified',flush=True)
if __name__=='__main__':
    for case in sys.argv[1:]:run(case,case=='qga')
