// Standalone finite enumeration. Build with g++ -std=c++17 -O3 enumerate.cpp -o enumerate.
// Requires GCC or Clang with signed 128-bit integers. Keep assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstring>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;

constexpr int NROWS=3840;
int s[NROWS][15];
#include "cut.h"

namespace Gen {
using Pair=array<int,2>;
using Word=array<int,6>;
using Row=array<int,15>;
vector<Pair> candidate[32][32][32][32], endpoint[NROWS];
Word sig[32];
int masks[NROWS][32][32];
int indexOf[1<<15];
long long total=0,valid=0,pending=0;
void makeRows(){
  int next=0;
  Word p{{0,1,2,3,4,5}};
  fill(indexOf,indexOf+32768,-1);
  for(int k=0;k<32;k++){
    sig[k][0]=1;
    for(int i=1;i<6;i++)sig[k][i]=2*((k>>(5-i))&1)-1;
  }
  do{
    for(Word w:sig){
      int id=0,pos=0;
      for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
        int val=w[i]*w[j]*(p[i]<p[j]?1:-1);
        s[next][pos++]=val;
        id=2*id+(val>0);
      }
      assert(indexOf[id]==-1);
      indexOf[id]=next++;
    }
  }while(next_permutation(p.begin()+1,p.end()));
  assert(next==NROWS);
}
void makeEndpoints(){
  // Rows (x,y) with positive first coordinate and normalized sign words (u,v).
  // Switch the minor signs by x_i x_j then order y_i/x_i strictly.
  for(int b=0;b<NROWS;b++)for(int a=0;a<32;a++){
    Word scores{};
    int pos=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<6;j++){
      int z=s[b][pos++]*sig[a][i]*sig[a][j];
      if(z>0)++scores[j];else ++scores[i];
    }
    Word sorted=scores;sort(sorted.begin(),sorted.end());
    if(sorted!=Word{{0,1,2,3,4,5}})continue;
    // Initial score position of strictly positive ratio at coordinate 0
    // bounds the number of negative ratios from above; >=1 by orthogonality.
    for(int k=1;k<=scores[0];k++){
      int c=0;
      for(int i=1;i<6;i++)c=2*c+(sig[a][i]*(scores[i]<k?-1:1)>0);
      endpoint[b].push_back({a,c});
      pos=0;int mask=0;
      for(int i=0;i<5;i++)for(int j=i+1;j<6;j++)
        mask=2*mask+(s[b][pos++]*sig[a][i]*sig[c][i]>0);
      masks[b][a][c]=mask;
    }
  }
  for(auto& e:endpoint)assert(e.size()==15);
}
using I=__int128;
constexpr int D=1<<20;
int floor2(int b,int c,int h,int z){
  // Return a strict lower bound on the second eigenvalue times D.
  // Pauli spin characteristic polynomial x^4-2N x^2-8P x+N^2-4Q.
  int v[15],N=0,P=0,Q=0,l[15]={};
  for(int i=0;i<15;i++){v[i]=h+z*(s[b][i]+h*s[c][i]);N+=v[i]*v[i];}
  for(auto& t:RankCut::K){
    int x=t[1],y=t[2],a=t[3],u=t[0];
    P+=u*v[x]*v[y]*v[a]; l[x]+=u*v[y]*v[a];
    l[y]+=u*v[x]*v[a]; l[a]+=u*v[x]*v[y];
  }
  for(int w:l)Q+=w*w;
  static unordered_map<long long,int> memo;
  long long key= (1000LL*N+P)*100000+Q;
  assert(abs(P)<500&&Q<100000);
  auto it=memo.find(key);
  if(it!=memo.end())return it->second;
  auto test=[&](I t){
    const I d=D;
    I coeff[4]={4*t,6*t*t-2*N*d*d,4*t*t*t-4*N*d*d*t-8*P*d*d*d,
             t*t*t*t-2*N*d*d*t*t-8*P*t*d*d*d+(N*N-4*Q)*d*d*d*d};
    int n=0,m=1;
    for(I x:coeff)if(x){if((x>0)!=(m>0))n++;m=x>0?1:-1;}
    return n>=2;
  };
  int lo=-32*D,hi=32*D; // Frobenius norm at most sqrt(540).
  while(hi>lo+1){int t=lo+(hi-lo)/2;if(test(t))lo=t;else hi=t;}
  return memo[key]=lo;
}
void addPair(int b,int c){
  for(auto [i,j]:endpoint[b])for(auto [k,l]:endpoint[c])
    if(i!=k&&i!=l&&j!=k&&j!=l)candidate[i][j][k][l].push_back({b,c});
}
void makePairs(){
  int n=0; int minsum=100000000;
  for(int b=0;b<NROWS;b++)for(int c=b;c<NROWS;c++){
    int sum=0;
    for(int h:{1,-1})for(int z:{1,-1})sum+=floor2(b,c,h,z);
    // if the sum of four lower bounds exceeds 2^18, their mean gives
    // a positive Rayleigh witness even after the local terms.
    if(sum>262144){minsum=min(minsum,sum);continue;}
    addPair(b,c); if(c!=b)addPair(c,b);++n;
  }
  cerr<<"unordered pairs "<<n<<" minimum discarded scaled sum "<<minsum<<"\n";
}
int shift(int x){
  int a=0;
  for(int i=1;i<=5;++i)a=2*a+(sig[x][1]*(i==5?-1:sig[x][i+1])>0);
  return a;
}
bool canonical(int i,int j,int k,int l){
  int p[4]={i,j,k,l},q[4]={i,j,k,l};sort(q,q+4);
  for(int b=0;b<5;b++){
     for(auto& u:p)u=shift(u);
     sort(p,p+4);
     if(lexicographical_compare(p,p+4,q,q+4))return false;
  }
  return true;
}
bool acyclic(int a,int b,int c){return ((a^b)|(b^c))==32767;}
void run(){
  makeRows(); makeEndpoints(); makePairs();
  for(int i=0;i<32;++i)for(int j=i+1;j<32;++j)for(int k=i+1;k<32;++k)
  for(int l=max(j,k)+1;l<32;++l)if(j!=k&&canonical(i,j,k,l)){
     auto& p=candidate[i][j][k][l];auto& q=candidate[i][k][l][j];auto& r=candidate[i][l][j][k];
     total+=p.size()*q.size()*r.size();
     for(auto [b,c]:p)for(auto [d,e]:q){
        int B=masks[b][i][j],C=masks[c][k][l],D0=masks[d][i][k],E=masks[e][l][j];
        for(auto [f,g]:r){
           int F=masks[f][i][l],G=masks[g][j][k];
           if(!acyclic(B,G,D0^32767) || !acyclic(B,E^32767,F^32767)||
              !acyclic(D0,C,F^32767)|| !acyclic(G,C,E))continue;
           ++valid;
           if(!cut(b,c,d,e,f,g)){
             ++pending;
             cout<<i<<" "<<j<<" "<<k<<" "<<l<<" "<<b<<" "<<c<<" "<<d<<" "<<e<<" "<<f<<" "<<g<<"\n";
           }
        }
     }
  }
  cerr<<"canonical products "<<total<<" acyclic "<<valid<<" unresolved "<<pending<<"\n";
}
}
int main(){ Gen::run();return Gen::pending?1:0; }
