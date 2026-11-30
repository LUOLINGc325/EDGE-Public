"""All physical exceptional branches at alpha=0 endpoint x=2, through its two positive resonances."""
from finite_mixed_face import cv,inv,jets,ctx,h as aa,n0 as bb,d as nn,b as cc,i as ii,Z,O,red,sg,sp,Path
from finite_Hzero_cubic import R,x,k,u,v,r,eliminate
from flint import fmpq
import os
def parts(poly):
    d=[{},{}]
    for m,c in poly.to_dict().items():
        a,b,h=map(int,m[6:9]);p=int(m[0]-m[1])
        if 3*a+4*b+2*h!=2*p:continue
        assert not a%2 and not m[2] and not any(m[13:])
        ex=h+a//2;er=b+a//2;ph=int(m[9])+er+ex
        key=tuple(map(int,(ex,*m[3:6],er)));d[ph%2][key]=d[ph%2].get(key,0)+c*(-16)**ex*(-1)**(ph//2)
    return [R.from_dict(t) for t in d]
def main():
    raw=[];origin=(2,-2,4,0,0)
    for (a,b),ph in zip(eliminate(),(1,0,1)):
        n=parts(a)[ph];d=parts(b)[ph if len(b)>1 else 0]
        def pack(z):return [(tuple((j,int(e)) for j,e in enumerate(m) if e),O*c) for m,c in z.to_dict().items()]
        raw.append((pack(n),pack(d)))
    J=sp.Matrix([[0,-2,-2,0,4],[0,0,0,1,0],[-2,0,0,-1,-4],[0,-4,0,4,-32],[0,0,0,0,6]])
    st=[[O*t] for t in origin];obs=[];free=iter((aa,bb,nn,cc));N=int(os.getenv('HEND_N','10'))
    for j in range(1,N+1):
        for z in st:z.append(Z)
        xx,kk,uu,vv,rr=st
        def sumarr(*ys):return [sum(t,Z) for t in zip(*ys)]
        core=sumarr([2*O]+[Z]*j,[2*t for t in rr],[-t for t in kk],[-t for t in uu]);du=sumarr(uu,[-t for t in kk])
        val=jets(j,st,raw);src=[cv(xx,core,j)[j],vv[j],val(0),val(1),cv(rr,du,j)[j]]
        M=2*j*sp.eye(5)-J;cols=list(M.rref()[1]);rows=list(M.T.rref()[1]);missing=[q for q in range(5) if q not in cols]
        for q in missing:st[q][j]=next(free)
        sub=M.extract(rows,cols).inv();sol=[src[m]-sum((fmpq(str(M[m,q]))*st[q][j] for q in missing),Z) for m in rows]
        for q,ar in zip(cols,sub.tolist()):
            st[q][j]=sum((fmpq(str(w))*z for w,z in zip(ar,sol)),Z)
        for q in range(5):
            yy=src[q]-sum((fmpq(str(M[q,b]))*st[b][j] for b in range(5)),Z)
            if yy:obs.append(yy)
        o=jets(j,st,raw)(2)
        if o:obs.append(o)
        if j<=3:print('jet',j,[str(z[j]) for z in st],flush=True)
        print('constraint',j,len(o),len(obs),flush=True)
    source='ring R=0,(h,n,d,b),dp;option(redSB);ideal I='+','.join(str(q) for q in obs)+';ideal G=std(I);G;ideal H=radical(G);H=std(H);H;quit;'
    source=source.replace('ideal H=radical(G)','LIB "primdec.lib";ideal H=radical(G)')
    Path('hend-frob.sing').write_text(source);ans=sg(source);assert 'G[1]=12h+5n' in ans and 'G[4]=n3' in ans and 'H[1]=n' in ans and 'H[2]=h' in ans,ans;print(ans,flush=True)
if __name__=='__main__':main()
