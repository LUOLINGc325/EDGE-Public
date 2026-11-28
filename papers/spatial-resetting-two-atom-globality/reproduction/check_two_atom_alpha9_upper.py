"""Exact upper certificate via direct piecewise polynomial MFPT integration."""
from fractions import Fraction as F
import json
from pathlib import Path


def main():
    alpha=F(9); x=F(344131,500000); c=F(578353,500000)
    coefficients={2:alpha,4:4-3*alpha,6:F(7,30)*(8*alpha-9)}
    def moment(k,left=F(0),right=F(1)):
        return sum((v*(right**(j+k+1)-left**(j+k+1))/(j+k+1)
                    for j,v in coefficients.items()),F(0))
    assert moment(0)==F(1,2)
    M1=moment(1); M2=moment(2)
    # a(y)=y before x; a(y)=(1+c*x)*y-c*x^2 after x.
    integral_a=moment(1,F(0),x)+(1+c*x)*moment(1,x,F(1))-c*x*x*moment(0,x,F(1))
    # b(y)=y^2/2+(c*x^2/2)*(y-x)_+.
    integral_b=M2/2+c*x*x*moment(1,x,F(1))/2-c*x**3*moment(0,x,F(1))/2
    a1=1+c*x*(1-x); b1=F(1,2)+c*x*x*(1-x)/2
    J=2*integral_b+2*(b1/a1)*integral_a
    L=moment(1,x,F(1))-x*moment(0,x,F(1))
    assert integral_a==M1+c*x*L
    assert integral_b==M2/2+c*x*x*L/2
    lower=F(3990507947,10**10); upper=F(3990507948,10**10)
    assert lower<J<upper
    record={'status':'EXACT_UPPER_CERTIFIED','alpha':str(alpha),'position':str(x),
            'each_atom_strength':str(c),'half_M1':str(M1),'half_M2':str(M2),
            'tail_L':str(L),'a_at_1':str(a1),'b_at_1':str(b1),
            'A_integral_Pa':str(integral_a),'D_integral_Pb':str(integral_b),
            'J_exact':str(J),'strict_upper':str(upper),'strict_upper_gap':str(upper-J),
            'certified_lower':str(lower),'lower_to_witness_gap':str(J-lower),
            'approximate_witness_value':float(J),'not_V_lower_bound':True}
    (Path(__file__).resolve().parents[1]/'results/two_atom_alpha9_upper.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'status':record['status'],'J_approximate':float(J),
                      'strict_upper':str(upper),'exact_upper_gap_positive':upper-J>0},indent=2))


if __name__=='__main__':main()
