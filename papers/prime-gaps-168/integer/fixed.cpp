// Run in the reproduction copy after fixed_input.py. GNU C++20 little endian.
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <string>
#include <cstdint>
#include <bit>
#include <cstdlib>
#ifdef NDEBUG
#error Assertions are part of the proof
#endif
using I=__int128_t;
using J=int64_t;
constexpr int L=32768,C=15000,F=5;
constexpr I E=I(1)<<88;
static_assert(std::endian::native==std::endian::little);
constexpr I mask=(I(1)<<44)-1;
// floor(x*y/2^88). Arithmetic right shifts are required.
inline I mul(I x,I y) {
    I a=x>>44,b=x&mask,c=y>>44,d=y&mask;
    return a*c+((a*d+c*b+((b*d)>>44))>>44);
}
inline I rotmul(I x,J y){
    I a=x>>62;
    assert(I(J(a))==a);
    return I(J(a))*y+((I(J(x&((I(1)<<62)-1)))*y)>>62);
}
struct Z {
    I r,i;
    Z operator+(Z b)const{return {r+b.r,i+b.i};}
    Z operator-(Z b)const{return {r-b.r,i-b.i};}
    Z operator*(Z b)const{return {mul(r,b.r)-mul(i,b.i),mul(i,b.r)+mul(r,b.i)};}
    Z scale(I v)const{return {mul(r,v),mul(i,v)};}
    Z times(int v)const{return {r*v,i*v};}
    Z divL()const{return {r>>15,i>>15};}
    Z conj()const{return {r,-i};}
    I norm()const{return mul(r,r)+mul(i,i);}
};
struct T {
    J r,i;
    Z apply(Z b)const{return {rotmul(b.r,r)-rotmul(b.i,i),rotmul(b.i,r)+rotmul(b.r,i)};}
};
static_assert(sizeof(T)==16 && sizeof(Z)==32);
constexpr int at(int j){return unsigned(j)&(L-1);}
T tw[L],table[2][L];
int rev[L];
void fft(Z *a,int s){
    for(int j=0;j<L;j++) if(rev[j]>j)std::swap(a[j],a[rev[j]]);
    for(int m=1;m<L;m*=2)for(int k=0;k<L;k+=2*m)
        for(int j=0;j<m;j++){
            Z u=a[k+j],v=table[s][m+j].apply(a[k+m+j]);
            a[k+j]=u+v;a[k+m+j]=u-v;
        }
}
I g[F][C],b[L];
Z coeff[F][L],X[F][L],Y[F][L],tmp[L],K[F][F][L],qp[C],w[C];
inline I ab(I x){return x<0?-x:x;}
template<class A>void read1(FILE*f,A&x){assert(fread(&x,1,sizeof(x),f)==sizeof(x));}
void done(FILE*f){assert(getc(f)==EOF&&!ferror(f));assert(fclose(f)==0);}
void init(int t) {
    FILE*f=fopen("fixed.in","rb");assert(f);
    read1(f,tw);read1(f,g);
    for(int i=0;i<L/2;i++)for(auto&v:coeff)read1(f,v[i].r);
    done(f);
    f=fopen(("fixed-"+std::to_string(t)+".in").c_str(),"rb");assert(f);
    read1(f,qp);read1(f,w);done(f);
    for(int j=0;j<L;j++) rev[j]=rev[j/2]/2+(j%2)*(L/2);
    for(int m=1;m<L;m*=2)for(int j=0;j<m;j++){
        T a=tw[j*(L/(2*m))];
        table[1][m+j]=a;table[0][m+j]={a.r,-a.i};
    }
    for(int h=0;h<F;h++){
        fft(coeff[h],0);
        for(int i=0;i<L;i++){
            Z z=coeff[h][i]=coeff[h][i].divL();
            b[i]+=(ab(z.r)+ab(z.i))*(h?37:1);
        }
        for(int j=0;j<C;j++)X[h][j]=w[j].scale(g[h][j]);
        fft(X[h],0);
    }
}
void conv(int h,int k){
    for(int j=0;j<L;j++) tmp[j]=X[h][j]*Y[k][j];
    fft(tmp,1);
}
void entry(int d,int h,int k){
    Z diag{};
    for(int j=0;j<C;j++)
        diag=diag+tw[at(d*j)].apply(qp[j].scale(g[h][j]).scale(g[k][j]));
    Z*out=K[h][k];conv(h,k);
    for(int j=0;j<C;j++)out[j]=tmp[j].divL();
    if(k!=h)conv(k,h);
    for(int j=1;j<C;j++)out[L-j]=tw[at(d*j)].apply(tmp[j].divL());
    out[0]=out[0]+diag;
    std::fill(out+C,out+L-C+1,Z{});
    fft(out,1);
}
inline Z get(int d,int h,int k,int i){return h<=k?K[h][k][i]:K[k][h][at(d-i)];}
void out(I x){
    if(x<0){putchar('-');x=-x;}
    if(x>=10)out(x/10);
    putchar('0'+int(x%10));
}
int main(int argc,char**argv){
    assert(argc==3);
    int t=std::stoi(argv[1]),sg=std::stoi(argv[2]);
    assert(t>=-2&&t<=20&&(sg==1||(sg==-1&&t>0)));
    init(t);Z sum{};I mx=0,W=0,b2=0;
    for(auto a:b) b2+=mul(a,a)+1;
    assert(b2<512*E);
    for(int r=0;r<1250;r++){
        int d=sg*r,stop=(r<180?F:1);
        for(int h=0;h<stop;h++){
            std::fill(Y[h],Y[h]+L,Z{});
            for(int j=0;j<C;j++) Y[h][at(-j)]=tw[at(d*j)].apply({g[h][j],0});
            fft(Y[h],0);
        }
        for(int h=0;h<stop;h++)for(int k=h;k<stop;k++)entry(d,h,k);
        for(int i=0;i<L;i++){
            Z a=K[0][0][i];
            if(r>=180){mx=std::max(mx,a.norm()+2);continue;}
            int m=at(i-d);
            Z v{},u{},z{};
            for(int h=1;h<F;h++){
                v=v+coeff[h][i]*get(d,h,0,i);
                u=u+coeff[h][m].conj()*get(d,0,h,i);
                for(int k=1;k<F;k++)z=z+(coeff[h][i]*coeff[k][m].conj())*get(d,h,k,i);
            }
            Z P=coeff[0][i],Q=coeff[0][m].conj();
            Z y=a;
            for(int l=0;l<5;l++)y=y*y;
            Z val=(((P*Q)*a)*a+((v*Q+u*P+z)*a).times(37)+(v*u).times(37*36))*(((y*a)*a)*a);
            int mult=(r?2:1);
            sum=sum+val.times(mult);
            I A=a.norm()+3+E/10000000000LL;
            I D=A;
            for(int l=0;l<4;l++)D=mul(D,D)+1;
            D=mul(D,A)+1;
            W+=(mul(mul(b[i],b[m])+1,D)+1)*mult;
        }
    }
    printf("%d %d",t,sg);
    for(auto x:{sum.r,sum.i,W,mx,b2}){putchar(' ');out(x);}
    puts("");
}
