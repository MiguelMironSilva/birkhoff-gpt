// Enumerate the supports of the first two columns, then assign column 3
// by subsets. Remaining parameters are resolved by column 4 if necessary.
#include <bits/stdc++.h>
using namespace std;
#ifndef TERMS
#define TERMS 13
#endif
static_assert(10 <= TERMS && TERMS <= 13);
#ifdef NDEBUG
#error Assertions are required for certificate generation
#endif
using ll = long long;
constexpr int K=TERMS, ALL=(1<<K)-1;
string column_order = "23104";
int A[5][5]; // indexed by column, row
struct Edge { int u,v; };
Edge e[K];
int eligible[5], prior, order3[5];
long long nodes[10],leaves,positive,undecided,graphs,dups;
int label[2][K];
int cur, shard=0, shards=1;
struct State{
    // d * weight[i] = a[0][i] + sum_j a[j][i] * weight[basis[j]]
    alignas(64) int a[5][16];
    int d, basis[5];
};
template<int D> bool restrict_to(const State &s, State &o, const int *eq, int p){
    int t=eq[p], sign=t>0?1:-1; o.d=abs(t);
    for(int j=0;j<=D-1;j++){
        int h=(j==p?D:j);
        o.basis[j]=s.basis[h];
        for(int i=0;i<16;i++){
            int num=t*s.a[h][i]-eq[h]*s.a[p][i];
            if(s.d!=1 && num%s.d)abort();
            o.a[j][i]=(s.d==1 ? num : num/s.d)*sign;
        }
    }
    for(int i=0;i<K;i++){
        bool possible=o.a[0][i]>=o.d;
        for(int j=1;j<D;j++) possible|=o.a[j][i]>0;
        if(!possible)return false;
    }
    return true;
}
void solution(const int *w){
    int sum[5][5]={};
    stringstream buf;
    buf<<"[";
    for(int i=0;i<K;i++){
        int pos[]={e[i].u,e[i].v,label[0][i],label[1][i],10-e[i].u-e[i].v-label[0][i]-label[1][i]};
        int perm[5]={-1,-1,-1,-1,-1};
        for(int c=0;c<5;c++){
            int r=pos[c];assert(0<=r&&r<5&&perm[r]==-1);perm[r]=column_order[c]-'0';sum[c][r]+=w[i];
        }
        buf<<(i?",":"")<<"["<<w[i]<<",[";
        for(int r=0;r<5;r++)buf<<(r?",":"")<<perm[r];
        buf<<"]]";
    }
    buf<<"]";assert(!memcmp(A,sum,sizeof(A)));
    cout<<buf.str()<<endl;exit(0);
}
// Given the third column, each term can occupy only two positions in
// the fourth. Try the most constrained remaining position first.
bool finish(int *w,int rem,int rows,int *avail){
    if(!rows){if(!rem)solution(w);return false;}
    int r=-1,n=99;
    for(int m=rows;m;m&=m-1){
        int h=__builtin_ctz(m), t=__builtin_popcount(avail[h]&rem);
        if(t<n){n=t;r=h;}
    }
    int pool=avail[r]&rem, force=pool;
    for(int m=rows^(1<<r);m;m&=m-1)force&=~avail[__builtin_ctz(m)];
    int may=pool^force;
    for(int z=may;;z=(z-1)&may){
        int mask=z|force, val=A[3][r];
        for(int m=mask;m;m&=m-1)val-=w[__builtin_ctz(m)];
        if(!val){
            for(int m=mask;m;m&=m-1)label[1][__builtin_ctz(m)]=r;
            finish(w,rem^mask,rows^(1<<r),avail);
        }
        if(!z)break;
    }
    return false;
}
void test(int *w){
    ++positive;
    int avail[5];copy(eligible,eligible+5,avail);
    for(int i=0;i<K;i++)avail[label[0][i]]^=1<<i;
    finish(w,ALL,31,avail);
}
inline void assign(int col,int r,int mask){
    for(int m=mask;m;m&=m-1)label[col][__builtin_ctz(m)]=r;
}
// With fewer than thirteen terms the weights can be unique before
// the third line is complete. Enumerate the remaining cells exactly.
void fill_third(int *w,int rem,int rows){
    if(!rows){if(!rem)test(w);return;}
    int r=__builtin_ctz(rows);
    for(int m=rem & eligible[r];m;m=(m-1)&rem&eligible[r]){
        int v=A[2][r];
        for(int b=m;b;b&=b-1)v-=w[__builtin_ctz(b)];
        if(v)continue;
        assign(0,r,m);
        fill_third(w,rem^m,rows^(1<<r));
    }
}
inline int ceildiv(int a,int b){return a>=0?(a+b-1)/b:a/b;}
inline int floordiv(int a,int b){return a>=0?a/b:(a-b+1)/b;}
template<int D> void dfs(const State &s,int col,int step,int rem,int *avail,int *ord,int dup){
    ++nodes[5*col+step];
    if(step==4){
        int r=ord[4];
        if(!rem||(rem&~avail[r]))return;
        assign(col,r,rem);
        if(col==1){
            // A positive-dimensional system after all four columns.
            // Log for separate exact integer feasibility testing.
            ++undecided;
            cout<<"UNRESOLVED";
            for(int i=0;i<K;i++)cout<<" "<<e[i].u<<e[i].v<<label[0][i]<<label[1][i];
            cout<<endl;return;
        }
        int a[5],o[5]={0,1,2,3,4};
        copy(eligible,eligible+5,a);
        for(int i=0;i<K;i++)a[label[0][i]]^=1<<i;
        sort(o,o+5,[&](int x,int y){return __builtin_popcount(a[x])<__builtin_popcount(a[y]);});
        dfs<D>(s,1,0,ALL,a,o,0);return;
    }
    // Move the cell with the fewest unplaced options to the front.
    int local[5];
    if(step>0 && step<3){
        copy(ord,ord+5,local);
        for(int j=step+1;j<5;j++)
            if(__builtin_popcount(avail[local[j]]&rem)<__builtin_popcount(avail[local[step]]&rem))
                swap(local[step],local[j]);
        ord=local;
    }
    int r=ord[step],pool=rem&avail[r],force=pool;
    int later=0;
    for(int j=step+1;j<5;j++){
        if(!(avail[ord[j]]&rem))return;
        later|=avail[ord[j]];
    }
    force&=~later;
    if(rem&~(later|pool))return;
    int lo=1,hi=10000;
    if constexpr(D==1){
        for(int i=0;i<K;i++){
            int a=s.a[1][i],b=s.a[0][i];
            if(a>0)lo=max(lo,ceildiv(s.d-b,a));
            if(a<0)hi=min(hi,floordiv(b-s.d,-a));
        }
        if(lo>hi)return;
    }
    int may=pool^force;
    for(int z=may;;z=(z-1)&may){
        int mask=z|force;
        if(!mask)break;
        if((mask&dup)&((rem^mask)<<1))goto next;
        if(__builtin_popcount(rem^mask)<4-step)goto next;
        if(step==3 && ((rem^mask)&~avail[ord[4]]))goto next;
        {
        int eq[D+1]={};eq[0]=-A[col+2][r]*s.d;
        for(int m=mask;m;m&=m-1){
            int i=__builtin_ctz(m);
            for(int j=0;j<=D;j++)eq[j]+=s.a[j][i];
        }
        int p=D;while(p&&!eq[p])--p;
        if(!p){
            if(eq[0])goto next;
            assign(col,r,mask);
            dfs<D>(s,col,step+1,rem^mask,avail,ord,dup);goto next;
        }
        if constexpr(D==1){
            ++leaves;
            int x=-eq[0]/eq[1];
            if(x<lo||x>hi||x*eq[1]!=-eq[0])goto next;
            int w[K];
            for(int i=0;i<K;i++){
                int v=s.a[0][i]+s.a[1][i]*x;
                if(v%s.d)goto next;
                w[i]=v/s.d;
            }
            assign(col,r,mask);
            if(col==0){
                if constexpr(K<13){
                    int rows=0;
                    for(int j=step+1;j<5;j++)rows|=1<<ord[j];
                    fill_third(w,rem^mask,rows);
                    goto next;
                }
                assert(step==3);assign(col,ord[4],rem^mask);
            }
            test(w);
        }else{
            State o;
            if(!restrict_to<D>(s,o,eq,p))goto next;
            assign(col,r,mask);
            dfs<D-1>(o,col,step+1,rem^mask,avail,ord,dup);
        }
        }
        next: if(!z)break;
    }
}
// Incidence system of a connected bipartite graph. Choose a spanning tree.
// Off-tree edges are free weights. Eliminate leaves of the tree.
void solve_graph(){
    ++graphs;
    int comp[10],adj[10]={},b[10][5]={};
    iota(comp,comp+10,0);
    State s{};s.d=1;prior=0;
    for(int j=0;j<5;j++){
        eligible[j]=ALL;
        b[j][0]=A[0][j];b[j+5][0]=A[1][j];
    }
    int d=0;
    for(int i=0;i<K;i++){
        int u=e[i].u,v=e[i].v+5;
        eligible[u]^=1<<i;eligible[v-5]^=1<<i;
        if(i&&e[i-1].u==u&&e[i-1].v==v-5)prior|=1<<i;
        if(comp[u]==comp[v]){
            ++d;assert(d<=4);s.basis[d]=i;
            b[u][d]=b[v][d]=-1;s.a[d][i]=1;
        }else{
            int h=comp[u];for(int &c:comp)if(c==h)c=comp[v];
            adj[u]|=1<<i;adj[v]|=1<<i;
        }
    }
    assert(d==K-9);
    for(int k=0;k<9;k++){
        int u=0;while(__builtin_popcount(adj[u])!=1)u++;
        int i=__builtin_ctz(adj[u]),v=e[i].u+e[i].v+5-u;
        adj[u]=0;adj[v]^=1<<i;
        for(int j=0;j<=4;j++){s.a[j][i]=b[u][j];b[v][j]-=b[u][j];}
    }
    iota(order3,order3+5,0);
    sort(order3,order3+5,[](int x,int y){
        return make_pair(__builtin_popcount(eligible[x]),A[2][x])<make_pair(__builtin_popcount(eligible[y]),A[2][y]);
    });
    dfs<K-9>(s,0,0,ALL,eligible,order3,prior);
}
Edge support[20];int sizeS;
void expand(int j,int k){
    if(j==sizeS){if(k==K)solve_graph();return;}
    for(int h=k;h<=K-sizeS+j;h++){
        e[h]=support[j];expand(j+1,h+1);
    }
}
int main(int argc,char **argv){
    if(argc<3)return 2;
    if(argc==4)column_order=argv[3];
    string sorted=column_order;
    sort(sorted.begin(),sorted.end());
    if(sorted!="01234")return 2;
    shard=atoi(argv[1]);shards=atoi(argv[2]);
    for(auto &row:A)for(auto &x:row)if(!(cin>>x))return 2;
    assert(shard>=0 && shard<shards);
    for(int i=0;i<5;i++){
        int row=0,col=0;
        for(int j=0;j<5;j++){
            assert(A[i][j]>0 && A[i][j]<=10000);
            row+=A[i][j];col+=A[j][i];
        }
        assert(row==col && row==accumulate(A[0],A[0]+5,0) && row<=10000);
    }
    int si[32]={},sj[32]={},ns[32]={};
    for(int m=1;m<32;m++){
        si[m]=si[m&(m-1)]+A[0][__builtin_ctz(m)];
        sj[m]=sj[m&(m-1)]+A[1][__builtin_ctz(m)];
    }
    for(int m=1;m<31;m++)for(int z=1;z<31;z++)assert(si[m]!=sj[z]);
    // A component must have equal margins. No proper equal sums exist,
    // so at least 9 edges are required. Filter by weighted Hall cuts.
    for(int m=0;m<(1<<20);m++){
        sizeS=__builtin_popcount(m);if(sizeS<9||sizeS>K)continue;
        int rows[5]={},idx=0;
        for(int w=m;w;w&=w-1){
            int f=__builtin_ctz(w),u=f/4,v=f%4;v+=v>=u;
            support[idx++]={u,v};rows[u]|=1<<v;
        }
        bool ok=true;for(int x=1;x<32;x++){
            ns[x]=ns[x&(x-1)]|rows[__builtin_ctz(x)];
            if(si[x]>sj[ns[x]]){ok=false;break;}
        }
        if(!ok)continue;
        if(cur++%shards==shard)expand(0,0);
    }
    cerr<<"part "<<shard<<"/"<<shards<<" supports "<<cur<<" graphs "<<graphs<<" nodes";
    for(auto v:nodes)cerr<<" "<<v;
    cerr<<" leaves "<<leaves<<" positive "<<positive<<" unresolved "<<undecided<<" cpu "<<clock()*1./CLOCKS_PER_SEC<<endl;
    return 0;
}
