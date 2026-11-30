"""Generic-angle at weak curvature for the m=0 branches of the slow-pole norm family."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
from flint import fmpq,fmpq_mpoly_ctx
from fractions import Fraction
from collections import defaultdict
R=fmpq_mpoly_ctx.get(('l','n','W','G','d',*names[9:torsion_index]));l,n,w,g,d,*pp=R.gens();zero=R.constant(0)
P=dict(zip(names[9:torsion_index],pp))
def face(p):
    theta=fmpq(5,2) if p==Fraction(1,4) else 1
    rate=(-theta*n,theta*l,-1-w*w)
    D=lambda f:sum((a*f.derivative(i) for i,a in enumerate(rate)),zero)
    js=[]
    for x in (l,n):
        q=[x]
        for j in range(3):q.append(D(q[-1])+(2*j-fmpq(str(p)))*w*q[-1])
        js.append(q)
    imgs=[P['A'],P['k1']]
    im=list(R.gens());im[5+list(names[9:torsion_index]).index('m')]=zero;im[5+list(names[9:torsion_index]).index('h03')]=zero;im[5+list(names[9:torsion_index]).index('h12')]=12*d+2+P['A']*P['k1'];im[4]=g if p==1 else d
    for idx,q in enumerate(physical_strain_rows()):
        by=defaultdict(lambda:zero)
        for m,c in q.to_dict().items():
            wt=Fraction(int(m[0]-m[1]),2)+int(m[2]);f=c*w**int(m[2])
            for i,grp in enumerate((m[3:7],m[torsion_index:torsion_index+4])):
                for j,ex in enumerate(grp):wt+=(j-p/2)*int(ex);f*=js[i][j]**int(ex)
            for a,ex in zip(pp,m[9:torsion_index]):
                if ex:f*=a**int(ex)
            by[wt]+=f
        top=max(by);pre=by[top].compose(*im)
        if p==1:pre=pre.compose(*im)
        lead=pre%(l*l+n*n-g)
        expect=(zero,2*g*(53*w*w-19),-g*(105*w**4-931*w*w+188)/2) if p==Fraction(1,4) else (zero,16*g*(w*w+1),-8*g*(w*w+1)*(3*w*w-1))
        assert lead==expect[idx]
        print('p',p,'row',idx,'wt',top,'highest',lead.factor() if lead else 0,flush=True)
if __name__=='__main__':
    for p in (Fraction(1,4),Fraction(1)):face(p)
