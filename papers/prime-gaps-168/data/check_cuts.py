"""Combine the tilted cell estimates and check the ordinary Type I/II and III margins."""
from test_rates import *
from ast import literal_eval
from decimal import Decimal
lines=(here/'cuts_tilt.txt').read_text().splitlines()
v={'I':0,'E':0,'J':0}
last={'I':F('.00315'),'E':F('.004'),'J':F('.001')}
for row in lines[:-1]:
    k,l,u,t,z=row.split()
    assert F(l)==last[k] and F(u)>F(l) and int(t)>0
    last[k]=F(u)
    v[k]+=int(z)
assert v==literal_eval(lines[-1])
assert last['I']*3>=F('.26143') and last['E']==last['J']==C
assert 2*C<F('.26143') and 3*C/2<F('.22')
for top,scale,lower in [
    ('.5165604','.519721',('.00395966','.39269732','.01808143')),
    ('.5170004','.519510',('.00184466','.38685132','.01754165'))]:
    bounds=[]
    for s in map(F,('.499999','.49999999',top)):
        d=F(scale)-s
        om=max(F('1e-8'),s-F('.5')+F('2e-8'))/2
        bounds.append((1-54*om-15*d-5*F('.1003'),
                       1-68*om-14*d,
                       F('.1001')-F(1,18)-28*om/9-2*d/9))
    assert all(min(group)>=F(h)>0 for group,h in zip(zip(*bounds),lower))
    print('Table 3.1',top,*lower)
for key in v:
    print(key,rd(F(v[key],10**23),20))
a=F(v['I']+v['J']+1,2*10**23)
b=root(F('3.5')*bound(F('.22'),X)*F(v['E']+1,10**23))
assert a<F(4129400126,10**15) and b<F(75145391488,10**15)
assert bound(F('.2374'),X)<=F('.065660804439765')
assert bound(X,Y)<=F('.012909992586271')
print('inner loss/2, exterior loss',rd(a),rd(b))
print('remaining inner and outer energies',rd(bound(F('.2374'),X)),rd(bound(X,Y)))
