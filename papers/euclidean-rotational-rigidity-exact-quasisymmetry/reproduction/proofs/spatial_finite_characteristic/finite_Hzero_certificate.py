"""Auxiliary exact source checks for the inner cubic-elliptic H alpha=0 argument."""
from finite_characteristic_certificate import task,HERE
from pathlib import Path
import subprocess,sys
def main():
    subprocess.run([sys.executable,'finite_Hgeneric.py','0'],cwd=HERE,check=True)
    task('finite_Hpure.py');task('finite_Hzero_end.py');task('finite_mixed_boundary.py')
if __name__=='__main__':main()
