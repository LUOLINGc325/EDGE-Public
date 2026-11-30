"""Supplemental H=1/2 and H=1 certificates after the two common cold entries."""
from finite_characteristic_certificate import task,HERE
import subprocess,sys
def main():
    if not (HERE/'h0-1-d2-n5.dat').exists():task('finite_Hnormal.py',{'FD':'2','FN':'5'})
    subprocess.run([sys.executable,'finite_Hgeneric.py','1/2','1'],cwd=HERE,check=True)
    task('finite_Hblow_linear.py');task('finite_mixed_second.py',{'FINITE_MINIMUM':'1','FINITE_H_REGULAR':'1'})
    task('finite_h40source.py')
if __name__=='__main__':main()
