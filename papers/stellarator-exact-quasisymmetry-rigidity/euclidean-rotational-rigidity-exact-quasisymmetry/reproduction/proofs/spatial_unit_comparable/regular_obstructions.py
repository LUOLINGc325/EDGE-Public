"""Regular Puiseux configurations at x=0 on t=0."""
import os, sys
from flint import fmpq_mpoly_ctx
from regular_jets import calc
from finite_singular import sg
from unit_chart import S
case=sys.argv[1];os.environ['CNOGB']='1'
states, residuals=calc(case,10 if case=='half' else 11)
if case=='half':
    # t_1=1 and x_1=a must be nonzero, E_1=c is free.
    source='ring R=0,(a,c,P,B,iv),dp;option(redSB);ideal I='+','.join(map(str,residuals))+',iv*a-1;ideal B0=std(I);B0;quit;'
    assert 'B0[1]=1' in sg(source)
else:
    # Euler B=0. Replace P by P/c, using only c!=0. Quotient reduction is polynomial.
    ring=fmpq_mpoly_ctx.get(('P','a','c','d'))
    basis=[]
    for row in residuals:
        data={}
        for mon,co in row.to_dict().items():
            ea,ec,ed,ee,ef,ep,eb=map(int,mon)
            if eb:continue
            assert not ee and not ef and ec>=ep
            data[(ep,ea,ec-ep,ed)]=co
        g=ring.from_dict(data)
        if basis:
            g=g%basis[0]
            assert not g or g.degrees()[0]<=1
        if g:basis.append(g/g.leading_coefficient())
    assert len(basis)==7 and basis[0].degrees()[0]==2
    assert [len(f) for f in basis]==[40,112,168,240,330,440,572]
    source=('LIB "modstd.lib";ring R=0,(P,a,c,d,iv),dp;option(redSB);ideal I='+
            ','.join(map(str,basis))+',iv*c*d-1;ideal B0=modStd(I,1);B0;quit;')
    assert 'B0[1]=1' in sg(source)
print('Verified regular',case,'unit ideal over Q.')
