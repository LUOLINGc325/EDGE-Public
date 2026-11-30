"""Plot the proved asymptotic functions; this is not a diffusion simulation."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.25), constrained_layout=True)
lam = np.linspace(-.6, 1.6, 700)
rate = np.maximum(1-np.maximum(lam, 0), 0)
ax = axes[0]
ax.plot(lam, rate, color='#185f8c', lw=2.7)
ax.axvline(0, color='#a1acb6', lw=.8, ls=':')
ax.axvline(1, color='#a1acb6', lw=.8, ls=':')
ax.axvspan(1, 1.6, color='#cbdde6', alpha=.5)
ax.set(xlim=(-.6,1.6), ylim=(-.08,1.15), xlabel=r'Normalized radius shift $\lambda$',
       ylabel=r'Limit of $-\log \mathcal{D}_\Psi/W_t$', title='A. Geometric initialization')
ax.text(1.30,.51,'Worst TV\ntends to 1',ha='center',va='center',color='#154865')
ax.annotate('At 1: logarithmic\nrate only',xy=(1,0),xytext=(.38,.37),arrowprops={'arrowstyle':'->','color':'#52616b'},fontsize=9)
ax.grid(axis='y',color='#e4e8eb',lw=.6)

theta = np.linspace(0, 8, 700)
profile = np.ones_like(theta)
profile[1:] = theta[1:]/np.expm1(theta[1:])
ax = axes[1]
ax.plot(theta, profile, color='#bf663a', lw=2.7)
ax.scatter([0],[1],color='#bf663a',s=23,zorder=3)
ax.set(xlim=(0,8), ylim=(-.04,1.15), xlabel=r'Joint scale $\vartheta=\lim \delta_t A_\Psi(t)$',
       ylabel=r'Limit of $A_\Psi(t)\mathcal{L}_{1+\delta_t,H}/H$', title='B. The Rényi-to-KL window')
ax.text(3.5,.63,r'$\vartheta/(e^\vartheta-1)$',color='#9e4b27',fontsize=14)
ax.annotate('KL endpoint',xy=(0,1),xytext=(1.5,1.03),arrowprops={'arrowstyle':'->','color':'#52616b'},fontsize=9)
ax.grid(axis='y',color='#e4e8eb',lw=.6)
fig.suptitle('Exact asymptotic initialization profiles',fontsize=14,fontweight='semibold')
for suffix in ('png','pdf','svg'):
    fig.savefig(OUT/f'initialization_frontiers.{suffix}',dpi=170,metadata={'Creator':'Matplotlib'})
plt.close(fig)
print(str(OUT/'initialization_frontiers.png'))
