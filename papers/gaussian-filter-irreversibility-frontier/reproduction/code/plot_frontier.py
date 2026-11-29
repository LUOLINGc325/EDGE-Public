"""Evaluate and plot the proven Theorem 17 frontier; not a numerical proof."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check_resource_frontier import constant_weight_param
ROOT=Path(__file__).resolve().parents[1]
rows=[constant_weight_param(float(l)) for l in np.geomspace(1,0.001,180)]
b0=1/np.sqrt(8);critical=np.pi/np.sqrt(12)
x=np.linspace(0,b0,100);y=.5-x/np.sqrt(2)
x=np.r_[x,[r['b'] for r in rows],critical,1.05]
y=np.r_[y,[r['V'] for r in rows],0,0]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(8.5,4.6),layout='constrained')
ax.plot(x,y,color='#164b75',lw=2.8);ax.fill_between(x,y,alpha=.1,color='#164b75')
ax.axvline(b0,color='#607888',ls='--',lw=1);ax.axvline(critical,color='#a54928',ls='--',lw=1.4)
ax.scatter([.25],[.5-.25/np.sqrt(2)],color='#a54928',zorder=4)
ax.annotate(r'$b=1/4$',(.25,.5-.25/np.sqrt(2)),xytext=(.34,.40),arrowprops={'arrowstyle':'-','color':'#a54928'})
ax.text(b0+.015,.46,r'$b_0=1/\sqrt{8}$',color='#506775');ax.text(critical-.02,.20,r'$b_*=\pi/\sqrt{12}$',ha='right',color='#a54928')
ax.set(xlim=(0,1.05),ylim=(-.01,.52),xlabel=r'Relative centered log-gain RMS budget $b$',ylabel=r'Normalized minimum compatible rate $v(b)$',title='Exact delay-family calibration frontier')
ax.grid(axis='y',alpha=.17)
fig.savefig(ROOT/'figures/calibration_frontier.png',dpi=210);fig.savefig(ROOT/'figures/calibration_frontier.pdf')
