from weak_shape import *
def base(ws):
 fs=ext(ws);A,B,C=fs['D0'],fs['D1'],fs['T9']
 L0=[cm(A,i)for i in range(3)];L1=[cm(B,i)for i in range(3)];T=[cm(C,i)for i in range(3)]
 H=sum(((L0[(i+1)%3]*L1[(i+2)%3]-L0[(i+2)%3]*L1[(i+1)%3])*T[i] for i in range(3)),zero)
 E=simplify(A.resultant(B,0));H=simplify(H)
 common=prn(E.gcd(H));P1=simplify(E/common);H1=simplify(H/common)
 small=sorted(P1.factor()[1],key=lambda q:len(q[0]),reverse=True);P1=small[0][0]
 assert all(common%f==0 for f,e in small[1:])
 return fs,common,P1,H1
def go(ws):
 fs,G,P1,H=base(ws);print('shared',outline(G),'first',outline(P1),'second',outline(H),flush=True)
 J=P1.resultant(H,1);print('v-projection',outline(J),flush=True)
 for tag,vv in [('shared',G),('base0',P1),('base1',H),('base2',J)]:save(ws,tag,vv)
if __name__=='__main__':go(sys.argv[1])
