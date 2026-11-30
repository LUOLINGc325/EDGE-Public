from unit_chart import exact,R
from finite_singular import sg
F,C=exact();v,h,k,x,t,y,p,s=R.gens();o=v*0+1;z=0*v;vec=(z,2-2*t,t,x,t,z,p,z);src=[str(w.compose(*vec)).replace('P','p') for w in [F[0],F[1],C]]+['iv*x*t*(t-1)-1'];base='ring R=0,(iv,p,t,x),dp;option(redSB);ideal I='+','.join(src)+';ideal J=std(I);vdim(J);ring S=0,(iv,p,t,x),lp;ideal K=fglm(R,J);K;factorize(K[1]);quit;';ans=sg(base);assert 'K[1]=5*x^4-284*x^3+4868*x^2-30432*x+52224' in ans;print(ans.splitlines()[1])
