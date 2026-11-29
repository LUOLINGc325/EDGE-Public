#!/usr/bin/env python3
"""Static scientific figures from the exact formulas, not simulations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'pdf.fonttype':42,'savefig.bbox':'tight'})
C=np.linspace(0,6,1201); r=0.5; m=np.floor(C); t=C-m
A=2*r**m*(1-(1-r)*t)
fig,ax=plt.subplots(1,2,figsize=(9.2,3.3),gridspec_kw={'width_ratios':[1.65,1]})
ax[0].plot(C,A,color='#1f5a80',lw=2.4,label='Exact lattice frontier, positive budgets')
ax[0].plot(C,2*r**C,color='#b15d31',lw=1.5,ls='--',label='Exponential lower envelope')
ax[0].plot([0],[2],marker='o',mfc='white',mec='#1f5a80',ms=6)
ax[0].set(xlabel='Baseline regret budget C',ylabel='Adaptation coefficient / variance',title='Exact frontier beyond the exponential rate')
ax[0].legend(frameon=False,fontsize=8)
ax[0].text(.04,.08,'At C = 0, no eligible bandit policy exists.',transform=ax[0].transAxes,fontsize=8)
ax[1].bar([0,1],[1,25/24],color=['#1f5a80','#a7b9c5'],width=.58)
ax[1].set_xticks([0,1],['Adaptive\ndiagnostic choice','One mode chosen\nat the start'])
ax[1].set_ylim(0,1.2); ax[1].set_title('Exact comparison at C = 23/16',fontsize=10)
for x,y,txt in [(0,1,'1'),(1,25/24,'25/24')]:ax[1].text(x,y+.025,txt,ha='center',fontsize=10)
ax[1].set_ylabel('Optimal coefficient / variance')
fig.tight_layout(w_pad=3)
fig.savefig(OUT/'exact_frontiers.pdf'); fig.savefig(OUT/'exact_frontiers.png',dpi=190)
plt.close(fig)
print(str(OUT/'exact_frontiers.pdf'))
