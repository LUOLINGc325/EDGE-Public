"""The two necessary resonant identities on the h*n nonzero exceptional chart."""
from finite_mixed_face import *
def run():
    q=[ctx.from_dict({m:fmpq(c) for m,c in ast.literal_eval(Path(f'mixed-q{j}.dat').read_text())}) for j in range(4,9)]
    assert all(red(z.compose(h,n0,d,b,i)-z)==Z for z in q)
    for j,z in enumerate(q,4):
        assert all(m[0]+2*m[1]+m[2]+2*m[3]==j for m in z.to_dict())
    f=[str(red(z.compose(O,n0,d,b,i))) for z in q]
    src='ring R=(0,i),(d,b,n,inv),dp;minpoly=i2+1;option(redSB);ideal I='+','.join(f)+',inv*n-1;ideal G=std(I);reduce(d2-i*d/16-4*i*n,G);reduce(b-2*i*n+i*d/32,G);quit;'
    ans=sg(src);assert [x.strip() for x in ans.splitlines() if x.strip()=='0']==['0','0'],ans
    print('all mixed h*n nonzero finite jets obey the two homogeneous resonant constraints',flush=True)
if __name__=='__main__':run()
