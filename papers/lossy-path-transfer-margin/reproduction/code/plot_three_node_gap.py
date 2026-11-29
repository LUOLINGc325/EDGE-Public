"""Illustrate the exact three-node example; plotting is not an interval certificate."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figures';OUT.mkdir(exist_ok=True)
data=json.loads((ROOT/'results/independent_three_node_exact_check.json').read_text())
endpoints=[v['approximate_midpoint'] for v in data['transfer_interval_endpoints']]
bad=data['bad_transfer']['approximate_midpoint']
good=data['good_nonzero_transfer']['approximate_midpoint']
r=np.arcsin(.01);gamma=np.pi/12;delta=np.pi/6
def W(y):return 1.5*np.sqrt(3)*np.sin(y)+.5*(np.cos(y)-1)
x=np.linspace(-np.pi/5,np.pi/5,701)
y=np.array([brentq(lambda yy:W(yy)-(np.cos(xx)-np.sqrt(3)/2),-gamma,gamma) for xx in x])

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.labelcolor':'#223444','text.color':'#223444','axes.titleweight':'bold'})
fig=plt.figure(figsize=(11.2,6.0),layout='constrained')
gs=fig.add_gridspec(2,2,width_ratios=[.9,1.8],height_ratios=[1.4,.8])
ax=fig.add_subplot(gs[0,0]);ax.set_aspect('equal');ax.axis('off')
nodes={0:(0,0),1:(-1.05,0),2:(0,1.0)}
for a,b in [(0,1),(0,2)]:
 pa,pb=nodes[a],nodes[b];ax.plot([pa[0],pb[0]],[pa[1],pb[1]],color='#506673',lw=3,zorder=1)
for v,(xx,yy) in nodes.items():
 ax.scatter(xx,yy,s=650,color='#126b7a' if v in [0,1] else '#c4d6dc',edgecolor='white',lw=2,zorder=2)
 ax.text(xx,yy,str(v),ha='center',va='center',color='white' if v!=2 else '#223444',weight='bold',zorder=3)
ax.text(-1.05,-.28,r'$+\varepsilon$',ha='center');ax.text(.05,-.28,r'$-\varepsilon$',ha='center')
ax.text(.25,1,'passive',va='center');ax.text(-.52,.13,r'$x$',ha='center');ax.text(.13,.5,r'$y$',va='center')
ax.set_xlim(-1.5,.95);ax.set_ylim(-.5,1.4);ax.set_title('A. Marked terminals are adjacent',loc='left',fontsize=11)
ax=fig.add_subplot(gs[0,1]);ax.plot(x,y,color='#255575',lw=2.3)
ax.axhspan(-r,r,color='#5fb9a9',alpha=.22,label='safe branch-angle interval')
ax.axhline(r,color='#217f72',ls='--',lw=1);ax.axhline(-r,color='#217f72',ls='--',lw=1)
ax.scatter([delta,-delta],[0,0],color='#126b7a',s=42,zorder=5)
ax.set_xlabel(r'terminal-edge angle $x$ (radians)');ax.set_ylabel(r'passive-edge angle $y(x)$')
ax.set_title('B. The unique state curve leaves the safety box',loc='left',fontsize=11)
ax.legend(frameon=False,loc='upper right',fontsize=8.5);ax.grid(alpha=.13)
ax=fig.add_subplot(gs[1,:]);ax.axhline(0,color='#d4dde2',lw=13,zorder=1)
for a,b in zip(endpoints[::2],endpoints[1::2]):ax.plot([a,b],[0,0],color='#126b7a',lw=13,solid_capstyle='butt',zorder=2)
ax.scatter([0,good],[0,0],s=56,c='#126b7a',edgecolor='white',zorder=3)
ax.scatter([bad],[0],marker='x',s=95,lw=2,c='#b94a48',zorder=3)
for v,label in [(0,'safe: 0'),(bad,'infeasible: 0.428670'),(good,'safe: 0.866025')]:
 ax.annotate(label,(v,0),xytext=(0,23),textcoords='offset points',ha='center',fontsize=10)
ax.set_xlim(-.08,.96);ax.set_ylim(-.18,.3);ax.set_yticks([]);ax.spines['left'].set_visible(False)
ax.set_xlabel(r'balanced terminal transfer $\varepsilon$')
ax.set_title('C. Complete safe transfer set: two disjoint closed intervals',loc='left',fontsize=11)
fig.savefig(OUT/'three_node_gap.png',dpi=180,facecolor='white')
fig.savefig(OUT/'three_node_gap.pdf',facecolor='white')
plt.close(fig)
print('Rendered figures/three_node_gap.png and .pdf from the exact-example formulas.')
