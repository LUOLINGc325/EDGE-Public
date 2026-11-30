"""Independent cold verification for s=2/3 and all specialized integration constants."""
from finite_characteristic_certificate import task,HERE
import sys
def main():
    cold='--cold' in sys.argv
    if cold or not (HERE/'corner-full-U-num.json').exists():task('finite_exceptional.py')
    if cold or not (HERE/'mixed-q8.dat').exists():task('finite_mixed_face.py',{'FN':'8'})
    task('finite_critical_jet.py');task('finite_mixed_integral.py');task('finite_critical_abel.py');task('finite_mixed_fibre_pivots.py')
    if cold or not (HERE/'mixed-second-h40-0-0.txt').exists():task('finite_mixed_second.py',{'FINITE_CRITICAL':'1'})
    task('finite_mixed_W.py',{'FINITE_CRITICAL':'1'});task('finite_mixed_invariant.py')
if __name__=='__main__':main()
