"""Numerical companion to Theorem I, using only NumPy. See --help.
Runs on symmetric positive half-coordinates by damped Newton.
No floating-point output certifies the continuous saddle inequalities.
"""
import argparse
import numpy as np

pi = np.pi

def h(t, c=1.0):
    return np.arctan2(np.sinh(t), c) / pi

def dh(t, c=1.0):
    return c * np.cosh(t) / (pi * (c*c + np.sinh(t)**2))

def reflect(p, size):
    return np.r_[-p[::-1], np.zeros(size % 2), p]

def pos_order(size):
    return np.arange((size+1)//2, size, dtype=float) - (size-1)/2

def init(size):
    return (np.sqrt(size)-np.sqrt(size-2*pos_order(size))) * pi / np.sqrt(2)

def rows(p, k, q_full, w, anchor, c):
    t = p[:, None] - q_full[None, :]
    r = h(t) @ w - pos_order(k)
    G = dh(t) * w[None, :]
    D = G.sum(axis=1)
    if anchor:
        r += h(p, c)
        D += dh(p, c)
    d = q_full.size // 2
    off = G[:, :d][:, ::-1] - G[:, q_full.size-d:]
    return r, np.diag(D), off

def calc(z, n, m, c):
    x, y = z[:m//2], z[m//2:]
    X, Y = reflect(x, m), reflect(y, n)
    e = np.ones(m)
    e[[0,-1]] = 0.5
    f, A, B = rows(x, m, Y, np.ones(n), m>n, c)
    g, D, C = rows(y, n, X, e, m==n, c)
    return np.r_[f,g], np.block([[A,B],[C,D]])

def solve(n, m, c):
    if n < 1 or m not in (n, n+1) or m < 2 or not (0 < c <= 1):
        raise ValueError("require n>=1, m>=2, m-n=0 or 1 and 0<c<=1")
    z = np.r_[init(m), init(n)]
    for step in range(100):
        r, J = calc(z, n, m, c)
        if np.max(np.abs(r)) < 5e-14*max(1,m/10):
            break
        p = np.linalg.solve(J,r)
        for k in range(40):
            znext = z - p * 2.0**(-k)
            if np.min(znext) <= 0 or np.max(znext)>300:
                continue
            nr, _ = calc(znext, n, m, c)
            if np.linalg.norm(nr) < np.linalg.norm(r):
                z = znext
                break
        else:
            raise ArithmeticError("step rejected, use higher precision")
    else:
        raise ArithmeticError("Newton iteration did not converge")
    X, Y = reflect(z[:m//2], m), reflect(z[m//2:], n)
    e = np.ones(m)
    e[[0,-1]] = 0.5
    d = dh(X[:,None] - Y[None,:])
    Dx = d.sum(axis=1) + (m>n)*dh(X,c)
    Dy = d.T @ e + (m==n)*dh(Y,c)
    a, b = 1/Dx, 1/Dy
    qp, wp = a/a.sum(), b/b.sum()
    v = pi/(2*b.sum())
    return X, Y, qp, wp, v, np.abs(r).max(), abs(a.sum()-b.sum())

def potential(grid, t, w):
    return (0.5/np.cosh(grid[:,None] - t[None,:])) @ w

def demo(n,m,c,show_nodes=False):
    x, y, q, w, v, residual, mass = solve(n,m,c)
    L = x[-1]
    contact = max(abs(potential(x,y,w)-v).max(),abs(potential(y,x,q)-v).max())
    grid = np.linspace(-L,L,4001)
    badU = max(0,v-potential(grid,y,w).min())
    badV = max(0,potential(grid,x,q).max()-v)
    if min(np.diff(x))<=0 or (n>1 and min(np.diff(y))<=0) or not abs(y).max()<L:
        raise ArithmeticError("node order")
    if min(q.min(), w.min())<=0 or max(mass,contact,badU,badV)>1e-9:
        raise ArithmeticError("saddle diagnostics")
    print(f"{n:4d} {m:4d} {c:6.3f} {L:15.11f} {v:15.12f} {residual:9.2e} {mass:9.2e} {contact:9.2e} {badU:9.2e} {badV:9.2e}")
    if show_nodes:
        for label,z in [("Y",y),("w",w),("X",x),("q",q)]:
            print(label, z.tolist())

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", type=float, nargs=3, metavar=("n","m","c"),
                        help="solve phase n,m at c, e.g. --phase 5 6 0.4")
    a = parser.parse_args()
    print("NumPy",np.__version__)
    print("   n    m      c               L               v     eqInf   sumDiff   contact     bad_U     bad_V")
    if a.phase is not None:
        n,m,c = a.phase
        if not (n.is_integer() and m.is_integer()):
            parser.error('n and m must be integers')
        demo(int(n),int(m),c,True)
    else:
        for n in [1,2,3,4,10,20,50,100]:
            for m in [n,n+1]:
                if m >= 2:
                    for c in [0.25,1.0]:
                        demo(n,m,c)
