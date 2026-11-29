#!/usr/bin/env python3
"""Author diagnostic for heterogeneous path theorems; not an interval certificate."""
from __future__ import annotations
import json, random, math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 85
TOL = mp.mpf('1e-65')

def dec(x):
    return mp.mpf(str(x))

class Line:
    def __init__(self, strength, loss, baseline, slack):
        self.a, self.phi, self.delta, self.eta = map(dec, (strength, loss, baseline, slack))
        self.w0 = mp.sin(self.delta-self.phi)
        self.c0 = mp.cos(self.delta-self.phi)
        self.c2, self.s2 = mp.cos(2*self.phi), mp.sin(2*self.phi)
        self.lo = self.a*(mp.sin(self.delta-self.eta-self.phi)-self.w0)
        self.hi = self.a*(mp.sin(self.delta+self.eta-self.phi)-self.w0)
        self.glo, self.slo = self.inside(self.lo)
        self.ghi, self.shi = self.inside(self.hi)
        self.s0 = self.c2-self.s2*self.w0/self.c0

    def inside(self, z):
        w = self.w0 + z/self.a
        c = mp.sqrt(1-w*w)
        # Rationalization keeps g(0)=0 and avoids cancellation for tiny z.
        g = z*(self.c2-self.s2*(w+self.w0)/(c+self.c0))
        slope = self.c2-self.s2*w/c
        return g, slope

    def evaluate(self, z):
        if z < self.lo:
            return self.glo+self.slo*(z-self.lo), self.slo
        if z > self.hi:
            return self.ghi+self.shi*(z-self.hi), self.shi
        return self.inside(z)


def arm(lines, droops, initial, omega):
    z, P, B = initial, mp.mpf(1), mp.mpf(0)
    states, prefixes = [], []
    for line, droop in zip(lines, droops):
        states.append(z); prefixes.append((P, B))
        g, gp = line.evaluate(z)
        z = g-droop*omega
        P, B = gp*P, gp*B+droop
    return z, P, B, states, prefixes


def at_frequency(right, left, dr, dl, d0, u, omega):
    rp = arm(right, dr, u, omega)
    lp = arm(left, dl, -u-d0*omega, omega)
    H = rp[0]+lp[0]
    D = rp[2]+lp[2]+d0*lp[1]
    return H, D, rp, lp


def self_consistent(right, left, dr, dl, d0, u):
    H0, _, _, _ = at_frequency(right,left,dr,dl,d0,u,mp.mpf(0))
    if not H0:
        omega = mp.mpf(0)
    else:
        bound = abs(H0)/(dr[-1]+dl[-1])+TOL
        lo, hi, omega = -bound, bound, mp.mpf(0)
        for iteration in range(150):
            H, D, rp, lp = at_frequency(right,left,dr,dl,d0,u,omega)
            if abs(H) <= TOL:
                break
            if H > 0:
                lo = omega
            else:
                hi = omega
            candidate = omega + H/D
            omega = candidate if lo < candidate < hi else (lo+hi)/2
        else:
            raise RuntimeError('frequency root did not converge')
    H, D, rp, lp = at_frequency(right,left,dr,dl,d0,u,omega)
    omega_prime = (rp[1]-lp[1])/D
    left_initial_prime = -(rp[2]+lp[2]+d0*rp[1])/D
    rprime = [P-B*omega_prime for P,B in rp[4]]
    lprime = [P*left_initial_prime-B*omega_prime for P,B in lp[4]]
    eprime = -(rp[1]*lp[2]+rp[2]*lp[1]+d0*rp[1]*lp[1])/D
    assert all(x > 0 for x in rprime)
    assert all(x < 0 for x in lprime)
    assert eprime < 0
    return dict(omega=omega, epsilon=-rp[0], balance_residual=H,
                right=rp[3], left=lp[3], right_prime=rprime,
                left_prime=lprime, epsilon_prime=eprime)


def boundary(right, left, dr, dl, d0, sign):
    def evaluate(t):
        data = self_consistent(right,left,dr,dl,d0,sign*t)
        ratios = []
        for j, (line,z,zp) in enumerate(zip(right,data['right'],data['right_prime'])):
            bound = line.hi if sign > 0 else line.lo
            ratios.append((z/bound, sign*zp/bound, f'right:{j+1}'))
        for j, (line,z,zp) in enumerate(zip(left,data['left'],data['left_prime'])):
            bound = line.lo if sign > 0 else line.hi
            ratios.append((z/bound, sign*zp/bound, f'left:{j+1}'))
        value, deriv, binding = max(ratios, key=lambda x:x[0])
        return value-1, deriv, binding, data

    lo = mp.mpf(0)
    hi = right[0].hi if sign > 0 else -right[0].lo
    fhi, _, _, _ = evaluate(hi)
    assert fhi >= -TOL
    if abs(fhi) < TOL:
        t = hi
    else:
        t = (lo+hi)/2
        for iteration in range(150):
            value, derivative, binding, data = evaluate(t)
            if abs(value) < TOL:
                break
            if value < 0:
                lo = t
            else:
                hi = t
            candidate = t-value/derivative
            t = candidate if lo < candidate < hi else (lo+hi)/2
        else:
            raise RuntimeError('boundary root did not converge')
    value, derivative, binding, data = evaluate(t)
    assert abs(value) < mp.mpf('1e-60')
    for z, line in zip(data['right'],right):
        assert line.lo-mp.mpf('1e-60') <= z <= line.hi+mp.mpf('1e-60')
    for z, line in zip(data['left'],left):
        assert line.lo-mp.mpf('1e-60') <= z <= line.hi+mp.mpf('1e-60')
    data.update(u=sign*t, binding=binding, boundary_residual=value)
    return data


def string(x):
    return mp.nstr(x,45)


def examine(name, right, left, dr, dl, d0, mirrored=False):
    posu = boundary(right,left,dr,dl,d0,1)
    negu = boundary(right,left,dr,dl,d0,-1)
    assert posu['epsilon'] < 0 < negu['epsilon']
    R = min(-posu['epsilon'],negu['epsilon'])
    rho = max(-posu['epsilon'],negu['epsilon'])
    sp, sm = mp.fprod(l.s0 for l in right),mp.fprod(l.s0 for l in left)
    symmetry_error = abs(rho-R)/rho
    if mirrored:
        assert symmetry_error < mp.mpf('1e-50')
    # Both interior directions satisfy the strict coordinate signs.
    interior=[]
    for u in [posu['u']/3, 2*posu['u']/3, negu['u']/3, 2*negu['u']/3]:
        data=self_consistent(right,left,dr,dl,d0,u)
        interior.append(abs(data['balance_residual']))
    return dict(name=name,m=len(right),n=len(left),S_plus=string(sp),S_minus=string(sm),
                R=string(R),rho=string(rho),R_over_sum=string(R/(sp+sm)),
                rho_over_max=string(rho/max(sp,sm)),
                u_left=string(negu['u']),u_right=string(posu['u']),
                epsilon_left=string(posu['epsilon']),epsilon_right=string(negu['epsilon']),
                binding_positive_u=posu['binding'],binding_negative_u=negu['binding'],
                max_balance_residual=string(max([abs(posu['balance_residual']),
                    abs(negu['balance_residual'])]+interior)),
                relative_symmetry_disagreement=string(symmetry_error),
                derivative_sign_checks=4*(len(right)+len(left)+1))


def main():
    results=[]
    for N in [1,2,4,8,16,32,64]:
        lines=[Line(1,mp.pi/6,mp.pi/6,mp.pi/60) for _ in range(N)]
        results.append(examine(f'uniform_mirror_{N}',lines,lines,[mp.mpf(1)]*N,
                      [mp.mpf(1)]*N,mp.mpf(1),mirrored=True))
    short=[Line(1,mp.pi/6,mp.pi/6,mp.pi/60) for _ in range(2)]
    for N in [2,4,8,16,32,64]:
        lines=[Line(1,mp.pi/6,mp.pi/6,mp.pi/60) for _ in range(N)]
        results.append(examine(f'uniform_asymmetric_{N}_2',lines,short,
                      [mp.mpf(1)]*N,[mp.mpf(1)]*2,mp.mpf(1),mirrored=N==2))
    rng=random.Random(20261129)
    def sample(count):
        return [Line(rng.uniform(.8,1.2),rng.uniform(.28,.48),
                     rng.uniform(.38,.62),.03) for _ in range(count)]
    for k,(m,n) in enumerate([(3,7),(8,4),(12,17),(20,5),(6,19),(25,25),(30,2),(9,31)]):
        right,left=sample(m),sample(n)
        dr=[dec(rng.uniform(.5,2)) for _ in range(m)]
        dl=[dec(rng.uniform(.5,2)) for _ in range(n)]
        results.append(examine(f'heterogeneous_{k}',right,left,dr,dl,dec('1.1')))
    output=dict(nature='Author high-precision diagnostic; not certified interval computation or Lean',
                precision_decimal_digits=mp.mp.dps,mpmath_version=mp.__version__,
                networks=len(results),random_seed=20261129,
                assertions='Two monotone boundary roots, all physical edge boxes, every interior edge response sign, endpoint-balance residual, mirrored finite-N symmetry',
                results=results)
    dest=Path(__file__).resolve().parents[1] / 'results/heterogeneous_check_results.json'
    dest.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(networks=len(results),results_path=str(dest),
          max_balance_residual=max(float(mp.mpf(r['max_balance_residual'])) for r in results),
          derivative_sign_checks=sum(r['derivative_sign_checks'] for r in results),
          uniform_mirror_last=results[6],uniform_asymmetric_last=results[12]),indent=2))

if __name__=='__main__':
    main()
