"""Check the new one-variable frontier and draw a reproducible example.

Finite calculations diagnose formula and normalization errors. They do not
establish the universal results, whose proofs are in the manuscript.
"""
from pathlib import Path
import json
import numpy as np
import sympy as sp
from scipy.linalg import solve_continuous_lyapunov
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify_compound_identity import exterior_compound, critical_gain

ROOT=Path(__file__).resolve().parents[1]

def frontier(U,V,c):
    if c<min(U,V):
        return (U+V-2*c)/(U*V-c*c),c*(U-c)/(V-c)
    return max(1/U,1/V),None

def main():
    # Independent symbolic identities for the derivative and the interior value.
    U,V,c,w=sp.symbols('U V c w', positive=True)
    f=1/(U+w)+w/(c*c+V*w)
    derivative_numerator=(c*(U-c)+(c-V)*w)*(c*(U+w)+c*c+V*w)
    assert sp.factor(sp.diff(f,w)-derivative_numerator/((U+w)**2*(c*c+V*w)**2))==0
    wstar=c*(U-c)/(V-c)
    assert sp.factor(f.subs(w,wstar)-(U+V-2*c)/(U*V-c*c))==0
    cases=[]
    for uu,vv,cc in [(3,4,1),(2,2,1),(1,1,2),(1,3,2),(3,1,2),
                     (1,2,1),(2,1,1),(1,1,1),(1,2,2),(2,1,2)]:
        sup,opt=frontier(uu,vv,cc)
        grid=np.geomspace(1e-10,1e10,3001)
        vals=1/(uu+grid)+grid/(cc*cc+vv*grid)
        assert vals.max()<=sup+1e-12
        if opt is not None:
            assert abs((1/(uu+opt)+opt/(cc*cc+vv*opt))-sup)<1e-12
        cases.append(dict(U=uu,V=vv,c=cc,supremum=sup,interior_w=opt,max_grid=float(vals.max())))

    rates=np.array([1.,2.,3.,4.]);K=6.;i,j=0,2
    A=-np.diag(rates)
    for k in range(3):A[k+1,k]=1
    A[0,-1]=-K
    Q=np.zeros((4,4));Q[i,i]=2
    Gi=solve_continuous_lyapunov(A,-Q)
    Q=np.zeros((4,4));Q[j,j]=2
    Gj=solve_continuous_lyapunov(A,-Q)
    uu,vv,xx,yy=Gi[i,i],Gj[j,j],Gj[i,i],Gi[j,j]
    cc=float(np.sqrt(xx*yy));bound,opt=frontier(uu,vv,cc)
    z=np.geomspace(1e-5,1e5,601)
    scores=1/(uu+xx*z)+1/(vv+yy/z)
    # Canonical auxiliary ordering is (selected i, selected j, remaining nodes).
    canonical_rates=rates[[i,j,1,3]]
    B=-np.diag(canonical_rates)
    for k in range(3):B[k+1,k]=1
    B[0,-1]=-K
    M,where=exterior_compound(B)
    u=K*np.linalg.inv(-M)[where[(1,3)],where[(0,1)]]
    a,b=canonical_rates[:2]
    alpha=sum(1/(np.prod(a+canonical_rates[1:r+1])*np.prod(b+canonical_rates[r:])) for r in range(2,4))
    S=a+b
    assert scores.max()<=bound+1e-12 and bound<=S/(1+u)+1e-12
    assert abs(u-.03)<1e-13 and abs(alpha-1/210)<1e-13

    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                         'axes.spines.right':False,'figure.dpi':150,'savefig.dpi':220})
    fig,axs=plt.subplots(1,2,figsize=(11.5,4.6),layout='constrained')
    axs[0].semilogx(z,scores/S,color='#146c94',lw=2.5,label='Two-source pair score')
    axs[0].axhline(1,color='#777777',ls=':',label='Original pair bound')
    axs[0].axhline(1/(1+u),color='#ba4a36',ls='--',label='Compound certificate')
    axs[0].axhline(bound/S,color='#40845a',ls='-.',label='Exact fixed-A supremum')
    axs[0].set(xlabel=r'Noise ratio $d_3/d_1$',ylabel=r'Pair score divided by $a_1+a_3$',
               title='A. Fixed heterogeneous four-node ring',ylim=(0,1.06))
    axs[0].legend(fontsize=8,loc='lower right');axs[0].grid(alpha=.16)
    critical=critical_gain(rates)
    gains=np.geomspace(.01,critical*.85,90)
    uv=[]
    for gain in gains:
        B[0,-1]=-gain;cm,wh=exterior_compound(B)
        uv.append(gain*np.linalg.inv(-cm)[wh[(1,3)],wh[(0,1)]])
    lam=max(rates[p]+rates[q] for p in range(4) for q in range(p+1,4))
    axs[1].loglog(gains,uv,lw=2.5,color='#146c94',label=r'Exact $u$')
    axs[1].loglog(gains,gains*alpha,lw=1.8,ls='--',color='#ba4a36',label=r'Path lower bound $K\alpha$')
    axs[1].loglog(gains,2*gains/lam**4,lw=1.8,ls=':',color='#6e58a3',label=r'Uniform lower bound $2K/\Lambda^4$')
    axs[1].set(xlabel=r'Negative loop gain $K$',ylabel='Positive coefficient',title='B. Certificates throughout a stable range')
    axs[1].legend(fontsize=8);axs[1].grid(alpha=.16,which='both')
    fig.suptitle('Pairwise noise limits: exact frontier and explicit positive certificates',fontsize=13)
    (ROOT/'figures').mkdir(exist_ok=True)
    for ext in ['png','pdf']:fig.savefig(ROOT/'figures'/f'pairwise_certificates.{ext}',bbox_inches='tight')
    plt.close(fig)
    result=dict(status='pass',purpose='finite symbolic and numerical diagnostics',
                symbolic_derivative_identity=True,symbolic_interior_value_identity=True,
                boundary_cases=cases,example=dict(rates=rates.tolist(),K=K,pair_one_based=[1,3],
                    U=float(uu),V=float(vv),X=float(xx),Y=float(yy),u=float(u),alpha=float(alpha),
                    exact_frontier=float(bound),optimal_noise_ratio=None if opt is None else float(opt/xx),
                    strengthened_bound=float(S/(1+u)),plotted_stable_gain_upper=float(gains[-1])))
    (ROOT/'results/frontier_diagnostics.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'pass','boundary_cases':len(cases),'example':result['example']},indent=2))

if __name__=='__main__':main()
