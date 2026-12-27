from math import prod
def order(n,edges):
    C=[[2*int(i==j) for j in range(n)] for i in range(n)]
    for i,j,c in edges:
        C[i][j],C[j][i]=-c,-1
    def orb(i):
        v=tuple(int(k==i) for k in range(n))
        pending=[v];seen={v}
        while pending:
            x=pending.pop()
            for j in range(i+1):
                y=tuple(x[k]-x[j]*C[j][k] for k in range(n))
                if y not in seen:
                    pending.append(y); seen.add(y)
        return len(seen)
    return prod(orb(i) for i in range(n))
assert order(2,[(0,1,3)])==12
assert order(4,[(0,1,1),(1,2,2),(2,3,1)])==1152
for n,o in [(6,51840),(7,2903040),(8,696729600)]:
    assert order(n,[(i,i+1,1) for i in range(n-2)]+[(2,n-1,1)])==o
print("Weyl orders verified")
