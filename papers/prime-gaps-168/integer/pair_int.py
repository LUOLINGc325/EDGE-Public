"""Run in integer/. Replace real matrix inversions with exact rational inversions."""
from pathlib import Path
def change(file,*pairs):
    p=Path(file+'.py')
    s=p.read_text()
    for x,y in pairs:
        assert x in s,(file,x)
        s=s.replace(x,y)
    p.with_name(file+'_int.py').write_text(s)
change('check_pair',
 ('from flint import arb, arb_mat, fmpz_mat, ctx','from flint import fmpz_mat\nfrom dyadic import B as arb'),
 ('ctx.prec=208','def rational(x):return arb(int(x.numerator))/int(x.denominator)'),
 ('arb_mat(', 'fmpz_mat('),
 ('val=(v.transpose()*inv(t,d)*v)[0,0]','val=rational((v.transpose()*inv(t,d)*v)[0,0])'),
 ('q=[G[0,j] for j in range(18-d)]','q=[rational(G[0,j]) for j in range(18-d)]'),
 ('unit*Q*G[0,0]', 'unit*Q*q[0]'),
 ('assert result==14416809448>0',"assert result==14416809448>0  # only checks the old ledger; see settle.py for the independent one"))
change('check_shift',('from flint import arb,ctx','from dyadic import B as arb'),('ctx.prec=192',''))
