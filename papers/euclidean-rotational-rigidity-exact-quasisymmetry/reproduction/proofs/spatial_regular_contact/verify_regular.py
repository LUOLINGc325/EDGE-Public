"""Rebuild the regular-contact certificate from the original three physical rows."""
import os
from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
common_env=dict(os.environ)
common_env["PYTHONPATH"]=os.pathsep.join(filter(None,(str(here.parent),common_env.get("PYTHONPATH"))))
for mode,weights,order in [('ordinary','1,3,2,2,2','7'),('resonance','1,1,1,1,1','2')]:
    env=dict(common_env,REG_ORDER=order,REG_WEIGHTS=weights,PYTHONDONTWRITEBYTECODE='1')
    subprocess.run([sys.executable,str(here/'unit_certificate.py'),mode],env=env,check=True)
subprocess.run([sys.executable,str(here/'nonunit_certificate.py')],env=common_env,check=True)
print('All nondegenerate regular contacts excluded.',flush=True)
