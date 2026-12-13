import sympy as s
import json
from pathlib import Path
R=s.Rational
m=R(60);t=R(1,64);g=R(10);h=R(30);c=R(10);k=R(1,10)
K=s.Matrix([[h,-k,-k],[-k,c,0],[-k,0,c]])
M=s.diag(m,t,t)

def calculate(z):
 d=g-sum(z);D=s.diag(d,*z)
 A=s.BlockMatrix([[s.zeros(3),s.eye(3)],[-M.inv()*K,-M.inv()*D]]).as_explicit()
 Q=s.zeros(6);Q[4,4]=Q[5,5]=1/t**2
 pairs=[(i,j) for i in range(6) for j in range(i,6)]
 vs=s.symbols('p:'+str(len(pairs)));P=s.zeros(6)
 for v,(i,j) in zip(vs,pairs):P[i,j]=P[j,i]=v
 E=A*P+P*A.T+Q
 eq=[E[i,j] for i,j in pairs]
 mat,b=s.linear_eq_to_matrix(eq,vs)
 vals=mat.inv()*b
 P=P.subs(dict(zip(vs,vals)))
 assert A*P+P*A.T+Q==s.zeros(6)
 return P[3,3],P
v1,p1=calculate([R(1,10),R(87,10)])
v2,p2=calculate([R(22,5),R(22,5)])
assert v1<v2
r={'model':{'m':str(m),'t':str(t),'g':str(g),'h':str(h),'c':str(c),'k':str(k)},'asymmetric':{'z':['1/10','87/10'],'voltage_variance':str(v1),'covariance':[[str(p1[i,j]) for j in range(6)] for i in range(6)]},'symmetric':{'z':['22/5','22/5'],'voltage_variance':str(v2),'covariance':[[str(p2[i,j]) for j in range(6)] for i in range(6)]},'strict_gap':str(v2-v1),'ratio':str(v1/v2),'scope':'exact finite rational counterexample to fixed-hidden-total conductance symmetrization, not a global-allocation counterexample'}
Path(__file__).with_name('symmetrization_counterexample.json').write_text(json.dumps(r,indent=2)+'\n')
print({k:float(v) for k,v in [('asymmetric',v1),('symmetric',v2),('ratio',v1/v2)]})
print('positive exact gap:',v2-v1)
