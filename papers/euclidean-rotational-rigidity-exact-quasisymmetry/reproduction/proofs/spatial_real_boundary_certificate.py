"""Exact polynomial checks at the two real boundaries of the homogeneous strain projection."""
from itertools import permutations
from flint import fmpq, fmpq_mpoly_ctx
from spatial_homogeneous_certificate import build_system, l, m, o, r, ring, specialize, w, y, z, zero

def by_weight(poly, weights):
    def degree(k):
        return sum(k[i]*n for i,n in enumerate(weights))
    d=poly.to_dict()
    top=max(degree(k) for k in d)
    return int(top), ring.from_dict({k:v for k,v in d.items() if degree(k)==top})

def verify_weights(rows):
    w1=(0,0,1,0,1,1,2)
    w2=(0,0,1,0,3,4,6)
    w3=(0,0,0,0,3,4,6)
    rest=rows[0]-y*y-4*r**4
    assert rest.degrees()[4]<=3 and rest.degrees()[6]==0
    assert [by_weight(rows[0],t)[0] for t in (w1,w2,w3)]==[4,12,12]
    assert by_weight(rows[1],w1)[0]==5
    assert [by_weight(rows[1],t) for t in (w2,w3)]==[(17,l*o**4),(16,l*o**4)]
    assert by_weight(rows[0],w3)[1]==y*y+4*r**4+(m-2*z)*o**3
    assert by_weight(rows[2],w3)==(20,-m*o**5)

def det(matrix,unit):
    total=unit*0
    for p in permutations(range(len(matrix))):
        sign=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        term=unit*sign
        for row,col in enumerate(p):
            term*=matrix[row][col]
        total+=term
    return total

def verify_unbounded_slope(rows):
    """Isolate both complex projective limit points and verify their transverse derivatives."""
    aux=fmpq_mpoly_ctx.get(('x','b','v','D'))
    x,b,v,D=aux.gens()
    def even_section(poly):
        source=specialize(poly,{'Z':zero,'W':zero,'L':ring.constant(1),'M':zero})
        out=aux.constant(0)
        for k,a in source.to_dict().items():
            n,t=int(k[5]),int(k[6])
            assert n%2==t%2
            out+=a*x**int(k[4])*b**(n//2)*v**(t%2)*D**(t//2)
        return out
    equations=[even_section(row) for row in rows[:4]]
    assert equations[0].derivative(3)==1
    D0=D-equations[0]
    assert D0==8-22*x+x**3-4*x**4+(fmpq(9,4)-x)*b
    E=[q.compose(x,b,v,D0) for q in equations[1:]]
    A=E[0].derivative(2)
    assert A==-23-16*x
    B=A*v-E[0]
    assert B.degrees()[2]==0
    residuals=[]
    for q in E[1:]:
        assert q.degrees()[2]<=1
        residuals.append(q.compose(x,b,aux.constant(0),D)*A+q.derivative(2)*B)
    residuals.append(b*D0*A**2-B**2)
    projected=[]
    for i,j,tp in ((0,1,2),(0,2,4),(1,2,4)):
        res=residuals[i].resultant(residuals[j],1)
        reduced=res/(A**tp)
        assert reduced%A
        projected.append(reduced)
    assert [a.degrees()[0] for a in projected]==[18,19,23]
    assert projected[0].gcd(projected[1]).gcd(projected[2])==x
    at_zero=[q.compose(aux.constant(0),b,v,D) for q in residuals]
    assert at_zero[0].gcd(at_zero[1]).gcd(at_zero[2])==b-2
    assert B.compose(aux.constant(0),aux.constant(2),v,D)==115
    assert D0.compose(aux.constant(0),aux.constant(2),v,D)==fmpq(25,2)
    exceptional=B.compose(aux.constant(fmpq(-23,16)),b,v,D)
    expected=-65536*b*b-3334656*b-34582049
    assert exceptional*expected.leading_coefficient()==expected*exceptional.leading_coefficient()
    point_x=aux.constant(fmpq(-23,16))
    second=E[1].compose(point_x,b,v,D)
    square=v*v-b*D0.compose(point_x,b,v,D)
    assert exceptional.gcd(second.resultant(square,2))==1
    def point(poly):
        return specialize(poly,{'Z':zero,'W':zero,'M':zero,'L':ring.constant(1),
                         'r':zero,'Y':-5*o/2})%(o*o-2)
    assert all(not point(q) for q in rows[:5])
    jac=[[point(q.derivative(v)) for v in (4,5,6)]+[
         point(q.derivative(0))*z+point(q.derivative(1))*w+point(q.derivative(3))*m]
         for q in [rows[i] for i in (0,1,3,4)]]
    assert det(jac,ring.constant(1))%(o*o-2)==2027520*o*z

def verify_unbounded_angular_derivative(rows):
    """Expand the five weighted equations through the first obstructed power of epsilon."""
    aux=fmpq_mpoly_ctx.get(('eps','lam','mu','r','y','W','b'))
    ep,la,mu,x,y0,W,b=aux.gens()
    targets=[y0*y0+4*x**4-2,la-8*x*(y0*y0+4*x**4),-mu,-la,mu]
    expansion=(ep,aux.constant(0),7*ep**3,-5*b*ep/8+11*W*ep**3/64,
               b-5*W*ep**2/4,W,b)
    leading=[]
    for row,degree,target,i in zip(rows,[12,15,19,23,27],targets,range(5)):
        mapped=aux.constant(0)
        for k,v in row.to_dict().items():
            power=int(degree+k[2]+k[3]-3*k[4]-4*k[5]-6*k[6])
            assert power>=0
            if power<=3:
                mapped+=v*ep**power*W**int(k[1])*la**int(k[2])*mu**int(k[3])*x**int(k[4])*y0**int(k[6])
        term=mapped.compose(aux.constant(0),la,mu,x,y0,W,b)
        assert term==target
        leading.append(term)
        residual=(mapped.compose(*expansion)%(ep**4))%(b*b-2)
        assert residual==(7*ep**3 if i==4 else 0)
    jac=[[q.derivative(v).compose(aux.constant(0),aux.constant(0),aux.constant(0),
                aux.constant(0),b,W,b)%(b*b-2) for v in (1,2,3,4)] for q in leading[:4]]
    determinant=det(jac,aux.constant(1))%(b*b-2)
    assert determinant in (32*b,-32*b)

def verify(rows):
    verify_weights(rows)
    verify_unbounded_slope(rows)
    verify_unbounded_angular_derivative(rows)

if __name__ == "__main__":
    _, constraints = build_system(4)
    verify(constraints)
    print("Both real boundary exclusions verified over the rationals.")
