"""Build an isolated copy. Only integers, rational numbers and certified interval operations."""
import sys,shutil
from pathlib import Path
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve()
dst=here/'integer'
dst.mkdir(exist_ok=True)
for f in src.iterdir():
    if f.is_file():shutil.copyfile(f,dst/f.name)
for f in ('dyadic.py','series_int.py','fixed_input.py'):
    shutil.copyfile(here/f,dst/f)
def change(file,*pairs):
    p=dst/file
    s=p.read_text()
    for x,y in pairs:
        assert x in s,(file,x)
        s=s.replace(x,y)
    p.write_text(s)
change('test_profile.py',('from flint import arb,ctx','from dyadic import B as arb'),('ctx.prec=192',''))
change('test_gram.py',('from flint import arb_series','from series_int import Series as arb_series'),('ctx.cap=N',''))
change('shift_large.py',('from flint import acb,acb_series','from dyadic import Z as acb\nfrom series_int import complex_series as acb_series'))
change('test_abel.py',('from flint import ctx,arb','from dyadic import B as arb'),('ctx.prec=160',''),('return x if x<y else y','return x if x<y else y  # either choice bounds the minimum'))
change('test_moment.py',('from flint import ctx,arb,acb','from dyadic import B as arb,Z as acb'))
# All scalar divisions stay rational/dyadic. The max in shift_tilt uses an upper envelope.
change('shift_tilt.py',('max(A(F(1,b)),(-A(i*step*b/h)).exp())','max(A(F(1,b)).upper(),(-A(i*step*b/h)).exp().upper())'))
