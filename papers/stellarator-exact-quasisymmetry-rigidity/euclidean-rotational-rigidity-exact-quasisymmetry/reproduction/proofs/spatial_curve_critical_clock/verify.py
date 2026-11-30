"""Rebuild R403 from the original Euclidean embedding, then verify its critical centre."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,gzip
import sympy as sp
import raw_fourth
import central_physical

def main():
    src=Path.cwd()
    rows=raw_fourth.build()
    with TemporaryDirectory() as work:
        os.chdir(work)
        try:
            assert not rows[0]
            for order, ab in [(2,(1,0)),(3,(0,2)),(4,(0,3))]:
                name='fourthFull_'+str(order)+'_'+str(ab[0])+'_'+str(ab[1])+'.txt.gz'
                with gzip.open(name,'wt') as stream:stream.write(str(rows[order-1][ab]))
            # The D used for differential elimination is an exact unit rescaling of the physical one.
            v,p=central_physical.read('2_1_0')
            d,f=central_physical.lower()
            assert v==-4 and central_physical.red(d-central_physical.t**2*p)==0
            print('D weights match the original slot.',flush=True)
            central_physical.prove()
        finally:os.chdir(src)
    r=sp.Symbol('r')
    for z,expect in [(-sp.Rational(1,36),{5}),(sp.Rational(5,2332),{-3})]:
        cube=sp.Poly(-32*z*r**3+(432*z+1)*r**2-1440*z*r+256*z-29,r).clear_denoms()[1].primitive()[1]
        assert set(cube.ground_roots())==expect
        print('Z =',z,'angular equation',sp.factor(cube.as_expr()),flush=True)
if __name__=='__main__':main()
