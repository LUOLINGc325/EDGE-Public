#!/usr/bin/env python3
"""Produce the scientific figures and labelled floating-point diagnostics."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from verify_numeric import endpoint_margin,algebraic_robust

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/'figures'; FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'savefig.bbox':'tight'})


def top_boundary(p1,robust):
    low,high=0.,.7
    if not all(endpoint_margin((p1,0),g)>=-1e-12 for g in [4/21,.5]):return np.nan
    for _ in range(55):
        mid=(low+high)/2
        ok=algebraic_robust((p1,mid),tol=1e-13) if robust else all(endpoint_margin((p1,mid),g)>=-1e-13 for g in [4/21,.5])
        if ok:low=mid
        else:high=mid
    return (low+high)/2


def scalar_ray_threshold(delta,s,g):
    """All nonnegative ray solutions reduce to h in the interval from 0 to L."""
    t=2*delta*delta/(s+np.sqrt(s*s+4*(1+s)*delta*delta))
    A=t+g*(1+t);B=2*(1+g);k=1+2*g
    L=(s-g)*(1+t)*t/A
    if L==0:return 0.
    def scaled(q):
        h=L*q;D=A+B*h
        K=1+delta*delta*B/(A*D)+k*delta*delta/(D*D)
        return q-K*q*q
    fit=minimize_scalar(lambda q:-scaled(q),bounds=(0.,1.),method='bounded',options={'xatol':1e-13})
    return L*L*max(0.,scaled(fit.x))


def main():
    fig,axs=plt.subplots(1,2,figsize=(10.4,4.3),layout='constrained')
    for ax,xrange,title in [(axs[0],(0.,.34),'Entire nonnegative demand region'),
                            (axs[1],(.208,.224),'Zoom on the missed envelope')]:
        xs=np.linspace(*xrange,700)
        sampled=np.array([top_boundary(x,False) for x in xs])
        robust=np.array([top_boundary(x,True) for x in xs])
        ax.plot(xs,sampled,color='#d47719',lw=2,label='Two endpoint scenarios')
        ax.plot(xs,robust,color='#135e75',lw=1.8,label='Exact robust boundary')
        ax.fill_between(xs,robust,sampled,color='#e8b770',alpha=.6,label='False acceptance')
        ax.set(xlabel=r'$p_1$',ylabel=r'$p_2$',title=title,xlim=xrange)
        ax.grid(alpha=.2)
    q=np.array([55/256,143/256])+1/200000
    axs[1].scatter(*q,color='#a72635',zorder=5,s=28)
    axs[1].annotate('Exact rational witness',q,xytext=(.213,.5601),fontsize=8,
                    arrowprops={'arrowstyle':'->','color':'#a72635'})
    axs[1].set_ylim(.555,.561)
    axs[0].set_ylim(0,.62)
    axs[0].legend(fontsize=8,loc='lower left')
    fig.suptitle('An endpoint-feasible load can fail inside the conductance interval',fontsize=13)
    fig.savefig(FIG/'robust_region.png',dpi=190);fig.savefig(FIG/'robust_region.pdf');plt.close(fig)

    ms=[2,4,8,16,32]
    rates=[]
    for delta in [.25,.125]:
        for m in ms:
            samples=1+(np.arange(m)+.5)/m
            # Evaluate all cell boundaries and local maxima in each Voronoi cell.
            def accepted(s):return min(scalar_ray_threshold(delta,s,float(g)) for g in samples)
            best=0.;best_s=1.
            for j in range(m):
                lo=1+j/m;hi=1+(j+1)/m
                for s in [lo,hi]:
                    value=accepted(s)
                    if value>best:best,best_s=value,s
                opt=minimize_scalar(lambda s:-accepted(s),bounds=(lo,hi),method='bounded',options={'xatol':1e-10})
                if -opt.fun>best:best,best_s=-opt.fun,opt.x
            lower=delta**4/(2592*m*m);upper=delta**4/(4*m*m)
            assert lower*(1-1e-5)<=best<=upper*(1+1e-5)
            rates.append({'half_source_difference':delta,'m':m,'diagnostic_false_acceptance':best,
                          'witness_s':best_s,'rigorous_lower_bound':lower,'rigorous_upper_bound':upper})
    fig,ax=plt.subplots(figsize=(7.2,4.6),layout='constrained')
    mesh=np.geomspace(2,32,200)
    ax.fill_between(mesh,1/(2592*mesh**2),1/(4*mesh**2),color='#cbdde2',alpha=.7,label='Rigorous minimax bounds')
    for delta,color in [(.25,'#135e75'),(.125,'#b75b22')]:
        rows=[r for r in rates if r['half_source_difference']==delta]
        ax.loglog(ms,[r['diagnostic_false_acceptance']/delta**4 for r in rows],marker='o',color=color,
                  label=rf'Uniform midpoints, $\delta={delta}$ (numerical)')
    ax.set(xlabel='Number of fixed conductance scenarios, m',ylabel=r'False acceptance / $\delta^4$',
           title=r'Boundary-ray error: $\Theta(\delta^4/m^2)$, conductance $[1,2]$')
    ax.grid(which='both',alpha=.2);ax.legend(fontsize=8)
    fig.savefig(FIG/'sampling_scaling.png',dpi=190);fig.savefig(FIG/'sampling_scaling.pdf');plt.close(fig)
    (ROOT/'results'/'sampling_diagnostics.json').write_text(json.dumps({'status':'passed','rows':rates,
        'scope':'Finite floating-point optimization diagnostics. Rigorous universal bounds are proved separately in the manuscript; numerical maxima are not certified.'},indent=2)+'\n')
    print(json.dumps({'figures':4,'sampling_diagnostic_rows':len(rates),'status':'passed'}))


if __name__=='__main__':main()
