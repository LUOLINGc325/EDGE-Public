"""Cold or cache-assisted verification of the finite positive-norm characteristic results."""
from pathlib import Path
import os,subprocess,sys
HERE=Path(__file__).resolve().parent
def task(name,env=None):
    params={**os.environ,**(env or {})};subprocess.run([sys.executable,str(HERE/name)],cwd=HERE,env=params,check=True)
def main():
    cold='--cold' in sys.argv
    task('finite_corner_system.py')
    if cold or not (HERE/'corner-full-U-num.json').exists():task('finite_exceptional.py')
    if cold or not (HERE/'jet-k2-all.pydata').exists():task('finite_band.py',{'DIAG_N':'2','DIAG_PROF':'all','DIAG_JETS':'1'})
    task('finite_k2weights.py')
    if cold or not (HERE/'mixed-q8.dat').exists():task('finite_mixed_face.py',{'FN':'8'})
    task('finite_exceptional_roots.py');task('finite_mixed_integral.py')
    if cold or not (HERE/'conic-7-8-d2-n5.dat').exists():task('finite_conic_normal.py',{'FD':'2','FN':'5'})
    task('finite_normal_checks.py')
    if cold or not (HERE/'h0-1_2-d2-n5.dat').exists():task('finite_Hnormal.py',{'FD':'2','FN':'5'})
    task('finite_Haxis_checks.py');task('finite_mixed_second.py',{'FINITE_MINIMUM':'1'});task('finite_h40source.py');task('finite_h40_terminal.py')
if __name__=='__main__':main()
