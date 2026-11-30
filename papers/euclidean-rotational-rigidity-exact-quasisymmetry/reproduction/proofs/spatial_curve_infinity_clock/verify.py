"""Rebuild the fourth physical curl, in each disjoint meromorphic chart."""
from pathlib import Path
import os,subprocess,sys
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
prod=here.parent
sys.path.insert(0,str(prod))
if len(sys.argv)==1:
    for chart in ('P','M','slow','Nfull','W','T','N','W0','T0','B'):
        subprocess.run([sys.executable,'-B',str(Path(__file__).resolve()),chart],check=True)
else:
    chart=sys.argv[1]
    if chart=='slow':
        from slow_clock import verify
        verify()
        sys.exit()
    os.environ['QS_INF_CHART']='N' if chart=='Nfull' else chart.rstrip('0')
    os.environ['QS_NOANG']='1' if chart in ('T','N','W0','T0','B') else '0'
    if chart=='Nfull':
        from zero_angle import angular_entry
        angular_entry()
        sys.exit()
    if chart in ('N','B','W0','T0'):
        from zero_angle import support_near_origin, one_sided_support, deepest
        if chart=='N':support_near_origin()
        elif chart=='B':deepest()
        else:one_sided_support()
        sys.exit()
    if chart in ('W','T'):
        if chart=='T':os.environ['QS_NOANG']='1'
        from angular_clock import shapes
        shapes(chart)
        sys.exit()
    from fourth_rows import other_slope, nonzero_resonant_strain
    if chart=='P':other_slope()
    elif chart=='M':nonzero_resonant_strain()
    else:raise ValueError(chart)
