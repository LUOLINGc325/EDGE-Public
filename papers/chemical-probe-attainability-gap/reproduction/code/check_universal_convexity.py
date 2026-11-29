"""Exact author-side diagnostics for Theorem U; no formal proof claim."""
from pathlib import Path
import json
import sympy as sp

OUT = Path(__file__).resolve().parents[1] / "results/universal_convexity_checks.json"
OUT.parent.mkdir(exist_ok=True)
Q = sp.Rational
checks = []

def record(name, condition, detail=""):
    ok = bool(condition)
    checks.append({"name": name, "passed": ok, "detail": detail})
    if not ok:
        raise AssertionError(name)

def image(S, b, w):
    W = sp.diag(*w)
    return (S*W*S.T).inv()*S*W*b

def separator_products(S, b, u, z):
    return [(z.dot(S[:,j]))*(b[j]-S[:,j].dot(u)) for j in range(S.cols)]

# Three projective directions, one repeated: all arithmetic rational.
S = sp.Matrix([[1,0,1,1], [0,1,1,0]])
b = sp.Matrix([0,0,1,2])
x = sp.Matrix([Q(1,4),Q(1,4)])
y = sp.Matrix([Q(7,4),-Q(1,2)])
wx, wy = [9,2,1,1], [1,1,2,9]
record("duplicate_first_endpoint", image(S,b,wx)==x)
record("duplicate_second_endpoint", image(S,b,wy)==y)
m=(x+y)/2
record("duplicate_strict_separator", separator_products(S,b,m,sp.Matrix([0,1])) == [0,Q(1,8),Q(1,8),0])

# Symbolic four-direction witness, valid for every t>1.
t=sp.symbols("t", positive=True)
S4=sp.Matrix([[1,0,1,1], [0,1,1,t]])
b4=sp.Matrix([0,0,1,2*t])
x4=sp.Matrix([Q(1,8),Q(1,8)])
y4=sp.Matrix([-Q(1,4),Q(3,2)])
w4x=[16,8*(t+1),Q(4,3),8/(15*t-1)]
w4y=[2*(t-1),(t-1)/3,2*(t+1),4/(2*t+1)]
record("four_direction_first_balance_symbolic", sp.simplify(S4*sp.diag(*w4x)*(b4-S4.T*x4))==sp.zeros(2,1))
record("four_direction_second_balance_symbolic", sp.simplify(S4*sp.diag(*w4y)*(b4-S4.T*y4))==sp.zeros(2,1))
prod4=separator_products(S4,b4,(x4+y4)/2,sp.Matrix([1,0]))
record("four_direction_separator_symbolic", all(sp.simplify(a-c)==0 for a,c in zip(prod4,[Q(1,16),0,Q(1,4),(19*t+1)/16])))
for val in [Q(3,2),Q(2),Q(7,5),Q(11),Q(1001,1000)]:
    record(f"four_direction_weights_positive_{val}", all(v.subs(t,val)>0 if hasattr(v,"subs") else v>0 for v in w4x+w4y))

# Circuit block: all barycentric coordinates can be prescribed.
SC=sp.Matrix([[1,0,0,1], [0,1,0,2], [0,0,1,-1]])
bC=sp.Matrix([1,0,2,4])
c=sp.Matrix([-1,-2,1,1])
lam=[Q(1,10),Q(2,10),Q(3,10),Q(4,10)]
wC=[c[i]**2/lam[i] for i in range(4)]
basic=[]
for i in range(4):
    ix=[j for j in range(4) if j!=i]
    SB=SC[:,ix]
    basic.append(SB.T.inv()*bC[ix,0])
comb=sum((lam[i]*basic[i] for i in range(4)),sp.zeros(3,1))
record("circuit_barycentric_surjectivity",image(SC,bC,wC)==comb)
record("circuit_kernel",SC*c==sp.zeros(3,1))

# A genuine contraction + deletion lift in dimension three.
# Retained indices 0,1,3,4; contract basis index 2; delete 5,6.
SL=sp.Matrix([[1,0,0,1,1,1,0], [0,1,0,1,2,-2,1], [0,0,1,1,-1,3,1]])
mid0=sp.Matrix([-Q(1,16),Q(13,16),0])
zL=sp.Matrix([1,0,0])
bL=sp.Matrix([0,0,0,1,4,0,0])
for j in [5,6]:
    bL[j]=SL[:,j].dot(mid0)+zL.dot(SL[:,j])
found=None
for T in [1,10,100,1000,10000,100000]:
    wa=[16,24,T,Q(4,3),Q(8,29),Q(1,T),Q(1,T)]
    wb=[2,Q(1,3),T,6,Q(4,5),Q(1,T),Q(1,T)]
    xa,xb=image(SL,bL,wa),image(SL,bL,wb)
    mid=(xa+xb)/2
    products=separator_products(SL,bL,mid,zL)
    strict=all(v>0 if zL.dot(SL[:,j])!=0 else v==0 for j,v in enumerate(products))
    if strict:
        found={"T":T,"b":[str(v) for v in bL],"first_point":[str(v) for v in xa],"second_point":[str(v) for v in xb],"midpoint":[str(v) for v in mid],"separator_products":[str(v) for v in products]}
        break
record("finite_positive_contraction_deletion_lift",found is not None)

payload={"kind":"author_exact_diagnostics_not_formal_proof","checks":checks,"passed":all(c["passed"] for c in checks),"count":len(checks),"finite_lift_witness":found,"limits":"These identities and one finite lift are checks of explicit formulas. The universal classification and the general lifting limit require the written proof."}
OUT.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"passed":payload["passed"],"count":len(checks),"finite_lift_T":found["T"] if found else None,"output":str(OUT)},ensure_ascii=False))
