"""Rebuild the exclusion for strain growing faster than shear from the physical curl equations."""
from pathlib import Path
import os,subprocess,sys,tempfile
here=Path(__file__).resolve().parent
def run(name,*args,**envadd):
    env=os.environ.copy()
    for key,val in envadd.items():env[key]=str(val)
    p=subprocess.run([sys.executable,str(here/(name+'.py')),*args],env=env,text=True,capture_output=True)
    if p.returncode:raise RuntimeError(name+' '+str(args)+'\n'+p.stdout[-1300:]+'\n'+p.stderr[-1800:])
    msg=p.stdout.strip().splitlines();print(name,' '.join(args),msg[-1] if msg else 'verified',flush=True)
def main():
    with tempfile.TemporaryDirectory(prefix='qs-fast-shear-') as tmp:
        os.chdir(tmp)
        run('fast_full_profile_reduction')
        run('fast_relative_t_primary')
        run('fast_H_unit')
        run('fast_qa_physical')
        run('fast_wall_frobenius','b','qb','gb','ab',FW=12)
        run('fast_qb_graph')
        run('fast_mixed_axis_normal','QB',FD=1)
        run('fast_conic_normal',FD=1)
        run('fast_qg_normal')
        run('fast_mixed_axis_normal','M0','M1',FD=2)
        run('fast_H_inner_frobenius','0','b','qb','a','ab',FW=12)
        run('fast_H_inner_frobenius','1','b','qb',FW=9)
        run('fast_H_inner_frobenius','1/2','b','q','qb','a','ab',FW=9)
        run('fast_H_inner_frobenius','0','qa',HINORM='a',FW=12)
        run('fast_H_inner_frobenius','1/2','qa',HINORM='a',FW=12)
        for case,normal,order in [('qab','a',9),('qgb','g',9),('gab','a',10),('qga','a',12)]:
            run('fast_wall_frobenius',case,FFNORMAL=normal,FW=order,FNOGB=1)
            run('fast_primary_ideals',case)
if __name__=='__main__':main()
