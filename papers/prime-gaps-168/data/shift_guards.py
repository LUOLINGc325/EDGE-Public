"""Physical cells on the two fragment restrictions. Exact affine guards, for three factors and angular labels."""
from linear_guards import q,prove,Reals,If
from z3 import Or
assert __debug__
P,s,n,t,v=Reals('P s n t v')
a=q('.529860')
z=q('.000002')
D=P+q('.0000504')-s
d=D/3+q('.000001')
d3=4*D/3+q('.000001')
T=q('.1301')
c=P+q('.0000004')
base=[P>=a,P<=q('.53788'),s>=q('.499999'),s<=c]
def tests(name,B,terms,pad=z):
    prove(name,base+B,[x>pad for x in terms])
def minimum(*xs):
    u=xs[0]
    for x in xs[1:]:u=If(u<=x,u,x)
    return u
def low():
    w=-minimum(-q('.00000001'),-s+q('.5')-q('.00000002'))/2
    tests('width',[],[q('.25005')+q('3.5')*(P-q('.5'))-q('.25')-7*w-2*d])
    tests('Maynard',[s<=q('.510')],[(4-7*s-d)/3-T])
def triple(center):
    L1=q('.129597')-q('71/26')*(P-q('.53'))
    L2=q('.114992')-q('35/11')*(P-q('.53528'))
    b=q('.419686') if center else q('.300118')+4*(P-q('.5'))
    m=(3*b-1)/2+q('.000003') if center else minimum(L1,L2,q('.129255')-q('903/359')*(P-q('.530')))+q('.000006')
    sigma=minimum(s/2-q('.000003'),(7-11*s-5*m-q('.000032'))/2,7-11*s-7*m-q('.000032'))
    alpha=q('6/7')
    B=[s>=q('.510'),t>=0,t<=m,v<=sigma,v>=sigma-d]
    if center:B+=[P<=q('.529892')]
    tests('kernel, third slot '+str(center),B,[T-m,sigma-q('.2524'),s-sigma-q('.136')+D-alpha*t,
        b-q('.000003')-q('.41950')])
    u,h,k=s-v,s-2*v,1-s-v-t
    terms=[2*t-k-2*h,2*t-v-2*h,t-k-h,2*t-k-h+(k-u)/2]
    terms+=[j+p for j in (t,2*t+(-u+d3-alpha*t)/3) for p in ((v-2*k)/3,(k+u-v)/3)]
    tests('three '+str(center),B,[h,k,u-alpha*t,1-(t+3*s+sigma)/2,1-t-3*s/2]+
        [q('.5')-s+v/4-(2*t+j+p)/12 for j in terms for p in (0,2*t-v)])

def layers():
    R=P+q('.00004')
    bound=minimum(q('.129255')-q('903/359')*(P-q('.530')),q('.129597')-q('71/26')*(P-q('.53')),q('.114992')-q('35/11')*(P-q('.53528')))
    for j,(l,h,value) in enumerate([
        ('.52990','.53132',q('.12592')+q('2.55')*(q('.53132')-R)),
        ('.52990','.53210',q('.12386')+q('2.5')*(q('.53210')-R)),
        ('.53210','.53332',q('.12386')-q('167/61')*(R-q('.53210'))),
        ('.53332','.53532',q('.12052')-q('2.85')*(R-q('.53332')))]):
        tests('two primes '+str(j),[R>=q(l),R<=q(h)],[bound-value])
    tests('guard on full middle',[R<=q('.53210')],[bound-q('.12348')-q('2.65')*(q('.53210')-R)])
def remap():
    # P is the upper label. The physical sum is no larger than w.
    w=If(P<=q('.53160'),-minimum(-q('.529860'),q('.000042')-P),P)
    u=If(P<=q('.529934'),q('.419854'),q('.300118')+4*(P-q('.5')))
    b=If(w<=q('.529892'),q('.419686'),q('.300118')+4*(w-q('.5')))
    def cut(p,g,orig):
        terms=[q('.129597')-q('71/26')*(p-q('.53')),q('.114992')-q('35/11')*(p-q('.53528')),g-q('.000020')]
        if orig:terms.append(q('.129255')-q('903/359')*(p-q('.53')))
        return g+minimum(*terms)-q('.000010')
    prove('support transfer',[P>=q('.529860'),P<=q('.53788')],
          [w>=q('.529860'),w<=P,b<=u,Or(P>q('.529934'),w<=q('.529892')),
           Or(w<=q('.529892'),cut(w,1-2*b,True)>=cut(P,1-2*u,False))])
    i,e=Reals('i e')
    h=q('.000042')
    prove('shift on a grid cell',[i>=q('.25026'),i<=q('.25828'),e>=q('.27158'),e<=q('.27960'),
        P>=q('.529860'),P<=q('.53788'),i+e<=P],
        [If(i<=q('.25512'),i-h,i)+If(e<=q('.27650'),e-h,e)<=w])

if __name__=='__main__':
    low()
    triple(True)
    triple(False)
    layers()
    remap()
