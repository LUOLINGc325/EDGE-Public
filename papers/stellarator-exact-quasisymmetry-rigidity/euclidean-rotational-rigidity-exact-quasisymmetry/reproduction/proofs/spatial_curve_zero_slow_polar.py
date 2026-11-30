"""Every slow divergent-shear zero requires K=0, with no rational-slope exclusion."""
from fractions import Fraction as F
from spatial_curve_zero_norm import sources,shear_chart,finite_limits,specialize,a,b,c,alpha,gamma,one,profile
from spatial_curve_infinity import iZ
import spatial_curve_polar_faces as p

def run():
    D,_,F2,_=sources();hs=profile[6]-profile[0]*profile[2]+2*profile[0]*profile[1]
    cone=((-4,1),[(-2,0),(-2,1)],[(-1,0),(-2,1)])
    assert shear_chart(D,cone)==-iZ*(alpha-2*hs+2)
    assert shear_chart(F2,cone)==-iZ*a*(2*alpha**2-alpha*gamma-5*alpha-gamma**2-4*hs+10)
    face=((0,F(1,4)),[(0,0),(0,F(1,2))],[])
    dv,fv=[specialize(finite_limits(row,face),A=-b*b) for row in (D,F2)]
    assert fv/(2*a)-dv==(2*gamma**2-2*gamma-4)*c*c+(gamma+6)*b*c-2*b*b
    strong=p.rows('strong');weak=p.rows('weak')
    def test(mode,x,slot,deg=None):
        row=strong if mode=='strong' else weak
        return p.residue(mode,row,x,slot,deg)
    S=p.u**2*p.L[0]**2+p.M[0]**2
    a1=test('strong',lambda v:v%p.y**6,8)
    assert a1==-393216*p.K*p.y**5*p.u**4*p.M[0]**2*S
    assert not test('strong',lambda v:v%p.u**4,8)
    a2=test('strong',lambda v:v%p.y**6,4)
    assert a2==24576*p.K*p.y**5*p.u**6*p.L[0]*S
    a3=test('weak',lambda v:v%p.y**6,4,2)
    assert a3==-393216*p.K*p.y**5*p.u**5*p.L[0]**4
    assert not test('weak',lambda v:v%p.u**5,4,2)
    print('All three full Newton strips, the weak M cone and the finite-shear discriminant agree.')
if __name__=='__main__':run()
