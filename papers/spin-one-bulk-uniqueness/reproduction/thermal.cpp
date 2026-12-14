// Columns of a polynomial in the three seam Hamiltonians, in fixed point.
// Compile as C++20 with signed 64-bit arithmetic, OpenMP, and GNU __int128.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr int J=192;
array<I,J+1> q;
struct Row {
    int diag=0,count=0,inner[18],seam[2]={-1,-1};
};
struct Job {int column,mult;};
struct Pair {I u,v;};
Z column_norm(const vector<Row>& rows,int col,int twist){
    int d=rows.size();
    vector<Pair> a(d),b(d);
    for(int k=J;k>=0;k--){
        for(int i=0;i<d;i++){
            auto &r=rows[i];
            I u=r.diag*a[i].u, v=r.diag*a[i].v;
            for(int j=0;j<r.count;j++){
                auto z=a[r.inner[j]]; u-=z.u; v-=z.v;
            }
            for(int s=0;s<2;s++)if(r.seam[s]>=0){
                auto [x,y]=a[r.seam[s]];
                if(twist==0){u-=x;v-=y;}
                else if(twist==1){u+=x;v+=y;}
                else if(s==1){u+=y;v+=y-x;}
                else{u+=x-y;v+=x;}
            }
            b[i]={u>>4,v>>4};
        }
        b[col].u+=q[k];
        a.swap(b);
    }
    Z sum=0;
    for(auto [x,y]:a)sum+=Z(x)*x+Z(y)*y-Z(x)*y;
    return sum;
}
void print_int(Z x){
    if(x>=10)print_int(x/10);
    cout<<int(x%10);
}
int main(){
    for(auto &v:q){cin>>v;if(!cin||v<0||v>(I(1)<<56))return 1;}
    for(int n:{6,8,10}){
        int p[11]={1}; for(int k=1;k<=n;k++)p[k]=p[k-1]*3;
        int N=p[n];
        vector<array<int,10>> w(N);
        vector<vector<int>> blocks(2*n+1);
        vector<int> idx(N),weights(N);
        for(int x=0;x<N;x++){
            int m=0;
            for(int k=0;k<n;k++){w[x][k]=x/p[k]%3-1;m+=w[x][k];}
            idx[x]=blocks[m+n].size();blocks[m+n].push_back(x);
            int best=x;
            for(int a=0;a<n;a++)for(int r:{1,-1}){
                int y=0;
                for(int k=0;k<n;k++)y+=(w[x][(a+r*k+n)%n]+1)*p[k];
                best=min({best,y,N-1-y});
            }
            weights[best]++;
        }
        array<Z,3> total{};
        int check=0, num=0;
        for(auto &block:blocks){
            int d=block.size();
            vector<Row> rows(d);
            vector<Job> jobs;
            for(int i=0;i<d;i++){
                int x=block[i]; auto &r=rows[i]; r.diag=16-3*n/2;
                if(weights[x]){jobs.push_back({i,weights[x]});check+=weights[x];num++;}
                for(int j=0;j<n;j++){
                    int k=(j+1)%n;int a=w[x][j],b=w[x][k];
                    r.diag-=a*b;
                    for(int t:{-1,1})if(abs(a-t)<=1 && abs(b+t)<=1){
                        int y=x+t*(p[k]-p[j]); int l=idx[y];assert(block.at(l)==y);
                        if(k)r.inner[r.count++]=l;
                        else r.seam[(t+1)/2]=l;
                    }
                }
            }
            vector<Z> result(3*jobs.size());
            #pragma omp parallel for schedule(dynamic)
            for(int t=0;t<int(result.size());t++){
                auto [i,mult]=jobs[t/3];
                result[t]=mult*column_norm(rows,i,t%3);
            }
            for(int t=0;t<int(result.size());t++)total[t%3]+=result[t];
        }
        assert(check==N);
        cout<<n<<" "<<num;
        for(Z x:total){cout<<" ";print_int(x);}
        cout<<endl;
    }
}
