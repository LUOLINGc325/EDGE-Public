#!/usr/bin/env python3
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify_model import surface

ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'results/model_certificates.json').read_text())
out=ROOT/'figures'
out.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,
                     'axes.spines.right':False,'savefig.dpi':180})
r=data['examples'][1]
coefs=[(q['l'],q['m'],q['re']+1j*q['im']) for q in r['coefficients']]
lon=np.linspace(-np.pi,np.pi,241)
lat=np.linspace(-np.pi/2,np.pi/2,121)
ll,tt=np.meshgrid(lon,lat)
xyz=np.stack([np.cos(tt)*np.cos(ll),np.cos(tt)*np.sin(ll),np.sin(tt)],axis=-1)
intensity=1+r['epsilon']*surface(xyz,coefs)
fig=plt.figure(figsize=(6.5,6.5))
grid=fig.add_gridspec(2,2,height_ratios=[1.25,1])
ax=fig.add_subplot(grid[0,:],projection='mollweide')
im=ax.pcolormesh(ll,tt,intensity,shading='auto',cmap='viridis',rasterized=True)
ax.grid(alpha=.25)
ax.set_xticklabels([])
ax.set_yticklabels([])
ax.set_title('Constructed surface intensity',pad=12)
cb=fig.colorbar(im,ax=ax,orientation='horizontal',pad=.12,shrink=.88)
cb.set_label('Specific intensity relative to uniform baseline')
ax2=fig.add_subplot(grid[1,0])
rec=r['records']
pred=np.array([v['target'] for v in rec])/r['epsilon']
obs=np.array([v['centroid'] for v in rec])/r['epsilon']
ax2.plot(pred[:,0],pred[:,1],lw=2.2,color='#195f72',label='Prescribed trajectory')
ax2.scatter(obs[::3,0],obs[::3,1],s=18,facecolors='none',edgecolors='#c36232',label='Direct integration',zorder=5)
ax2.set_aspect('equal','box')
ax2.set_xlabel(r'$C_X/\epsilon$')
ax2.set_ylabel(r'$C_Y/\epsilon$')
ax2.set_title('Exact target; numerical check')
ax2.legend(loc='lower left',fontsize=7)
ax3=fig.add_subplot(grid[1,1])
ph=np.array([v['phase'] for v in rec])/(2*np.pi)
flux=np.array([v['flux'] for v in rec])/(np.pi*(1-.6/3))
ax3.plot(ph,(flux-1)*1e15,'o-',ms=3,lw=1,color='#195f72')
ax3.axhline(0,color='#87949c',ls='--',lw=1)
ax3.set_xlabel('Rotation phase / cycle')
ax3.set_ylabel(r'$(F/F_0-1)\,10^{15}$')
ax3.set_title('Floating-point flux residual')
ax3.set_ylim(-2,2)
fig.suptitle(r'One band, linear limb darkening $u=0.6$, $\cos i=3/5$',y=.99,fontsize=11)
fig.tight_layout(rect=(0,0,1,.95),w_pad=2,h_pad=2)
fig.savefig(out/'positive_surface_demo.pdf',bbox_inches='tight')
fig.savefig(out/'positive_surface_demo.png',bbox_inches='tight')
plt.close(fig)

fig,ax=plt.subplots(figsize=(6.3,3.6))
rows=[v for v in data['rank_grid'] if abs(v['c']-1/3)<1e-10]
L=np.array([v['L'] for v in rows])
R=np.array([v['real_rank'] for v in rows])
ax.plot(L,R,'o-',color='#195f72',label=r'Exact formula, $c=1/3$')
ll=np.arange(3,13)
ax.plot(ll,6*ll-3,'--',color='#8d949a',label=r'Published $6L-3$ expression')
ax.scatter([3,4],[12,18],marker='D',s=40,color='#c36232',label='Low-degree exceptional inclinations',zorder=6)
ax.set_xlabel('Maximum surface degree L')
ax.set_ylabel('Real rank of absolute (F, X, Y)')
ax.set_xticks(np.arange(0,13,2))
ax.grid(alpha=.15)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(out/'joint_rank.pdf',bbox_inches='tight')
fig.savefig(out/'joint_rank.png',bbox_inches='tight')
plt.close(fig)
print(json.dumps({'files':[p.name for p in out.iterdir()],
                  'sampled_surface_min':float(intensity.min()),
                  'sampled_surface_max':float(intensity.max()),
                  'mesh_is_not_positivity_certificate':True},indent=2))
