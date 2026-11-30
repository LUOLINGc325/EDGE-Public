"""Independent exact reconstruction; no floating-point channel fitting."""
from pathlib import Path
import json
import sympy as S

base=Path(__file__).resolve().parent
rec=json.loads((base/'rational_psd_certificate.json').read_text())
t=S.Rational(4,5)
s=S.Rational(1,16)
u=S.Rational(3,125)
I2=S.eye(2)

def E(i,j):
    M=S.zeros(2);M[i,j]=1;return M

def depol(X):
    return t*X+(1-t)*S.trace(X)*I2/2

def damping(X):
    return S.Matrix([[X[0,0]+(1-s)*X[1,1],S.sqrt(s)*X[0,1]],
                     [S.sqrt(s)*X[1,0],s*X[1,1]]])

J=S.zeros(16)
for i in range(2):
    for j in range(2):
        for k in range(2):
            for l in range(2):
                inp=S.zeros(4);inp[2*i+j,2*k+l]=1
                J+=S.kronecker_product(inp,S.kronecker_product(depol(E(i,k)),damping(E(j,l))))

def pt_output_b(M):
    out=S.zeros(16)
    for i in range(16):
        ii,ao,bo=i//4,(i%4)//2,i%2
        for j in range(16):
            jj,ap,bp=j//4,(j%4)//2,j%2
            out[i,j]=M[4*ii+2*ao+bp,4*jj+2*ap+bo]
    return out

def pt_output_both(M):
    return S.Matrix(16,16,lambda i,j:M[4*(i//4)+j%4,4*(j//4)+i%4])

H=pt_output_b(J)
stored=S.Matrix([[S.Rational(v) for v in row] for row in rec['h']])
assert H==stored
Q=S.Matrix(rec['q_numerator'])/rec['q_denominator']
P=H+u*S.eye(16)-pt_output_both(Q)
assert Q==Q.T and P==P.T

def components(M):
    todo=set(range(M.rows)); ans=[]
    while todo:
        group={min(todo)};todo-=group
        work=list(group)
        while work:
            i=work.pop()
            adjacent={j for j in todo if M[i,j]!=0}
            todo-=adjacent;group|=adjacent;work.extend(adjacent)
        ans.append(sorted(group))
    return ans

checks={}
for name,M in [('P',P),('Q',Q)]:
    checks[name]=[]
    for group in components(M):
        B=M.extract(group,group)
        minors=[S.factor(B[:k,:k].det()) for k in range(1,len(group)+1)]
        assert all(x>0 for x in minors)
        checks[name].append({'indices':group,'leading_principal_minors':[str(x) for x in minors]})

y=S.Rational(11,72)
v=S.Matrix([S.sqrt(1-y),0,0,S.sqrt(y)])
input_rho=v*v.T
out=S.zeros(4)
for i in range(2):
    for j in range(2):
        for k in range(2):
            for l in range(2):
                out+=input_rho[2*i+j,2*k+l]*S.kronecker_product(E(i,k),damping(depol(E(j,l))))
pt=S.Matrix(4,4,lambda i,j:out[2*(i//2)+j%2,2*(j//2)+i%2])
block=pt.extract([1,2],[1,2])
n=S.Rational(97,3840)
assert S.simplify((block+n*S.eye(2)).det())==0
assert S.trace(block)+n>0
assert block.det()<0
assert pt[0,0]>0 and pt[3,3]>0
assert all(pt[i,j]==0 for i in [0,3] for j in [1,2])

report={'channel_reconstruction_matches_H':True,'positivity_method':'exact rational Sylvester leading minors on independently found blocks',
        'midpoint_upper':str(u),'endpoint_input_excited_probability':str(y),
        'endpoint_negative_eigenvalue':str(-n),'strict_gap_over_certificate':str(n-u),
        'endpoint_pt_block':[[str(x) for x in row]for row in block.tolist()],
        'blocks':checks}
print(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='blocks'},indent=2))
print('Exact independent certificate check passed; P and Q both positive definite.')
