"""Rational Bernstein certificates for the entire symmetric two-atom family.

Proves B(alpha)>=bound uniformly in x in (0,1) and c>=0.
This does NOT bound the unrestricted spatial-control optimum V(alpha).
"""
from fractions import Fraction as F
from math import comb
import argparse
import json
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p)>1 and p[-1]==0:
        p.pop()
    return p


def add(p,q):
    r=[F(0)]*max(len(p),len(q))
    for i,v in enumerate(p): r[i]+=v
    for i,v in enumerate(q): r[i]+=v
    return trim(r)


def scale(p,c): return trim([v*c for v in p])


def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return trim(r)


def exact_divide(p,q):
    p=list(p); out=[F(0)]*(len(p)-len(q)+1)
    for i in range(len(out)-1,-1,-1):
        out[i]=p[i+len(q)-1]/q[-1]
        for j,b in enumerate(q): p[i+j]-=out[i]*b
    assert all(v==0 for v in p)
    return trim(out)


def bernstein(p,degree=None):
    d=len(p)-1 if degree is None else degree
    return [sum((p[j]*F(comb(k,j),comb(d,j)) for j in range(min(k,len(p)-1)+1)),F(0)) for k in range(d+1)]


def split_half(b):
    row=list(b); left=[row[0]]; right=[row[-1]]
    while len(row)>1:
        row=[(row[j]+row[j+1])/2 for j in range(len(row)-1)]
        left.append(row[0]); right.append(row[-1])
    return left,list(reversed(right))


def on_interval(p,l,r):
    """Independent power substitution, used by the certificate verifier."""
    d=len(p)-1
    return [sum((p[i]*comb(i,j)*l**(i-j)*(r-l)**j for i in range(j,d+1)),F(0)) for j in range(d+1)]


def make_polys(alpha,bound):
    # P(y)=y^2[a+b*y^2+c*y^4]; validate the full interval exactly.
    a=alpha; b=4-3*alpha; c=F(7,30)*(8*alpha-9)
    assert a>0 and a+b+c>0, 'invalid target density endpoint'
    if c>0 and 0 < -b/(2*c) < 1:
        assert 4*a*c-b*b>0, 'target density must be strictly positive inside'
    assert a/3+b/5+c/7 == F(1,2)
    M1=(97-4*alpha)/240; M2=(639-40*alpha)/1890
    J0=M1+M2
    assert bound<=J0, 'bound exceeds zero-control value'
    L=[M1,F(-1,2),F(0),F(0),alpha/12,F(0),(4-3*alpha)/30,F(0),(8*alpha-9)/240]
    ell=exact_divide(L,[F(1),F(-2),F(1)])
    one_minus=[F(1),F(-1)]
    A=scale(mul([F(0),F(1)],mul(one_minus,ell)),2)
    C=mul(one_minus,add([M1],scale(mul(one_minus,ell),-1)))
    K=add([M2,M1],mul([F(1),F(-3)],mul(one_minus,ell)))
    H=add(C,scale(A,-1))
    D=add([bound],scale(K,-1))
    R=add(scale(mul(A,C),4),scale(mul(D,D),-1))
    return {'H_C_minus_A':H,'D_bound_minus_K':D,'R_4AC_minus_D2':R},J0


def certify(alpha,bound,max_depth=40):
    polys,J0=make_polys(alpha,bound)
    keys=list(polys)
    stack=[('',[bernstein(polys[k]) for k in keys])]
    leaves=[]; nodes=0
    while stack:
        path,bs=stack.pop(); nodes+=1
        reason = 'H_C_minus_A_nonpositive' if max(bs[0])<=0 else (
            'D_bound_minus_K_nonpositive' if max(bs[1])<=0 else (
            'R_discriminant_nonnegative' if min(bs[2])>=0 else None))
        if reason:
            leaves.append({'path':path,'reason':reason})
            continue
        if min(bs[0])>0 and min(bs[1])>0 and max(bs[2])<0:
            return {'status':'REFUTED_BOUND','path':path,'nodes':nodes}
        if len(path)>=max_depth:
            return {'status':'UNRESOLVED','path':path,'nodes':nodes,'max_depth':max_depth}
        splits=[split_half(b) for b in bs]
        stack.append((path+'1',[pair[1] for pair in splits]))
        stack.append((path+'0',[pair[0] for pair in splits]))
    out={'status':'CERTIFIED','claim':'B(alpha) >= bound for all symmetric two-atom controls',
         'not_unrestricted_global_control_bound':True,
         'alpha':str(alpha),'bound':str(bound),'zero_control':str(J0),
         'arithmetic':'fractions.Fraction and Bernstein convex-hull enclosure',
         'polynomials':{k:[str(c) for c in p] for k,p in polys.items()},
         'leaves':leaves,'leaf_count':len(leaves),'node_count':nodes,
         'max_leaf_depth':max(len(x['path']) for x in leaves)}
    verify(out)
    out['independent_power_substitution_verification']='PASS'
    return out


def verify(cert):
    polys,J0=make_polys(F(cert['alpha']),F(cert['bound']))
    assert cert['polynomials']=={k:[str(c) for c in p] for k,p in polys.items()}
    leaves=cert['leaves']; paths=[row['path'] for row in leaves]
    assert len(set(paths))==len(paths)
    assert sum((F(1,2**len(p)) for p in paths),F(0))==1
    sorted_paths=sorted(paths)
    assert all(not b.startswith(a) for a,b in zip(sorted_paths,sorted_paths[1:]))
    for row in leaves:
        path=row['path']; n=int(path,2) if path else 0
        l=F(n,2**len(path)); r=F(n+1,2**len(path))
        reason=row['reason']
        key={'H_C_minus_A_nonpositive':'H_C_minus_A',
             'D_bound_minus_K_nonpositive':'D_bound_minus_K',
             'R_discriminant_nonnegative':'R_4AC_minus_D2'}[reason]
        bs=bernstein(on_interval(polys[key],l,r))
        assert (min(bs)>=0 if reason=='R_discriminant_nonnegative' else max(bs)<=0)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--alpha',required=True)
    parser.add_argument('--bound',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--max-depth',type=int,default=40)
    args=parser.parse_args()
    result=certify(F(args.alpha),F(args.bound),args.max_depth)
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['polynomials','leaves']},indent=2))
