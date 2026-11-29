"""High-precision author diagnostics for heterogeneous weak-chord theorems.

Not an interval certificate, exhaustive optimization, or a Lean proof.
The sampled curve fixes one first-edge flux at its upper safe boundary.
"""
from pathlib import Path
import json
import mpmath as mp

mp.mp.dps = 180
BASE = Path(__file__).resolve().parents[1] / 'results'


def parameters(j, heterogeneous):
    if not heterogeneous:
        return mp.mpf(1), mp.pi/6, mp.mpf(1)
    count = j.bit_count()
    a = 1 + mp.mpf(count % 7)/10
    phi = mp.pi/8 + mp.pi/24 * mp.mpf((j*j+3*j+1) % 7)/6
    d = mp.mpf(3)/4 + mp.mpf(count % 4)/6
    return a, phi, d


def edge(z, a, phi):
    t = z/a
    root = mp.sqrt(1-t*t)
    # sqrt(1-t*t)-1 evaluated without cancellation.
    g = mp.cos(2*phi)*z - a*mp.sin(2*phi)*t*t/(1+root)
    gp = mp.cos(2*phi)-mp.sin(2*phi)*t/root
    f = mp.asin(t)
    fp = 1/(a*root)
    return g, gp, f, fp


def evaluate(n, omega, b, kappa, psi, heterogeneous):
    # Boundary: minus first-edge flux is exactly b; center balance is exact.
    u, v = -b-omega, b
    zp, zm, pp, pm = u, v, mp.mpf(-1), mp.mpf(0)
    diff, diffp = mp.mpf(0), mp.mpf(0)
    plus, minus, angles_plus, angles_minus = [], [], [], []
    product = mp.mpf(1)
    for j in range(1, n+1):
        a, phi, d = parameters(j, heterogeneous)
        gp, gpp, fp, fpp = edge(zp, a, phi)
        gm, gpm, fm, fpm = edge(zm, a, phi)
        plus.append(zp); minus.append(zm)
        angles_plus.append(phi+fp); angles_minus.append(phi+fm)
        diff += fm-fp
        diffp += fpm*pm-fpp*pp
        product *= mp.cos(2*phi)
        if j < n:
            zp, zm = gp-d*omega, gm-d*omega
            pp, pm = gpp*pp-d, gpm*pm-d
        else:
            ep, em = -gp+d*omega, -gm+d*omega
            epp, emp = -gpp*pp+d, -gpm*pm+d
    loss = 2*mp.sin(psi)*(1-mp.cos(diff))
    q = ep+em+kappa*loss
    qp = epp+emp+kappa*2*mp.sin(psi)*mp.sin(diff)*diffp
    epsilon = (ep-em)/2+kappa*mp.cos(psi)*mp.sin(diff)
    return dict(q=q, qp=qp, epsilon=epsilon, omega=omega, D=diff,
                S=product, plus=plus, minus=minus,
                angles_plus=angles_plus, angles_minus=angles_minus,
                ep=ep, em=em, u=u, v=v)


def solve(n, b, kappa, psi, heterogeneous):
    om = mp.mpf(0)
    for iteration in range(40):
        r = evaluate(n, om, b, kappa, psi, heterogeneous)
        scale = max(r['S'], kappa, mp.mpf('1e-140'))
        if abs(r['q']) < scale*mp.mpf('1e-100'):
            r['iterations'] = iteration
            return r
        step = r['q']/r['qp']
        om -= step
    raise RuntimeError('Newton iteration did not converge')


def physical_residuals(r, n, kappa, psi, heterogeneous):
    def h(x, a, phi):
        return a*(mp.sin(x-phi)+mp.sin(phi))
    residuals = [r['u']+r['v']+r['omega']]
    for sign, xs in [(1,r['angles_plus']),(-1,r['angles_minus'])]:
        for j in range(1,n):
            a,phi,d = parameters(j,heterogeneous)
            an,phin,dn = parameters(j+1,heterogeneous)
            residuals.append(h(-xs[j-1],a,phi)+h(xs[j],an,phin)
                             -h(-phi,a,phi)-h(phin,an,phin)+d*r['omega'])
        a,phi,d = parameters(n,heterogeneous)
        residuals.append(h(-xs[-1],a,phi)-h(-phi,a,phi)+d*r['omega']
                         +kappa*h(sign*r['D'],1,psi)-sign*r['epsilon'])
    return max(abs(x) for x in residuals)


def constants(b, heterogeneous, depth=320):
    zp,zm = -b,b
    S,D = mp.mpf(1),mp.mpf(0)
    for j in range(1,depth+1):
        a,phi,d = parameters(j,heterogeneous)
        gp,_,fp,_ = edge(zp,a,phi)
        gm,_,fm,_ = edge(zm,a,phi)
        D += fm-fp
        S *= mp.cos(2*phi)
        zp,zm = gp,gm
    return (zm-zp)/(2*S),D


def scalar(x):
    return mp.nstr(x,45)


def main():
    rows=[]
    max_residual=mp.mpf(0)
    max_lossless_disagreement=mp.mpf(0)
    consts=[]
    for het in [False,True]:
        b=mp.mpf('.02')
        C,Dinf=constants(b,het)
        consts.append({'heterogeneous':het,'b':scalar(b),'C':scalar(C),'D':scalar(Dinf)})
        for n in [4,8,16,32,64,128]:
            zero=solve(n,b,mp.mpf(0),mp.mpf(0),het)
            S=zero['S']
            for psi in [mp.mpf(0),mp.pi/10]:
                for label,kappa in [('zero',mp.mpf(0)),('critical',S),
                                    ('above',mp.sqrt(S)),('slow',mp.mpf('.001')/mp.log(n+2))]:
                    # The first short lengths are outside the small-chord safe branch.
                    if kappa>mp.mpf('.006'):
                        continue
                    r=solve(n,b,kappa,psi,het)
                    safe=max(abs(z) for z in r['plus']+r['minus'])<=b+mp.mpf('1e-90')
                    residual=physical_residuals(r,n,kappa,psi,het)
                    max_residual=max(max_residual,residual)
                    H=mp.cos(psi)*mp.sin(Dinf)
                    predicted=C*S+H*kappa
                    if psi==0:
                        exact=zero['epsilon']+kappa*mp.sin(zero['D'])
                        err=abs(r['epsilon']-exact)
                        max_lossless_disagreement=max(max_lossless_disagreement,err)
                        assert err<mp.mpf('1e-95')
                    assert safe and residual<mp.mpf('1e-90')
                    rows.append({'heterogeneous':het,'N':n,'psi':scalar(psi),
                                 'regime':label,'kappa':scalar(kappa),'S':scalar(S),
                                 'epsilon_feasible_boundary':scalar(r['epsilon']),
                                 'leading_prediction':scalar(predicted),
                                 'ratio_to_prediction':scalar(r['epsilon']/predicted),
                                 'omega':scalar(r['omega']),'chord_angle':scalar(r['D']),
                                 'safe':bool(safe),'physical_residual_max':scalar(residual),
                                 'newton_iterations':r['iterations']})
    output={'description':'High-precision author diagnostics; no interval certification or exhaustive optimization',
            'decimal_precision':mp.mp.dps,'cases':len(rows),'constants':consts,
            'max_physical_equation_residual':scalar(max_residual),
            'max_lossless_exact_law_disagreement':scalar(max_lossless_disagreement),
            'rows':rows}
    (BASE/'chord_check_results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'},indent=2))


if __name__=='__main__':
    main()
