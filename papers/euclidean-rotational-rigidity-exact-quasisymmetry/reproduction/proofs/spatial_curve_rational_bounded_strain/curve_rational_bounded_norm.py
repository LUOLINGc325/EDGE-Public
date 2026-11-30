"""Check the constant strain-norm reduction directly in the original D row."""
from flint import fmpq_mpoly_ctx
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
def go():
    R=fmpq_mpoly_ctx.get(("L","M","w","z","iz","v","v1","J","A","m","k1","h12","h30"))
    L,M,w,z,iz,v,v1,J,A,m,k,h,h30=R.gens()
    zero=R.constant(0)
    jet=[L,-v*M,-v1*M-v*v*L,zero,zero,zero]
    prof={"A":A,"m":m,"k1":k,"h12":h,"h30":h30}
    imgs=[w,*jet,*(prof.get(n,zero) for n in names[9:torsion_index]),M,v*L,v1*L-v*v*M,zero]
    D=zero
    for mon,c in physical_strain_rows()[0].to_dict().items():
        assert (mon[0]-mon[1])%2==0
        jj=(mon[0]-mon[1])//2
        term=c*(z if jj>=0 else iz)**abs(jj)
        for x,e in zip(imgs,mon[2:]):
            if e:term*=x**int(e)
        D+=term
    H=h-A*k+2*A*m
    C=4*A*A*m-2*A*A*k-4*A*h+5*A-6*h30
    a=(2*H-4)*w*w+3*w*L+v*M+C
    b=8*w*L*(J-m*m)-4*A*(J-m*m)+(4*m-k)+(18-8*H)*M
    c=-16*m*J+8*(3*J-m*m)*M+8*v*J+2*H-4
    assert not((D-(iz*a+b+z*c-16*z*z*J))%(L*L+M*M-J))
    print("All four Laurent bands of raw D agree.")
if __name__=='__main__':go()
