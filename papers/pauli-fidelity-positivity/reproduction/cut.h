// Requires int s[3840][15] in lex signed bivector order. Row A all +.
namespace RankCut {
using ll=long long; using wide=__int128;
struct Z {ll x,y;};
inline Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
inline Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
inline Z operator*(ll a,Z b){return {a*b.x,a*b.y};}
inline Z rot(Z a){return {-a.y,a.x};}
inline Z star(Z a){return {a.x,-a.y};}
struct M {Z a[4][4];};
static M W[3841];
static int K[15][4]={{1,0,9,14},{-1,0,10,13},{1,0,11,12},{-1,1,6,14},{1,1,7,13},{-1,1,8,12},{1,2,5,14},{-1,2,7,11},{1,2,8,10},{-1,3,5,13},{1,3,6,11},{-1,3,8,9},{1,4,5,12},{-1,4,6,10},{1,4,7,9}};
inline bool initW(){
  // Pauli codes 0 I 1 X 2 Y 3 Z
  int ix[15]={30,-21,-22,-23,10,11,12,13,20,3,-2,31,1,32,33};
  for (int m=0;m<=3840;m++) for (int k=0;k<15;k++) for(int i=0;i<4;i++){
    int v=std::abs(ix[k]),x=v/10,y=v%10;
    int j=i^((x==1||x==2)?2:0)^((y==1||y==2)?1:0);
    int u=(ix[k]>0?1:-1)*(m==3840?1:s[m][k]);
    if(x>=2&&(i&2))u=-u;
    if(y>=2&&(i&1))u=-u;
    Z z{u,0}; if(x==2)z=rot(z); if(y==2)z=rot(z);
    W[m].a[j][i]=W[m].a[j][i]+z;
  }
  return true;
}
constexpr int SCALE=8, DEN=2*SCALE;
inline int bound(int b,int c,int h,int z){
   int v[15],N=0,P=0,Q=0,l[15]={};
   for(int i=0;i<15;i++){v[i]=h+z*(s[b][i]+h*s[c][i]);N+=v[i]*v[i];}
   for(auto& t:K){int x=t[1],y=t[2],a=t[3],u=t[0];P+=u*v[x]*v[y]*v[a];l[x]+=u*v[y]*v[a];l[y]+=u*v[x]*v[a];l[a]+=u*v[x]*v[y];}
   for(int w:l)Q+=w*w;
   auto test=[&](ll t){
      constexpr ll d=SCALE;
      ll v[4]={4*t,6*t*t-2*N*d*d,4*t*t*t-4*N*d*d*t-8*P*d*d*d,t*t*t*t-2*N*d*d*t*t-8*P*t*d*d*d+(N*N-4*Q)*d*d*d*d};
      int n=0,m=1;for(ll x:v) if(x){if((x>0)!=(m>0))n++;m=x>0?1:-1;}return n>=2;
   };
   int lo=-16*SCALE,hi=16*SCALE;
   while(hi>lo+1){int t=lo+(hi-lo)/2;if(test(t))lo=t;else hi=t;}
   return lo;
}
struct Row {
   int m[2][3];
};
static std::unordered_map<int,Row> cache;
inline Row get(int b,int c){
   int k=3840*b+c;
   auto it=cache.find(k);if(it!=cache.end())return it->second;
   Row r;
   for(int i=0;i<2;i++){
      int p=bound(b,c,1-2*i,1),q=bound(b,c,1-2*i,-1);
      r.m[i][0]=p+q;r.m[i][1]=q-p;r.m[i][2]=0;
   }
   return cache[k]=r;
}
// Fraction-free leading principal pivots. One zero pivot gives no certificate.
inline bool two(Z (&a)[8][8]){
   for(int i=0;i<8;i++){ll n=0;for(Z z:a[i])n+=z.x*z.x+z.y*z.y;if(n>400*400)return false;}
   int num=0;
   ll d=1;
   for(int k=0;k<7;k++){
      ll p=a[k][k].x;if(!p)return false;
      if((p>0)==(d>0)&&++num==2)return true;
      if(k==6){
         wide w=wide(p)*a[7][7].x-wide(a[6][7].x)*a[6][7].x-wide(a[6][7].y)*a[6][7].y;
         return num==1 && w!=0 && ((w>0)==((p>0)==(d>0)));
      }
      for(int i=k+1;i<8;i++)for(int j=i;j<8;j++){
         Z u=a[k][i],v=a[k][j],t=a[i][j];
         wide x=wide(t.x)*p-wide(u.x)*v.x-wide(u.y)*v.y;
         wide y=wide(t.y)*p-wide(u.x)*v.y+wide(u.y)*v.x;
         a[i][j]={ll(x/d),ll(y/d)};
      }
      d=p;
   }
   return false;
}
inline bool cover(Z (&m)[8][8],int r[3],int depth) {
   int sqr=0; for(int j=0;j<3;j++)sqr+=r[j]*r[j];
   int root=0;while(root*root<sqr)++root;
   Z a[8][8];std::memcpy(a,m,sizeof(a));
   for(int j=0;j<8;j++)a[j][j].x-=root;
   if(two(a))return true;
   if(!depth)return false;
   int k=int(std::max_element(r,r+3)-r);
   if(r[k]<=1)return false;
   int shift=r[k]/2;r[k]-=shift;
   bool ans=true;
   for(int j:{-1,1}){
      std::memcpy(a,m,sizeof(a));
      for(int i=0;i<4;i++){
         if(k==0){a[i][i+4].x+=j*shift;a[i+4][i].x+=j*shift;}
         if(k==1){a[i][i+4].y+=j*shift;a[i+4][i].y-=j*shift;}
         if(k==2){a[i][i].x+=j*shift;a[i+4][i+4].x-=j*shift;}
      }
      if(!cover(a,r,depth-1)){ans=false;break;}
   }
   r[k]+=shift;return ans;
}
inline bool certify(int b,int c,int d,int e,int f,int g){
   static bool init=initW();
   Row r[3]={get(b,c),get(d,e),get(g,f)};
   int mx[2]={-DEN,-DEN};
   for(auto& a:r)for(int t=0;t<2;t++)mx[t]=std::max(mx[t],a.m[t][0]-1);
   if(mx[0]+mx[1]>0)return true;
   for(int depth:{0,9})for(int t=0;t<2;t++){
      int h=1-2*t,alpha=mx[1-t],radius[3],mid[3],i0=0;
      for(auto &a:r){
         int rad=1-alpha-a.m[t][0];radius[i0]=rad;
         mid[i0++]=a.m[t][1];
      }
      Z m[8][8];
      for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        auto comp=[&](int p,int q,int k){return DEN*(W[p].a[i][j]+h*W[q].a[i][j])+Z{i==j?mid[k]:0,0};};
        Z A=(h*DEN)*W[3840].a[i][j]+Z{i==j?(alpha-1):0,0};
        Z X=comp(b,c,0),Y=comp(d,e,1),Z0=comp(g,f,2);
        m[i][j]=A+Z0;m[i+4][j+4]=A-Z0;
        m[i][j+4]=X+rot(Y);m[i+4][j]=X-rot(Y);
      }
      if(cover(m,radius,depth))return true;
   }
   return false;
}
}
inline bool cut(int b,int c,int d,int e,int f,int g){return RankCut::certify(b,c,d,e,f,g);}
