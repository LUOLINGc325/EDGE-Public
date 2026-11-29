"""Exact geometry and analytic fractions; no fitted or simulated data."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT=Path(__file__).resolve().parents[1]/'results'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':12,'axes.labelsize':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})
fig,ax=plt.subplots(1,2,figsize=(11.2,4.25),gridspec_kw={'width_ratios':[1.05,1]})
P=np.array([[0,0],[0,1],[2,0],[2,-1]])
V=np.array([[1/8,1/16],[1/8,13/16],[15/8,-1/16],[15/8,-13/16]])
ax[0].add_patch(Polygon(P,facecolor='#EDF1F5',edgecolor='#99A6B5',lw=1.3,label=r'Unrestricted scalar envelope $P_0$'))
ax[0].add_patch(Polygon([[0,0],[0,1],[1,0]],facecolor='#3165A0',alpha=.8,edgecolor='none',label=r'Attainable open triangles $R_0$'))
ax[0].add_patch(Polygon([[1,0],[2,0],[2,-1]],facecolor='#3165A0',alpha=.8,edgecolor='none'))
ax[0].add_patch(Polygon(V,fill=False,edgecolor='#06725D',lw=2,linestyle='--',label=r'$Q$: vertices attainable inside rate box'))
ax[0].scatter(V[:,0],V[:,1],s=22,color='#06725D',zorder=5)
ax[0].scatter([1],[0],s=26,color='#A53D32',zorder=7,label='Attainable joining point')
ax[0].set(xlim=(-.09,2.12),ylim=(-1.1,1.1),xlabel=r'$u=\log x$',ylabel=r'$v=\log y$',title='One-module geometry')
ax[0].set_aspect('equal',adjustable='box')
ax[0].legend(loc='upper center',bbox_to_anchor=(.48,-.18),frameon=False,fontsize=8.5,ncol=2)
ax[0].text(.03,.03,r'$|R_0|=1,\quad |Q|=21/16,\quad |P_0|=2$',transform=ax[0].transAxes,fontsize=9,bbox={'facecolor':'white','edgecolor':'none','alpha':.9})
N=np.arange(1,31)
ax[1].semilogy(N,(16/21)**N,color='#06725D',lw=2.3,label=r'Finite box: upper bound $(16/21)^N$')
ax[1].semilogy(N,2.0**(-N),color='#3165A0',lw=1.8,linestyle='--',label=r'Unrestricted: exact fraction $2^{-N}$')
ax[1].set(xlim=(1,30),ylim=(5e-10,1.2),xlabel=r'Module count $N$  (species count $2N$)',ylabel='Attainable / scalar-envelope log-volume',title='Certified fractions as dimension grows')
ax[1].grid(which='major',color='#DCE3EA',lw=.7)
ax[1].legend(loc='upper center',bbox_to_anchor=(.5,-.18),frameon=False,fontsize=8.5)
fig.subplots_adjust(bottom=.27,wspace=.35,top=.88)
fig.savefig(OUT/'connected_gap.png',dpi=220,bbox_inches='tight')
fig.savefig(OUT/'connected_gap.pdf',bbox_inches='tight')
plt.close(fig)
(OUT/'volume_fraction_table.json').write_text(json.dumps({'meaning':'Analytic bounds, not empirical target probabilities','finite_box':'all local and exchange prefactors in [1/32,256]','rows':[{'modules':int(n),'species':int(2*n),'finite_box_attainable_fraction_upper':float((16/21)**n),'finite_box_false_admission_fraction_lower':float(1-(16/21)**n),'unrestricted_attainable_fraction_exact':float(2.0**(-n))} for n in [1,2,5,10,20,30,50]]},indent=2)+'\n')
print('Saved connected_gap.png, connected_gap.pdf, and analytic fraction table.')
