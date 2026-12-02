"""Exact rational certificate for modal-order constructions. No floating arithmetic."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json

checks = 0
def check(v, label):
    global checks
    checks += 1
    if not v:
        raise AssertionError(label)

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def product_linear(values):
    p=[F(1)]
    for x in values:
        p=mul(p,[F(x),F(-1)])
    return p

def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return c

def prod(values):
    p=F(1)
    for x in values:p*=x
    return p

records=[]
for h in range(2,11):
    lam=2**h
    N=h*h
    d=N-1
    q=[lam**j for j in range(1,h+1)]
    gamma=[2**(h*j-1) for j in range(1,h+1)]
    beta=[]
    for j,qj in enumerate(q):
        value=-prod(g-qj for g in gamma)/prod(ql-qj for l,ql in enumerate(q) if l!=j)
        beta.append(value)
        check(value>0,('positive_rank_one_square',h,j))
        check(gamma[j]<q[j],('upper_interlace',h,j))
        if j: check(q[j-1]<gamma[j],('lower_interlace',h,j))
    polydiff=add(product_linear(gamma),[-x for x in product_linear(q)])
    for j,bj in enumerate(beta):
        polydiff=add(polydiff,[bj*x for x in product_linear(q[:j]+q[j+1:])])
    check(all(x==0 for x in polydiff),('exact_partial_fraction_identity',h))
    alpha=[F(lam,lam-1)*bj/qj for bj,qj in zip(beta,q)]
    check(sum(alpha)==1,('unit_complement_vector',h))
    check(all(a>0 for a in alpha),('nonzero_distinct_supports',h))
    poles=Counter()
    for j in range(h): poles[lam**j]+=h-j
    for j in range(h-1): poles[2**(h*(j+1)-1)]+=j+1
    check(sum(poles.values())==N,('modal_count',h))
    zero_from_rank_one=Counter({lam*p:m for p,m in poles.items()})
    for qj in q: zero_from_rank_one[qj]-=1
    for gj in gamma: zero_from_rank_one[gj]+=1
    zero_from_rank_one=+zero_from_rank_one
    upper=2**(h*h-1)
    target=poles.copy()
    target[1]-=h
    target[upper]+=h
    target=+target
    check(zero_from_rank_one==target,('full_spectrum_multiplicities',h))
    check(prod([F(z)**m for z,m in target.items()])/prod([F(p)**m for p,m in poles.items()])==F(lam)**d,('isotropic_determinant',h))
    events=sorted(set(poles)|set(target))
    for left,right in zip(events,events[1:]):
        x=F(left+right,2)
        n=sum(m for p,m in poles.items() if p<x)-sum(m for z,m in target.items() if z<x)
        check(n==(h if 1<x<upper else 0),('exact_inertia_cell',h,left,right))
    check((N-1)//h==h-1,('lower_bound_before_saturation',h))
    if h>=3:
        comm=2*(lam-1)**4*alpha[0]*alpha[1]*(1-alpha[0]-alpha[1])
        check(comm>0,('noncommutativity_certificate',h))
    records.append({'h':h,'d':d,'k':h,'N':N,'lambda':lam,'pole_groups':len(poles),'zero_groups':len(target),'all_checks':'pass'})

# Small rational example.
lam=8
q=[8,64,512];gamma=[4,32,256]
beta=[F(124,147),F(720,49),F(40640,147)]
alpha=[F(124,1029),F(270,1029),F(635,1029)]
check(sum(alpha)==1,'small_unit_vector')
check(all(F(7)*p*a==b for p,a,b in zip([1,8,64],alpha,beta)),'small_v_from_w')
polydiff=add(product_linear(gamma),[-x for x in product_linear(q)])
for j,bj in enumerate(beta):
    polydiff=add(polydiff,[bj*x for x in product_linear(q[:j]+q[j+1:])])
check(all(x==0 for x in polydiff),'small_rational_characteristic_identity')
check(2*7**4*prod(alpha)==F(1574800,16807),'small_commutator_norm_squared')

result={'kind':'finite_exact_rational_diagnostic','formal_proof':False,'floating_arithmetic_used':False,
        'assertions':checks,'families':records,
        'small_example':{'d':8,'k':3,'N':9,'lambda':8,
                         'poles':[1,1,1,4,8,8,32,32,64],
                         'zeros':[4,8,8,32,32,64,256,256,256],
                         'complement_squared_components':[str(a) for a in alpha],
                         'commutator_frobenius_squared':'1574800/16807'},
        'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope_note':'Finite diagnostics of the explicit formulas; universal claims require the written proofs in manuscript/paper.en.md.'}
path=Path(__file__).resolve().parents[1] / 'results' / 'mode_order_exact_results.json'
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'assertions':checks,'families':len(records),'result_path':str(path),'status':'pass'},indent=2))

