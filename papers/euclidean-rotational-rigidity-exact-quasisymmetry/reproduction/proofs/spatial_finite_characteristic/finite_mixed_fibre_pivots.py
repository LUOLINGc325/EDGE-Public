"""Normal pivots on each critical exceptional orbit, including exceptional integration constants."""
from finite_mixed_variation import *
from finite_mixed_invariant import inv,mat
def report(tag,u):
    for k,g in [('num',u.n),('den',u.d)]:
        v=inv(g);allowed=(rr.n,rr.n+2,pp.n,pp.n**2+2*rr.n*(rr.n+2),pp.n**2-2*pp.n+2*rr.n*(rr.n+2))
        assert all(any(not a%b and not b%a for b in allowed) for a,m in v.factor()[1]);print(tag,k,[(str(p),m) for p,m in v.factor()[1]],flush=True)
def determinant(A):
    return A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
def run():
    J,c=setup();rows=[c[:3]]
    for j in range(2):
        row=rows[-1];rows.append([adv(row[j],0)+sum((row[k]*J[k][j] for k in range(3)),F()) for j in range(3)])
    report('3x3',determinant(rows));report('dX/dp',X.der(1));report('dr',r0);report('den X',F(X.d))
if __name__=='__main__':run()
