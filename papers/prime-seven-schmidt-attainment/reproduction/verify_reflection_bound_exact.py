"""Exact finite certificate for the exceptional seven-dimensional inequality.

With v=(1,0,1,-1,-1), w=(0,1,1,-1,-1), let Q_v,Q_w be the
computational-basis permutations reflecting F_7^5 along v,w.  On the
permutation-symmetric fifth tensor power, this checks

  (9/4)(I-Q_v) - (I-(Q_v Q_w+Q_w Q_v)/2) >= 0.

Every entry is obtained by integer counting over all 7^5 points; the final
PSD check uses rational LDL factors and re-multiplies them exactly.  No
floating-point or numerical eigensolver is used by this verifier.
"""
from itertools import product, combinations_with_replacement
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import hashlib,json

D=7
V=(1,0,1,-1,-1)
W=(0,1,1,-1,-1)

def reflection(x,a):
    c=(-2*pow(sum(t*t for t in a)%D,-1,D)*sum(t*y for t,y in zip(a,x)))%D
    return tuple((y+c*t)%D for y,t in zip(x,a))

def fraction_pair(f):return [f.numerator,f.denominator]

def ldl_certificate(M):
    n=len(M);S=[[Fraction(x) for x in row] for row in M]
    L=[[Fraction(i==j) for j in range(n)] for i in range(n)];diag=[]
    for k in range(n):
        d=S[k][k];assert d>=0,('negative_pivot',k,d)
        diag.append(d)
        if d==0:
            assert all(S[i][k]==0 for i in range(k,n)),('zero_pivot_nonzero_column',k)
            continue
        for i in range(k+1,n):L[i][k]=S[i][k]/d
        for i in range(k+1,n):
            for j in range(k+1,n):S[i][j]-=L[i][k]*d*L[j][k]
    for i in range(n):
        for j in range(n):
            assert sum(L[i][k]*diag[k]*L[j][k] for k in range(n))==M[i][j]
    return {'pivots':[fraction_pair(x) for x in diag],
            'L':[[fraction_pair(x) for x in row] for row in L],
            'rank':sum(x>0 for x in diag),'exact_reconstruction':True}

def main():
    orbits=list(combinations_with_replacement(range(D),5));oi={x:i for i,x in enumerate(orbits)}
    n=len(orbits);counts=[0]*n;C=[[0]*n for _ in range(n)];T=[[0]*n for _ in range(n)]
    for x in product(range(D),repeat=5):
        i=oi[tuple(sorted(x))];counts[i]+=1
        y=reflection(x,V);z=reflection(reflection(x,W),V)
        assert reflection(y,V)==x
        j=oi[tuple(sorted(y))];k=oi[tuple(sorted(z))]
        C[i][j]+=1;T[i][k]+=1
    assert sum(counts)==7**5
    assert all(sum(C[i])==counts[i] and sum(T[i])==counts[i] for i in range(n))
    assert all(C[i][j]==C[j][i] for i in range(n) for j in range(n))
    M=[[5*counts[i]*(i==j)-9*C[i][j]+2*(T[i][j]+T[j][i]) for j in range(n)] for i in range(n)]
    blocks=defaultdict(list)
    for i,x in enumerate(orbits):blocks[(sum(x)%D,sum(t*t for t in x)%D)].append(i)
    key={i:k for k,ind in blocks.items() for i in ind}
    assert all(M[i][j]==0 for i in range(n) for j in range(n) if key[i]!=key[j])
    cert=[]
    for k,inds in sorted(blocks.items()):
        B=[[M[i][j] for j in inds] for i in inds]
        record={'sum_mod_7':k[0],'sumsq_mod_7':k[1],'indices':inds,
                'orbits':[list(orbits[i]) for i in inds],'multiplicities':[counts[i] for i in inds],
                'integer_matrix':B}
        record.update(ldl_certificate(B));cert.append(record)
    result={'scope':'Sym^5(C^7) reflection-energy inequality; no claim for all Schmidt spectra',
            'dimension':n,'full_points':7**5,'blocks':len(blocks),'largest_block':max(map(len,blocks.values())),
            'rank':sum(c['rank'] for c in cert),'nullity':n-sum(c['rank'] for c in cert),
            'kappa':[9,4],'v':list(V),'w':list(W),
            'matrix_formula':'5 diag(multiplicities)-9 C+2(T+T.T)',
            'all_exact_LDL_reconstructions_passed':True,'all_pivots_nonnegative':True,
            'uses_floating_point':False,'certificates':cert}
    text=json.dumps(result,indent=2)+'\n';out=Path(__file__).resolve().parent/'reflection_bound_exact.json';out.write_text(text)
    print(json.dumps({k:v for k,v in result.items() if k!='certificates'},indent=2))
    print('sha256',hashlib.sha256(text.encode()).hexdigest())

if __name__=='__main__':main()
