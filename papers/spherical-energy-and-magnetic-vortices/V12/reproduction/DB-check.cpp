#include "cmath"
#include "iostream"
#include "array"
#include "cstdlib"
#include "cstdint"
#include "algorithm"
using namespace std;
using Z=long long;
constexpr int P=35;
constexpr Z D=1LL<< P;
using W=__int128_t;
struct I{Z l,h;I(Z a,Z b):l(a),h(b){} I(Z n=0):l(n*D),h(n*D){}};
I frac(Z n,Z d=1000){return {n*D/d,(n*D+d-1)/d};}
I operator+(I a,I b){return {a.l+b.l,a.h+b.h};}
I operator-(I a,I b){return {a.l-b.h,a.h-b.l};}
I operator*(I a,I b){
 W p=(W)a.l*b.l,q=(W)a.h*b.l,r=(W)a.l*b.h,s=(W)a.h*b.h;
 return {Z(min({p,q,r,s})>>P),Z((max({p,q,r,s})+D-1)>>P)};
}
I sq(I a){I t=a*a;t.l=max(t.l,0LL);return t;}
Z root(Z n){
 if(n<=0)return 0;
 Z h=sqrt(double(n)*D);
 while((W)h*h>(W)n*D)--h;
 while((W)(h+1)*(h+1)<=(W)n*D)++h;
 return h;
}
I rt(I a){return {root(a.l),root(a.h)+1};}
I inv(I a){if(a.l<(D>>4))abort();return {Z((W)D*D/a.h),Z((W)D*D/a.l+1)};}
I pos(I a){return {max(a.l,0LL),max(a.h,0LL)};}
I box(I a,I b){return {a.l,b.h};}
I neg(I a){return I(0)-a;}
I two(2), one(1), zero(0), half=frac(1,2), da=box(half,frac(508)), C=frac(5,2),kk=frac(23,10), R0=frac(614),cut=frac(305);
I limU=box(zero,half),limV=box(neg(half),half);
unsigned long long nodes=0;
using Grid=array< I,5>;
bool bad(I a,I range){return a.l>range.h || a.h< range.l;}
bool test(const Grid &b,bool pair){
 I r=b[0],U=b[1],V=b[2],S=b[3],T=b[4];
 I u=r*U,v=r*V,s=r*S,t=r*T;
 if(bad(u,limU)||bad(v,limV)||bad(s,box(neg(cut),cut))||bad(t,box(neg(cut),pair?cut:R0)))return true;
 I E=S+T, e=r*E;
 if(bad(e,box(neg(R0),R0)))return true;
 I coeff=one-C*s;
 if((da*U+r*(sq(U)-sq(S))).h<0)return true;
 I g=half-u,h=half+v;
 I X=rt(one-sq(g)),Y=rt(one-sq(h));
 I y=box(Y.l>=(X-e).l?Y:X-e,rt(frac(3,4)+(one+da)*u-sq(s))-e);
 I a=(y+two*s+t)*half, b1=(y+t)*half,c=(y-t)*half;
 if(y.l>y.h||bad(a,box(frac(310),R0))||bad(b1,box(frac(310),R0))||bad(c,box(pair?frac(310):zero,R0)))return true;
 I shift=sq(E)*inv(one+rt(one-sq(e)));
 if((V-U+r*shift).h<0)return true;
 I E0=(U+V)*(one+v-u)*inv(X+Y);
 I A=pos(E0-E), B=pos(E-E0);
 I f=pair?one:half;
 I cost=A*(two*Y+r*A)+f*coeff*B*(two*X+r*B);
 I f2=sq(T)-sq(V)+f*(sq(S)-sq(U)+C*S*(da*U+r*(sq(U)-sq(S))));
 if(pair)f2=f2+kk*V*T;
 I best=da*(V-f*U)+r*f2+cost;
 if(best.l>0)return true;
 I other=f2-da*shift;
 if(other.l>0 || (da*(one-f)*U+r*other+cost).l>0)return true;
 return false;
}
void run(Grid &b,bool pair,int d=0){
 ++nodes;
 if(test(b,pair))return;
 Z w=0;int id=-1;
 for(int i=0;i<5;i++)if(b[i].h-b[i].l>w){id=i;w=b[i].h-b[i].l;}
 if(w<1000||nodes>150000000){
  cerr<<"failed "<< pair<<" nodes "<< nodes<<" depth "<< d<< endl;
  for(auto v:b)cerr<<(double)v.l/D<<","<<(double)v.h/D<<" ";
  cerr<< endl;exit(1);
 }
 I a=b[id];Z m=(a.l+a.h)>>1;
 b[id]={a.l,m};run(b,pair,d+1);b[id]={m,a.h};run(b,pair,d+1);b[id]=a;
}
void share(I u,I s){
 ++nodes;
 I X=rt(one-sq(half-u));
 I gain=(half-frac(5,4)*s)*(da*u+sq(u)-sq(s));
 if((frac(280)*sq(X-s)-gain).l>0)return;
 if(u.h-u.l<512&&s.h-s.l<512)abort();
 if(u.h-u.l>s.h-s.l){Z m=(u.l+u.h)>>1;share({u.l,m},s);share({m,u.h},s);}
 else{Z m=(s.l+s.h)>>1;share(u,{s.l,m});share(u,{m,s.h});}
}
int main(){
 if((Z(-3)>>1)!=-2)abort();
 share(limU,box(neg(cut),cut));
 cout<<"share "<< nodes<< endl;
 for(int p:{0,1})for(int i=1;i<=4;i++)for(int sign:{1,-1}){
  if(i==1&&sign<0)continue;
  I m=box(I(-1),one);
  Grid g={box(zero,R0),box(zero,one),m,m,m};g[i]=I(sign);
  run(g,p);
  cout<< p<<" "<< i<<" "<< sign<<" "<< nodes<< endl;
 }
}
