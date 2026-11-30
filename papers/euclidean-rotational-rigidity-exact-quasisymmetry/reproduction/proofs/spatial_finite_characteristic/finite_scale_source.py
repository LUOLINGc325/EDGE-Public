"""First slow variation of algebraic scales on both limiting mixed sheets."""
from finite_mixed_W import *
import sympy as S
def getw():
    raw=eliminate();nprof=len(profile_names);wk=(1,)+(0,)*nprof;blank=(0,)*(nprof+1);sf=[]
    for j,((n,den),ph) in enumerate(zip(raw,(1,0,1))):
        vals=part(n,1).get(wk,(R.constant(0),R.constant(0)));b=vals[1-ph];z=evaluate(b)*(-1 if ph==1 else 1)
        if j<2:z/=evaluate(part(den,0)[blank][ph])
        sf.append(z)
    J,c=setup();qw=2*X/X.der(1);force=[q-z.der(1)*qw for z,q in zip((K,Y,V),(F(),sf[0],sf[1]))];basis,piv=gauss([c[:3]+[sf[2]]])
    for i0 in range(2):
        arr=basis[-1];N=[adv(arr[j],0)+sum((arr[k]*J[k][j] for k in range(3)),F()) for j in range(3)];N.append(adv(arr[3],0)-K*arr[3]+sum((z*w for z,w in zip(arr[:3],force)),F()));basis,piv=gauss([*basis,N])
    sol=[F() for _ in range(3)]
    for j,row in zip(piv[::-1],basis[::-1]):sol[j]=-row[3]-sum((z*w for z,w in zip(row[:3],sol)),F())
    return sol
a=S.Symbol('r')
def limit(f,end):
    if not f:return S.Integer(0)
    def proj(poly):
        raw=poly.to_dict();p=(min if end=='near' else max)(t[1] for t in raw)
        return p,sum(S.Rational(str(c))*a**int(m[0]) for m,c in raw.items() if m[1]==p)
    n,p=proj(f.n);d,q=proj(f.d)
    if (n>d if end=='near' else n<d):return 0
    assert n==d,(n,d);return S.factor(p/q)
def main():
    J,c,f=solve1();fw=getw();T=rr*(rr+2);D=pp**2-2*pp+2*T
    for end,L3 in [('near',T*T/D),('far',(pp**2/D)**3)]:
        for name,h in zip(('m','k1','iw'),[*f,fw]):
            r1=rr*(h[1]-h[0]);x1=X*(-h[0]-h[1]+(2 if name=='iw' else 0));p1=(x1-X.der(0)*r1)/X.der(1);al=-h[0]-(L3.der(0)*r1+L3.der(1)*p1)/(3*L3)
            # Auxiliary drift of b=beta or 1/beta, including its explicit source.
            bt=p1 if end=='near' else -p1/pp**2
            expected={'near':{'m':(-10*(a+1)/3,0),'k1':(2*(a+1)/3,0),'iw':(-S.Rational(3,5),12*a*(a+2)/5)},'far':{'m':(0,0),'k1':(0,0),'iw':(-S.Rational(4,3),S.Rational(1,3))}}[end][name]
            assert S.cancel(limit(al,end)-expected[0])==0 and S.cancel(limit(bt,end)-expected[1])==0
            print(end,name,'scale',limit(al,end),'b-source',limit(bt,end),flush=True)
if __name__=='__main__':main()
