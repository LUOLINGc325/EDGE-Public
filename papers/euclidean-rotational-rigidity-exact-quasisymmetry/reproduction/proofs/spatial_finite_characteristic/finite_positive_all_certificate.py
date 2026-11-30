"""Regenerate every finite J-pole case with s>0 directly from the product physical rows."""
import subprocess,sys
from finite_characteristic_certificate import task,HERE
def main():
    if '--cold' in sys.argv:subprocess.run([sys.executable,'finite_characteristic_certificate.py','--cold'],cwd=HERE,check=True)
    else:task('finite_characteristic_certificate.py')
    task('finite_critical_certificate.py');subprocess.run([sys.executable,'finite_Hgeneric.py','1/2'],cwd=HERE,check=True)
    task('finite_Hzero_end.py');task('finite_Hzero_frobenius.py');task('finite_mixed_boundary.py');task('finite_scale_source.py');task('finite_mixed_otherend.py');task('finite_far_linear_gate.py');task('finite_Hone_unit.py')
if __name__=='__main__':main()
