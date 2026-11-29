"""Illustrations of the proved scalar formulas; not optimality certificates.
Run from the case directory: python code/numerics_and_figures.py
"""
from pathlib import Path
import csv
import json
import numpy as np
import scipy
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[1]/'results'
OUT.mkdir(exist_ok=True)

def polynomial(x):
    return 2*x**4-10*x**3+9*x*x-3

def costs(L):
    x=brentq(lambda x:polynomial(x)-5*(x*x-1)/L,3.,5.,xtol=5e-15)
    D=2*x*x-5*x+2
    q=D/(2*(x*x+1))
    rw=2*(x*x+1)*(L*(x-1)+1)/D-1
    # Scale the derivative by L^2 to avoid cancellation at large L.
    t=brentq(lambda t:-(1-4/L**2)/t**2+1/(1-t)**2-5/(L**2*(L+t)**2),
             .01,.5,xtol=5e-15)
    rs=(L*L-4)/t+L*L/(1-t)+5/(L+t)
    return {'L':float(L),'R_all':rw,'R_stat':rs,'ratio':rs/rw,
            'R_all_over_L':rw/L,'R_stat_over_L2':rs/L**2,
            'q_wave':q,'t_stationary':t,'x_wave':x}

def alpha_family(L,R,q,high_species):
    J=np.array([[1,-L,5*L],[L,1,0],[-1,0,-L]],dtype=float)
    d=np.ones(3);d[high_species]=R
    return float(np.linalg.eigvals(J-q*np.diag(d)).real.max())

if __name__=='__main__':
    sample=[costs(L) for L in (3,5,10,20,50,100,300,1000)]
    with (OUT/'thresholds.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(sample[0]));w.writeheader();w.writerows(sample)
    xstar=brentq(polynomial,3.,5.,xtol=5e-15)
    cstar=2*(xstar*xstar+1)*(xstar-1)/(2*xstar*xstar-5*xstar+2)
    c0=5*xstar/(2*xstar*xstar-5*xstar+2)
    (OUT/'numerical_summary.json').write_text(json.dumps({
      'kind':'floating_point_illustration_of_exact_formulas',
      'x_star':xstar,'c_star':cstar,'c_0':c0,'ratio_slope':4/cstar,
      'versions':{'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},
      'sample':sample},indent=2)+'\n')
    grid=np.geomspace(3,1000,220)
    records=[costs(L) for L in grid]
    rw=np.array([r['R_all'] for r in records]);rs=np.array([r['R_stat'] for r in records])
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
      'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,
      'grid.alpha':.20,'savefig.facecolor':'white'})
    fig,axs=plt.subplots(1,2,figsize=(10.6,4.0),layout='constrained')
    axs[0].loglog(grid,rs,color='#a64726',lw=2.4,label='Stationary optimum')
    axs[0].loglog(grid,rw,color='#176782',lw=2.4,label='First-instability optimum')
    axs[0].loglog(grid,4*grid**2,'--',color='#a64726',alpha=.45,lw=1)
    axs[0].loglog(grid,cstar*grid,'--',color='#176782',alpha=.45,lw=1)
    axs[0].set(xlabel='Kinetic parameter L',ylabel='Minimum diffusivity contrast',
               title='Same kinetics, different optimized barriers')
    axs[0].legend(frameon=False,loc='upper left',fontsize=9)
    axs[1].semilogx(grid,rs/(rw*grid),color='#3d526d',lw=2.4,label='Exact scalar minima: ratio / L')
    axs[1].axhline(4/cstar,color='#a64726',ls='--',label=f'Limit 4/c* = {4/cstar:.6f}')
    axs[1].set(xlabel='Kinetic parameter L',ylabel='R_stat / (L R_all)',
               title='A linearly diverging multiplicative gap',ylim=(.39,.57))
    axs[1].legend(frameon=False,loc='lower right',fontsize=9)
    for ext in ('png','pdf'):
        fig.savefig(OUT/('threshold_gap.'+ext),dpi=200)
    plt.close(fig)
    L=10.;r=costs(L);qgrid=np.linspace(0,1,500)
    fig,ax=plt.subplots(figsize=(7.1,4.2),layout='constrained')
    for R,idx,color,style,label in [
       (r['R_all'],2,'#176782','-',f"Wave-optimal design, R={r['R_all']:.3f}"),
       (r['R_all']*1.03,2,'#3895ad','--','Same direction, 3% above wave threshold'),
       (r['R_stat'],0,'#a64726','-',f"Stationary-optimal design, R={r['R_stat']:.3f}")]:
        values=[alpha_family(L,R,q,idx) for q in qgrid]
        ax.plot(qgrid,values,color=color,ls=style,lw=2,label=label)
    ax.axhline(0,color='#444444',lw=.8)
    ax.set(xlabel='Squared wave number q (min diffusion = 1)',ylabel='Spectral abscissa',
           title='Neutral onsets and strictly growing modes, L = 10',ylim=(-.6,.10))
    ax.legend(frameon=False,loc='lower right',fontsize=8.5)
    for ext in ('png','pdf'):
        fig.savefig(OUT/('dispersion_example.'+ext),dpi=200)
    plt.close(fig)
    print(json.dumps({'outputs':['thresholds.csv','numerical_summary.json',
        'threshold_gap.png','threshold_gap.pdf','dispersion_example.png','dispersion_example.pdf'],
        'sample_rows':len(sample),'c_star':cstar}))
