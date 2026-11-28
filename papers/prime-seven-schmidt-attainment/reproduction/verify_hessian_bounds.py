"""Exact universal Hessian bounds at seven-dimensional one-outlier spectra.

Reconstructs all 7^4 affine cubes, derives their integer Hessian matrices,
and verifies the stated parameter-uniform bounds using rational algebra.
No floating-point eigenvalue is used in the certificate.
"""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json
import sympy as sp

D=7
OUT=Path(__file__).resolve().parent

def matrices():
    rows=[sp.zeros(D) for _ in range(7)]
    cubes=Counter()
    for j,a,b,c in product(range(D),repeat=4):
        counts=[0]*D
        for e,f,g in product(range(2),repeat=3):
            counts[(j+e*a+f*b+g*c)%D]+=1
        cubes[tuple(counts)]+=1
    for counts,multiplicity in cubes.items():
        for i in range(D):
            for j in range(D):
                factor=multiplicity*counts[i]*(counts[j]-(i==j))
                if not factor:continue
                exponent=counts[0]-(i==0)-(j==0)
                for k in range(exponent+1):
                    rows[k][i,j]+=factor*comb(exponent,k)
    return rows

def psd_exact(matrix):
    """Rational symmetric elimination, including exact zero-pivot checks."""
    residual=sp.Matrix(matrix)
    pivots=[]
    for k in range(residual.rows):
        pivot=residual[k,k]
        assert pivot>=0,('negative pivot',k,pivot)
        pivots.append(str(pivot))
        if pivot==0:
            assert all(residual[k,j]==0 for j in range(k,residual.rows))
            continue
        column=[residual[j,k] for j in range(residual.rows)]
        for i in range(k+1,residual.rows):
            for j in range(k+1,residual.rows):
                residual[i,j]-=column[i]*column[j]/pivot
    return pivots

def bernstein(poly,x):
    p=sp.Poly(poly,x);n=p.degree()
    coefficients=[sum(p.nth(k)*sp.Rational(comb(i,k),comb(n,k))
                      for k in range(i+1)) for i in range(n+1)]
    reconstructed=sum(coefficients[i]*comb(n,i)*x**i*(1-x)**(n-i)
                      for i in range(n+1))
    assert sp.expand(reconstructed-poly)==0
    assert all(v>=0 for v in coefficients)
    return [str(v) for v in coefficients]

def main():
    mm=matrices();I=sp.eye(D)
    pos_pivots=[]
    for k,M in enumerate(mm):
        subtract=336 if k==2 else 48 if k==4 else 0
        pos_pivots.append(psd_exact(M-subtract*I))
    x,z=sp.symbols('x z')
    H=sum(((-x)**k*M for k,M in enumerate(mm)),sp.zeros(D))
    A=H[0,0];B=H[0,1];E=sum(H[1,j] for j in range(1,D))
    assert all(H[0,j]==B for j in range(1,D))
    assert all(sum(H[i,j] for j in range(1,D))==E for i in range(1,D))
    s1=x*x*(48*x*x-224*x+336)
    s2=x*x*(48*x*x-176*x+336)
    s3=x*x*(144*x*x-640*x+1008)
    factorization=(z-s1)*(z-s2)**2*(z-s3)**2*((z-A)*(z-E)-6*B*B)
    assert sp.expand(H.charpoly(z).as_expr()-factorization)==0
    negative_scalar_bernstein=[]
    for scalar in [s1,s2,s3]:
        negative_scalar_bernstein.append(bernstein(sp.cancel(scalar/x**2)-160,x))
    a_lower=bernstein(A-160*x*x,x)
    determinant=sp.cancel(((A-160*x*x)*(E-160*x*x)-6*B*B)/x**2)
    determinant_lower=bernstein(determinant,x)
    assert all(sp.Rational(v)>0 for v in a_lower+determinant_lower)
    record={
        'status':'PASS_EXACT_RATIONAL',
        'dimension':D,
        'affine_cubes':D**4,
        'positive_outlier_bound':'Hessian H(b*1+delta*e0) >= (336*b^4*delta^2+48*b^2*delta^4) I for b,delta>=0',
        'negative_outlier_bound':'Hessian H(b*1+delta*e0) >= 160*b^4*delta^2 I for b>0 and -b<=delta<=0',
        'integer_coefficient_matrices':[[[int(M[i,j]) for j in range(D)] for i in range(D)] for M in mm],
        'positive_rational_pivots':pos_pivots,
        'negative_scalar_bernstein':negative_scalar_bernstein,
        'negative_block_A_minus_160_x2_bernstein':a_lower,
        'negative_block_determinant_div_x2_bernstein':determinant_lower,
        'characteristic_polynomial_factorization_verified':True,
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'floating_point_used':False,
        'lean_kernel_verification':False,
    }
    (OUT/'hessian_bounds_exact.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k not in ['integer_coefficient_matrices','positive_rational_pivots']},indent=2))

if __name__=='__main__':main()
