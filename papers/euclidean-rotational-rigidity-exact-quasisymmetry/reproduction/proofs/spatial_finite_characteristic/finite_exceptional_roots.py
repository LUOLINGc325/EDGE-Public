"""Factor the n=0 and h=0 specialized mixed exceptional jet ideals."""
from finite_mixed_face import *
def check():
    Q=[ctx.from_dict({m:fmpq(c) for m,c in ast.literal_eval(Path(f'mixed-q{j}.dat').read_text())}) for j in range(4,9)]
    for tag,h0,n in [('N',Z,O),('H',O,Z)]:
        source='ring R=(0,i),(d,b),lp;minpoly=i2+1;option(redSB);ideal Q='+','.join(str(q.compose(h0,n,d,b,i)) for q in Q)+';ideal G=std(Q);G;'
        if tag=='N':
            source+='reduce(d2-4i,G);reduce(b-2i,G);reduce(G,std(d2-4i,b-2i));'
        else:
            source+='reduce(b2*(b-1/512)^3*(b-1/1024),G);reduce(d,std(G,b));reduce(d-i/16,std(G,512b-1));reduce(d-i/32,std(G,1024b-1));'
        ans=sg(source+'quit;');print(tag,ans,flush=True)
        if tag=='N':assert [x for x in ans.splitlines() if x.strip()=='0']==['0','0'] and 'ERR' not in ans and '?' not in ans
        else:assert [x for x in ans.splitlines() if x.strip()=='0']==['0']*4 and 'ERR' not in ans and '?' not in ans
if __name__=='__main__':check()
