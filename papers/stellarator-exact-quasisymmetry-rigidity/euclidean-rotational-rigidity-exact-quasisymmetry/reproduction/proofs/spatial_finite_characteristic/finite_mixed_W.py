"""Generic first W column, needed for the transport of the second physical normal."""
from finite_mixed_variation import *
import re
from fractions import Fraction
def decode(txt):
    def poly(s):
        if s=='0':return zero
        D={}
        pat=re.compile(r'([+-]?)\s*([^+-]+)')
        for sign,term in pat.findall(s):
            coeff=Fraction(1);p=q=0
            for t in term.strip().split('*'):
                if t.startswith('r'):p=int(t.split('^')[1]) if '^' in t else 1
                elif t.startswith('p'):q=int(t.split('^')[1]) if '^' in t else 1
                else:coeff*=Fraction(t.strip())
            D[p,q]=fmpq(coeff.numerator*(-1 if sign=='-' else 1),coeff.denominator)
        return G.from_dict(D)
    n,d=txt.strip().split(' / ');return F(poly(n),poly(d))
def run():
    J,c=setup();raw=eliminate();nprof=len(profile_names);wk=(1,)+(0,)*nprof;blank=(0,)*(nprof+1);sf=[]
    for j,((n,den),ph) in enumerate(zip(raw,(1,0,1))):
        vals=part(n,1).get(wk,(R.constant(0),R.constant(0)));b=vals[1-ph];s=evaluate(b)*(-1 if ph==1 else 1)
        if j<2:s/=evaluate(part(den,0)[blank][ph])
        sf.append(s)
    qw=2*X/X.der(1);force=[q-zz.der(1)*qw for zz,q in zip((K,Y,V),(F(),sf[0],sf[1]))];S0=sf[2]
    basis,piv=gauss([c[:3]+[S0]])
    for _ in range(2):
        arr=basis[-1];N=[adv(arr[j],0)+sum((arr[k]*J[k][j] for k in range(3)),F()) for j in range(3)];N.append(adv(arr[3],0)-K*arr[3]+sum((z*w for z,w in zip(arr[:3],force)),F()));basis,piv=gauss([*basis,N])
    sol=[F() for _ in range(3)]
    for j,row in zip(piv[::-1],basis[::-1]):sol[j]=-row[3]-sum((z*w for z,w in zip(row[:3],sol)),F())
    RW=[adv(q,0)-K*q-sum((x*g for x,g in zip(row,sol)),F())-y for q,row,y in zip(sol,J,force)];assert all(RW)
    for j,v in enumerate(RW):Path(f'mixed-W-{j}.txt').write_text(str(v))
    for tag in (('h40',) if __import__('os').getenv('FINITE_CRITICAL') else ('h30','h30-h12','h40')):
        vals=[decode(Path(f'mixed-second-{tag}-0-{j}.txt').read_text()) for j in range(3)];w=-vals[0]/RW[0];assert all(not a+b*w for a,b in zip(vals,RW));defect=adv(w,0)-K*w
        Path(f'mixed-lag-{tag}.txt').write_text(str(defect))
        Path(f'mixed-wsol-{tag}.txt').write_text(str(w))
        B=pp.n**2+2*rr.n*(rr.n+2)
        def val(v):
            n,d=v.n,v.d;a=0
            if not n:return None
            while not n%B:n//=B;a+=1
            while not d%B:d//=B;a-=1
            return a
        print(tag,'w',len(w.n),len(w.d),val(w),'defect',len(defect.n),len(defect.d),val(defect),flush=True)
if __name__=='__main__':run()
