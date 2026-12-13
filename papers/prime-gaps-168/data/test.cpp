// g++ -O3 -std=c++17 -fno-fast-math -ffp-contract=off test.cpp -o helmert
#include <cassert>
#include <cmath>
#include <cfloat>
#include <cfenv>
#include <cstdio>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <ctime>
#include <fpu_control.h>
#ifdef __FAST_MATH__
#error Strict floating point required
#endif
#ifdef NDEBUG
#error Assertions required
#endif
using R=long double;
struct Z {
    R r,i;
    Z operator+(Z y)const{return {r+y.r,i+y.i};}
    Z operator-(Z y)const{return {r-y.r,i-y.i};}
    Z operator*(Z y)const{return {r*y.r-i*y.i,r*y.i+i*y.r};}
    Z operator*(R y)const{return {r*y,i*y};}
    Z conj()const{return {r,-i};}
    R s()const{return r*r+i*i;}
};
constexpr int L=32768,B=L,C=15000,F=5;
Z a[L],tw[L],co[F][L],X[F][B],Y[F][B],tmp[B],K[F][F][L];
R G[F][C],beta[L],mag[L];
Z q[C],w[C],cost[L];
int rev[L];
void fft(Z *p,int n,int sg) {
    int s=0;
    for(int j=0;j<n;j++)if(j<(rev[j]>>s))std::swap(p[j],p[rev[j]>>s]);
    for(int m=1;m<n;m*=2)for(int k=0;k<n;k+=2*m) {
        for(int j=0;j<m;j++) {
            Z x=p[k+j],h=tw[j*(L/(2*m))];
            if(sg<0)h=h.conj();
            Z y=h*p[k+j+m];
            p[k+j]=x+y;p[k+j+m]=x-y;
        }
    }
}
template<typename T> T pairsum(T*p,int n) {
    while(n>1){
        int k=0;
        for(int j=0;j<n;j+=2)p[k++]=j+1==n?p[j]:p[j]+p[j+1];
        n=k;
    }
    return p[0];
}
R bnorm;
void check_arithmetic(){
    fpu_control_t cw;
    _FPU_GETCW(cw);
    assert((cw & _FPU_EXTENDED) == _FPU_EXTENDED);
    assert(std::fegetround()==FE_TONEAREST);
    assert(!std::fetestexcept(FE_OVERFLOW|FE_UNDERFLOW|FE_INVALID|FE_DIVBYZERO));
}
void init(int t) {
    static_assert(LDBL_MANT_DIG==64 && LDBL_MIN_EXP<=-16000);
    assert(std::fegetround()==FE_TONEAREST);
    std::ifstream f("test.dat");
    for(int i=0;i<L;i++){
        f>>tw[i].r>>tw[i].i;
        rev[i]=rev[i/2]/2+(i%2)*(L/2);
    }
    for(auto&A:G)for(R&j:A)f>>j;
    for(int r=0;r<L/2;r++)for(auto&v:co)f>>v[r].r;
    assert(f);
    std::ifstream u("test-"+std::to_string(t)+".dat");
    for(auto&j:q)u>>j.r>>j.i;
    for(auto&j:w)u>>j.r>>j.i;
    assert(u);
    for(int h=0;h<F;h++){
        fft(co[h],L,-1);
        for(int i=0;i<L;i++){
            co[h][i]=co[h][i]*(1.L/L);
            beta[i]+=std::sqrt(co[h][i].s())*(h?37:1);
        }
        for(int j=0;j<C;j++)X[h][j]=w[j]*G[h][j];
        fft(X[h],B,-1);
    }
    for(auto b:beta)bnorm+=b*b;
    assert(bnorm<226);
    check_arithmetic();
}
void entry(int d,int h,int k) {
    for(int j=0;j<C;j++)a[j]=tw[(d*j)&(L-1)]*(q[j]*G[h][j]*G[k][j]);
    Z diag=pairsum(a,C);
    for(int j=0;j<B;j++)tmp[j]=X[h][j]*Y[k][j];
    fft(tmp,B,1);
    auto out=K[h][k];
    for(int j=0;j<C;j++)out[j]=tmp[j]*(1.L/B);
    if(k!=h) {
        for(int j=0;j<B;j++)tmp[j]=X[k][j]*Y[h][j];
        fft(tmp,B,1);
    }
    for(int j=1;j<C;j++)out[L-j]=(tmp[j]*(1.L/B))*tw[(j*d)&(L-1)];
    std::fill(out+C,out+L-C+1,Z{0,0});
    out[0]=out[0]+diag;
    fft(out,L,1);
}
Z get(int d,int h,int k,int l){
    return h<=k?K[h][k][l]:K[k][h][(d-l)&(L-1)];
}
int main(int argc,char**argv) {
    assert(argc==3);int t=std::stoi(argv[1]);
    assert(t>=-2 && t<=20);
    assert(!std::feclearexcept(FE_ALL_EXCEPT));
    check_arithmetic();
    init(t);
    int side=std::stoi(argv[2]);assert(side==1 || side==-1);
    Z sums[180];R weights[180],sumabs[180],mx=0;
    for(int p=0;p<1250;p++){
        int d=side*p;
        int stop=p>=180?1:F;
        for(int h=0;h<stop;h++){
            std::fill(Y[h],Y[h]+B,Z{0,0});
            for(int j=0;j<C;j++)Y[h][(-j)&(B-1)]=tw[(d*j)&(L-1)]*G[h][j];
            fft(Y[h],B,-1);
        }
        for(int h=0;h<stop;h++)for(int k=h;k<stop;k++)entry(d,h,k);
        if(p>=180){
            for(int i=0;i<L;i++)mx=std::max(mx,K[0][0][i].s());
            continue;
        }
        for(int i=0;i<L;i++) {
            int m=(i-d)&(L-1);
            Z z=K[0][0][i],v{},u{},x{};
            assert(z.s()<1.00000001L);
            for(int h=1;h<F;h++){
                v=v+get(d,h,0,i)*co[h][i];
                u=u+get(d,0,h,i)*co[h][m].conj();
                for(int k=1;k<F;k++)x=x+get(d,h,k,i)*co[h][i]*co[k][m].conj();
            }
            Z y=z*z;
            for(int b=0;b<4;b++)y=y*y;
            Z P=co[0][i],Q=co[0][m].conj();
            Z value=(P*Q*z*z+(v*Q+u*P+x)*z*37+(v*u)*(37*36))*(y*z*z*z);
            cost[i]=value;
            R A=z.s()+1e-10L,W=A;
            for(int b=0;b<4;b++)W=W*W;
            mag[i]=W*A;
            a[i]={mag[i]*beta[i]*beta[m],0};
        }
        sums[p]=pairsum(cost,L)*(d?2:1);
        weights[p]=pairsum(a,L).r*(d?2:1);
        sumabs[p]=pairsum(mag,L)*(d?2:1);
        if(d%60==0)std::cerr<<t<<" "<<d<<" "<<double(std::clock())/CLOCKS_PER_SEC<<"\n";
    }
    assert(mx<.39L*.39L);
    assert(!(std::fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO|FE_UNDERFLOW)));
    Z res=pairsum(sums,180);
    std::cout<<t<<" "<<std::setprecision(21)<<res.r<<" "<<res.i<<" "<<pairsum(weights,180)<<" "<<mx<<" "<<bnorm<<" "<<pairsum(sumabs,180)<<"\n";
    check_arithmetic();
    assert(std::cout);
}
