"""Exact finite diagnostics for the universal probe-count proof.
These checks support, and do not replace, the all-dimension written argument.
"""
import json
from pathlib import Path
import sympy as s

def basis_sym(n):
    out = []
    for i in range(n):
        for j in range(i,n):
            M = s.zeros(n)
            M[i,j]=1
            M[j,i]=1
            out.append(M)
    return out

def upper(M):
    return s.Matrix([M[i,j] for i in range(M.rows) for j in range(i,M.rows)])

def gramian_solver(A):
    n=A.rows
    basis=basis_sym(n)
    L=s.Matrix.hstack(*(upper(A*P+P*A.T) for P in basis))
    inv=L.inv()
    def solve(b):
        cs=inv*(-upper(b*b.T))
        P=s.zeros(n)
        for c,B in zip(cs,basis):
            P+=c*B
        assert A*P+P*A.T == -b*b.T
        return P
    return solve

def identification_matrix(A, inputs):
    n=A.rows
    solve=gramian_solver(A)
    blocks=[]
    for k,b in enumerate(inputs):
        P=solve(b)
        cols=[]
        for a in range(n):
            for c in range(n):
                E=s.zeros(n); E[a,c]=1
                cols.append(upper(E*P+P*E.T))
        Q=s.zeros(n*(n+1)//2,len(inputs))
        Q[:,k]=upper(b*b.T)
        blocks.append(s.Matrix.hstack(*cols,Q))
    return s.Matrix.vstack(*blocks)

def jordan_real(k,a=-1):
    A=a*s.eye(k)
    for i in range(k-1): A[i,i+1]=1
    return A

def jordan_complex(k,a=-1,w=2):
    E=s.Matrix([[a,-w],[w,a]])
    A=s.diag(*([E]*k))
    for j in range(k-1):
        A[2*j:2*j+2,2*j+2:2*j+4]=s.eye(2)
    return A

def check(name,A,inputs,expected_nullity):
    M=identification_matrix(A,inputs)
    rank=M.to_DM().rank()
    nullity=M.cols-rank
    assert nullity==expected_nullity,(name,rank,nullity,expected_nullity)
    n=A.rows
    planted=s.Matrix(list(A)+[1]*len(inputs))
    assert M*planted==s.zeros(M.rows,1)
    return dict(name=name,n=n,probes=len(inputs),equations=M.rows,unknowns=M.cols,rank=rank,nullity=nullity)

def main():
    cases=[
        ("scalar_2",-s.eye(2)),
        ("scalar_3",-s.eye(3)),
        ("scalar_5",-s.eye(5)),
        ("distinct_4",s.diag(-1,-2,-3,-4)),
        ("real_chain_4",jordan_real(4)),
        ("two_equal_real_chains",s.diag(jordan_real(2),jordan_real(2))),
        ("complex_simple",jordan_complex(1)),
        ("complex_chain_2",jordan_complex(2)),
        ("repeated_complex_blocks",s.diag(jordan_complex(1),jordan_complex(1))),
        ("real_complex_mix",s.diag(jordan_real(2),jordan_complex(1))),
        ("two_real_one_complex",s.diag(-1,-1,jordan_complex(1))),
        ("complex_chain_real_mix",s.diag(jordan_complex(2),jordan_real(1))),
    ]
    records=[]
    for name,A in cases:
        n=A.rows
        eye=s.eye(n)
        inputs=[eye[:,i] for i in range(n)]+[s.ones(n,1)]
        records.append(check(name+"_witness",A,inputs,1))
        print(records[-1],flush=True)
    for n in [2,3,4,5]:
        records.append(check("scalar_lower_bound_"+str(n),-s.eye(n),[s.eye(n)[:,i] for i in range(n)],n))
    # Nonorthogonal coordinates do not change the exact kernel dimension.
    A0=s.diag(jordan_real(2),jordan_complex(1))
    T=s.Matrix([[1,1,0,1],[0,1,1,0],[0,0,1,1],[0,0,0,1]])
    A=T*A0*T.inv()
    inputs=[T[:,i] for i in range(4)]+[T*s.ones(4,1)]
    records.append(check("nonorthogonal_similarity",A,inputs,1))
    # Explicit rational generic designs, not the special Jordan-basis witness.
    B=s.Matrix([[1,2,-1,3,1],[2,-1,3,1,4],[-1,3,2,4,1],[3,1,4,-2,2]])
    for name,A in cases:
        if A.rows==4:
            records.append(check(name+"_rational_design",A,[B[:,i] for i in range(5)],1))
    result=dict(schema="finite_exact_diagnostics_v1",arithmetic="sympy rational exact",scope="rank witnesses and scalar lower-bound instances; not a proof of generality",checks=len(records),all_passed=True,records=records)
    out=Path(__file__).resolve().parent/"universal_exact.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(dict(checks=len(records),all_passed=True,output=str(out))))
if __name__=="__main__": main()

