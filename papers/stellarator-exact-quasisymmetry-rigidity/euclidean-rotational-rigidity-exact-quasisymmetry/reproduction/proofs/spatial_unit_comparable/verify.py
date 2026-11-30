"""Cold verification; uses one disposable directory and the local upstream physical rows."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

here=Path(__file__).resolve().parent
product=here.parent
env=os.environ.copy()
env['PYTHONDONTWRITEBYTECODE']='1'
env['PYTHONPATH']=str(product)
def run(name,*args,env_add=None,expected=()):
    env1={**env,**(env_add or {})}
    script=(here/name) if not isinstance(name,Path) else name
    result=subprocess.run([sys.executable,str(script),*args],env=env1,text=True,
                          stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode or not all(w in result.stdout for w in expected):
        raise RuntimeError(str(script)+' '+str(args)+'\n'+result.stdout[-5500:])
    lines=result.stdout.strip().splitlines()
    print(script.stem,*args,lines[-1] if lines else 'verified',flush=True)
def main():
    with tempfile.TemporaryDirectory(prefix='qs-comparable-') as scratch:
        os.chdir(scratch);env['QS_COMPARABLE_SCRATCH']=scratch
        run('unit_chart.py')
        run('indicial.py')
        run('regular_obstructions.py','half')
        run('regular_obstructions.py','zero')
        run('infinity_chart.py')
        run('infinity_jets.py','1','4')
        run('infinity_jets.py','2','1')
        run('finite_jets.py','generic','6')
        for value,degree in [('4','5'),('6','5'),('8','4'),('10','5'),('12','5')]:
            run('finite_jets.py',value,degree)
        run('constant_direction.py',expected=('Y nonconstant regular J[1]=1','J[2]=16*p-47',
            'J[3]=t+2','Y=0, varying x 0 J[1]=1','Y=0, varying x 1 J[1]=1',
            'h pivots gcd 1','2*x*(16*p - 35)/9'))
        run('constant_quartic.py')
        print('Verified every local chart used in the unit-norm comparable-pole exclusion.',flush=True)
if __name__=='__main__':
    main()
