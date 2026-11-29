"""Exact reproduction certificates. Run from the case directory:
python code/verify_exact.py --output results/exact_checks.json
No network or external data. Algebraic checks support, not replace, the proofs.
"""
import itertools
import json
from fractions import Fraction
import sympy as sp

def identity():
    x,y,z,s,rho,c,P,Q,R,T = sp.symbols("x y z s rho c P Q R T", real=True)
    B=x*y+x*z+y*z-P-Q-R
    C=x*y*z-x*R-y*Q-z*P-T
    H=sp.expand((x+y+z)*B-C)
    expected=(x+y)*(x+z)*(y+z)-P*(x+y)-Q*(x+z)-R*(y+z)+T
    assert sp.expand(H-expected)==0
    grad=[sp.diff(H,v) for v in (x,y,z)]
    assert sp.expand(sum(grad)-2*((x+y+z)**2+B))==0
    Hess=sp.hessian(H,(x,y,z))/2
    target=sp.Matrix([[y+z,x+y+z,x+y+z],
                      [x+y+z,x+z,x+y+z],
                      [x+y+z,x+y+z,x+y]])
    assert Hess==target
    # Parameterize H=0 and gradient=(rho*c,0,-c) without normalization.
    zval=s-x-y
    sums=[s*s-x*x-rho*c, s*s-y*y, s*s-zval*zval+c]
    pval=(sums[0]+sums[1]-sums[2])/2
    qval=(sums[0]+sums[2]-sums[1])/2
    rval=(sums[1]+sums[2]-sums[0])/2
    tval=pval*(x+y)+qval*(x+zval)+rval*(y+zval)-(x+y)*(x+zval)*(y+zval)
    subs={z:zval,P:pval,Q:qval,R:rval,T:tval}
    assert sp.factor(H.subs(subs))==0
    assert sp.factor(grad[0].subs(subs)-rho*c)==0
    assert sp.factor(grad[1].subs(subs))==0
    assert sp.factor(grad[2].subs(subs)+c)==0
    assert sp.factor(B.subs(subs)-((rho-1)*c/2-s*s))==0
    K=(s-y)*((rho+1)**2*s-x-rho**2*zval)-(rho+1)**2*s*s
    Delta=tval*tval-4*pval*qval*rval
    residual=sp.factor(Delta+c*c*K+c**3*(rho-1)*(rho+1)**2/2)
    assert residual==0
    return {"cycle_hessian_identity_residual":str(residual),
            "normalization_used":False, "sign_assumptions_on_diagonal_used":False}

def cubic_data(matrix):
    lam=sp.symbols("lam")
    coeff=matrix.charpoly(lam).all_coeffs()
    assert coeff[0]==1 and len(coeff)==4
    a,b,c=coeff[1:]
    h=sp.factor(a*b-c)
    return a,b,c,h

def fixed_q_counterexample():
    rat=sp.Rational
    J=sp.Matrix([[-rat(499,1000),1,-rat(16,81)],
                 [4,-rat(999,1000),1],
                 [-rat(81,4),-10,-rat(999,1000)]])
    base=cubic_data(J)
    assert all(v>0 for v in base)
    assert base[-1]==rat(1323889919,10125000000)
    corners=[]
    for d in itertools.product([rat(1,1000),rat(1001,1000)],repeat=3):
        vals=cubic_data(J-sp.diag(*d))
        assert all(v>0 for v in vals)
        corners.append({"d":[str(v) for v in d],
                        "coefficients_and_hurwitz":[str(v) for v in vals]})
    interior=(rat(501,1000),rat(2,1000),rat(2,1000))
    vals=cubic_data(J-sp.diag(*interior))
    assert all(v>0 for v in vals[:3]) and vals[3]<0
    assert vals[3]==-rat(12990594919,40500000000)
    assert min(sp.Rational(c["coefficients_and_hurwitz"][-1]) for c in corners)==rat(49,324)
    return {"J":[[str(v) for v in row] for row in J.tolist()],
            "base":[str(v) for v in base],
            "corner_count":len(corners),"corners":corners,
            "interior_d":[str(v) for v in interior],
            "interior_coefficients_and_hurwitz":[str(v) for v in vals]}

def separation_family():
    L, R, q, x, t = sp.symbols('L R q x t', real=True)
    J=sp.Matrix([[1,-L,5*L],[L,1,0],[-1,0,-L]])
    base=cubic_data(J)
    assert tuple(map(sp.factor,base)) == (
        L-2,L**2+3*L+1,L*(L-2)*(L+2),(L-2)*(L+1))
    z1,z2,z3=sp.symbols('z1 z2 z3', real=True)
    C=(L+z3)*((z1-1)*(z2-1)+L**2)+5*L*(z2-1)
    assert sp.expand((sp.diag(z1,z2,z3)-J).det()-C)==0
    F=(L**2-4)/t+L**2/(1-t)+5/(L+t)
    assert sp.factor(C.subs({z1:F*t,z2:t,z3:t}))==0
    assert sp.factor(F.subs(t,sp.Rational(1,2))-(4*L**2-8+5/(L+sp.Rational(1,2))))==0
    assert sp.factor(sp.diff(F,t,2)-(
        2*(L**2-4)/t**3+2*L**2/(1-t)**3+10/(L+t)**3))==0
    # Five competing directions: compare the independently displayed table.
    rows=[
      ((1,R,1),R*(2*L**2-4*L+3)+2*L**2+2*L+7,
       (R+1)*((L-1)*R+3*L-7),2*(R+1)**2),
      ((R,1,1),R*(2*L**2+L+3)+2*L**2-3*L+7,
       (R+1)*((L-1)*R+3*L-7),2*(R+1)**2),
      ((1,R,R),R*(2*L**2-3*L+7)+2*L**2+L+3,
       (R+1)*((3*L-7)*R+L-1),2*R*(R+1)**2),
      ((R,1,R),R*(2*L**2+2*L+7)+2*L**2-4*L+3,
       (R+1)*((3*L-7)*R+L-1),2*R*(R+1)**2),
      ((R,R,1),R*(4*L**2-3*L+6)+L+4,
       2*(R+1)*((2*L-3)*R-1),2*R*(R+1)**2)]
    table=[]
    ell,rho=sp.symbols('ell rho',nonnegative=True)
    for d,h1,h2,h3 in rows:
        h=cubic_data(J-q*sp.diag(*d))[-1]
        expected=(L-2)*(L+1)+h1*q+h2*q*q+h3*q**3
        assert sp.expand(h-expected)==0
        certificates=[]
        # Translate L>=3,R>=1 to nonnegative variables. Every coefficient
        # in each translated h_i is nonnegative and its constant is positive.
        for hi in [(L-2)*(L+1),h1,h2,h3]:
            poly=sp.Poly(sp.expand(hi.subs({L:ell+3,R:rho+1})),ell,rho)
            assert all(c>=0 for c in poly.coeffs())
            assert poly.eval({ell:0,rho:0})>0
            certificates.append(str(poly.as_expr()))
        table.append({'direction':[str(a) for a in d],
                      'coefficients':[str(a) for a in [(L-2)*(L+1),h1,h2,h3]],
                      'nonnegative_translation_L_3_R_1':certificates})
    s,B,Cwave,H=cubic_data(J-q*sp.diag(1,1,R))
    X=(L-1+(R+1)*q)/L
    assert sp.factor(H-L**2*(5*X-2*(1-q)*(X**2+1)))==0
    witness=[sp.factor(a.subs({q:sp.Rational(1,2),R:8*L})) for a in (s,B,Cwave,H)]
    expected_witness=[L**2+sp.Rational(1,4),
                      5*L*(2*L-1)*(2*L+1)/4,
                      -L**2+sp.Rational(5,2)*L-sp.Rational(1,4)]
    assert all(sp.expand(a-b)==0 for a,b in zip(witness[1:],expected_witness))
    D=2*x*x-5*x+2
    a=2*(x*x+1)*(x-1)/D
    b=5*x/D
    P=2*x**4-10*x**3+9*x*x-3
    assert sp.factor(sp.diff(a,x)-2*P/D**2)==0
    assert sp.factor(sp.diff(b,x)+10*(x*x-1)/D**2)==0
    Rofx=L*a+b
    qofx=D/(2*(x*x+1))
    assert sp.factor(H.subs({R:Rofx,q:qofx}))==0
    assert sp.factor(X.subs({R:Rofx,q:qofx})-x)==0
    assert sp.factor(sp.diff(P,x)-2*x*(4*x-3)*(x-3))==0
    # Exact mass-action realization, assembled from stoichiometry.
    u1,u2,u3=sp.symbols('u1 u2 u3')
    Uvec=sp.Matrix([u1,u2,u3])
    channels=[([1,0,0],u1**2),([-1,0,0],L*u1*u2),
              ([1,0,0],5*L*u1*u3),([-1,0,0],(1+4*L)*u1),
              ([0,1,0],L*u1*u2),([0,1,0],u2**2),
              ([0,-1,0],(L+1)*u2),([0,0,-1],u1*u3),
              ([0,0,-1],L*u3**2),([0,0,1],(L+1)*u3)]
    f=sum((sp.Matrix(v)*rate for v,rate in channels),sp.zeros(3,1))
    direct=sp.diag(u1,u2,u3)*J*(Uvec-sp.ones(3,1))
    assert (f-direct).applyfunc(sp.expand)==sp.zeros(3,1)
    atone={u1:1,u2:1,u3:1}
    assert f.subs(atone)==sp.zeros(3,1)
    assert f.jacobian(Uvec).subs(atone)==J
    return {'base_cubic':[str(a) for a in base],
            'stationary_determinant':str(C),'stationary_objective':str(F),
            'binary_hurwitz_table':table,
            'wave_witness_q_half_R_8L':[str(a) for a in witness],
            'wave_objective':str(Rofx),'wave_critical_q':str(qofx),
            'constant_polynomial':str(P),'reaction_channel_count':len(channels),
            'mass_action_jacobian_exact':True}

if __name__=='__main__':
    import argparse
    import platform
    from pathlib import Path
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result={'kind':'exact_algebraic_reproduction_not_Lean',
            'python':platform.python_version(),'sympy':sp.__version__,
            'identity':identity(),'fixed_q_counterexample':fixed_q_counterexample(),
            'separation_family':separation_family(),'all_assertions_passed':True}
    payload=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(payload,encoding='utf-8')
        print(json.dumps({'output':str(args.output),'all_assertions_passed':True}))
    else:
        print(payload,end='')

