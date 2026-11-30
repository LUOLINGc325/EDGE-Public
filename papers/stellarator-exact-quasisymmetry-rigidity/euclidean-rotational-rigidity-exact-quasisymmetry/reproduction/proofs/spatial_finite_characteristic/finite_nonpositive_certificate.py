"""Cold test for finite characteristic poles of bounded or vanishing strain norm."""
import subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
def run(name,*args):
    subprocess.run([sys.executable,name,*args],cwd=here,check=True)
if __name__=='__main__':
    if '--cold' in sys.argv:run('finite_positive_all_certificate.py','--cold')
    run('finite_Hvanish.py');run('finite_Hunit_residue.py');run('finite_Hunit_half.py')
    print('finite relative strain poles at bounded and vanishing J eliminated',flush=True)
