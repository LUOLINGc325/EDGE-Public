"""Exact contraction of the 120-site variational state. Requires python-flint."""
from flint import fmpz_mat
from itertools import product
L=[1,1,1,1,3,3,3,5]
D=[-289,-84,-9,33,-22,27,71,-11]
edges={(i+1,j+5):x for i,row in enumerate([[-11,-35,-28],[-23,16,-49],[-6,-25,-20],[-34,9,-32]])
       for j,x in enumerate(row)}
edges.update({(5,8):1,(6,8):2,(7,8):-16})
labels=[(i+1,d) for i,l in enumerate(L) for d in range(-l,l+1,2)]
def a(s,left,right):
    i,d=left
    j,e=right
    if e!=d+2*s:return 0
    l=L[i-1]
    r=(l+d)//2
    if i==j:return D[i-1]*[2*(l-r+1),d,-r-1][s+1]
    if (i,j) in edges:return edges[i,j]*[2*(l+1-r)*(l+2-r),2*(r+1)*(l-r+1),(r+1)*(r+2)][s+1]
    return -edges.get((j,i),0)*[2,-2,1][s+1]
S=[-1,0,1]
A={s:fmpz_mat([[a(s,x,y) for y in labels] for x in labels]) for s in S}
B={(s,t):(A[s]*A[t]).tolist() for s in S for t in S}
C={s:A[s].tolist() for s in S}
def elements(i,j,k,l):
    u=sum(C[s][i][k]*C[s][j][l] for s in S)
    v=sum(s*t*B[s,t][i][k]*B[s,t][j][l] for s,t in B)
    for s,t in product([-1,0],[0,1]):
        x,y=B[s,t],B[s+1,t-1]
        v+=x[i][k]*y[j][l]+y[i][k]*x[j][l]
    return u,v
U=V=0
for delta in range(-10,11,2):
    w=[(i,j) for i,(_,d) in enumerate(labels) for j,(_,e) in enumerate(labels) if d-e==delta]
    n=len(w)
    u,v=zip(*(elements(*x,*y) for x in w for y in w))
    T,O=fmpz_mat(n,n,u),fmpz_mat(n,n,v)
    R=T**118
    for M in [O,T*T]:
        z=sum(R[i,j]*M[j,i] for i in range(n) for j in range(n))
        if M is O:U+=z
        else:V+=z
if not(V>0 and 500000*U+700741*V<0):raise ArithmeticError
print("U",U)
print("V",V)
print("floor(-10^12 U/V)",-10**12*U//V)
