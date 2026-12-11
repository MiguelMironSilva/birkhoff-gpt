// Independent exclusion check for 5x5 targets, starting from the first two input rows.
// Use checked signed arithmetic. Abort at any potential match, including
// singular leaves, so a successful run is conservative.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
using namespace std;
#ifndef TERMS
#define TERMS 13
#endif
static_assert(10 <= TERMS && TERMS <= 13);
#ifdef NDEBUG
#error Assertions are required for certificate generation
#endif
using I = int64_t;
constexpr int N = TERMS, full = (1<<N)-1;
int M[5][5];
int leftcol[N], rightcol[N], free_at[5], twins;
I graphs, checks, viable, supports;
int job, jobs;
struct Model {
    I den, a[N][5]; // weight i = (a[i][0] + a[i][1]*x + ...)/den
};

[[noreturn]] void stop(const char *why){
    cerr<<why<<" on";
    for(int i=0;i<N;i++) cerr<<" "<<leftcol[i]<<rightcol[i];
    cerr<<endl;
    exit(1);
}

// Given all weights, check the last two rows as a capacitated orientation
// of 13 edges. All remaining positions must receive their exact budgets.
void orient(int remaining, int *options, int *budget, const I *w){
    if(!remaining)stop("potential solution");
    int i=countr_zero((unsigned)remaining);
    int next=remaining^(1<<i);
    for(int m=options[i];m;m&=m-1){
        int c=countr_zero((unsigned)m);
        if(budget[c]<w[i])continue;
        budget[c]-=w[i];
        orient(next,options,budget,w);
        budget[c]+=w[i];
    }
}
void complete(const Model &s,I x,const int *possible){
    I w[N]; int opt[N]={},budget[5];
    for(int i=0;i<N;i++){
        I v=s.a[i][0]+s.a[i][1]*x;
        if(v<s.den||v%s.den)return;
        w[i]=v/s.den;
    }
    ++viable;
    // Early subset-sum test for the column with fewest options.
    int c=0;
    for(int j=1;j<5;j++)
        if(popcount((unsigned)possible[j])<popcount((unsigned)possible[c]))c=j;
    int hit=0;
    for(int t=possible[c];t;t=(t-1)&possible[c]){
        I v=0;
        for(int m=t;m;m&=m-1)v+=w[countr_zero((unsigned)m)];
        if(v==M[2][c]){hit=1;break;}
    }
    if(!hit)return;
    for(int j=0;j<5;j++){
        budget[j]=M[2][j];
        for(int m=possible[j];m;m&=m-1)opt[countr_zero((unsigned)m)]|=1<<j;
    }
    orient(full,opt,budget,w);
}

// For smaller term counts, resolve the remaining third-line cells
// with known rational weights before testing integrality and orientation.
void place_known(const Model &s,I x,int remaining,int cols,int *choices,int *after){
    if(!cols){if(!remaining)complete(s,x,after);return;}
    int j=countr_zero((unsigned)cols);
    int mask=choices[j]&remaining;
    for(int b=mask;b;b=(b-1)&mask){
        I v=s.den*M[4][j];
        for(int m=b;m;m&=m-1){
            auto &f=s.a[countr_zero((unsigned)m)];
            v-=f[0]+f[1]*x;
        }
        if(v)continue;
        after[j]=choices[j]^b;
        place_known(s,x,remaining^b,cols^(1<<j),choices,after);
    }
}

// Partition into cells of row 4, then row 2 if needed. Assign every
// term to one of its remaining columns, breaking ties only for twins.
template<int R,int D>
void partition_row(const Model &s, int unplaced, int cols, int *choices, int *after){
    int at=-1, few=99, other=0;
    for(int j=0;j<5;j++)if(cols&(1<<j)){
        int n=popcount((unsigned)(unplaced & choices[j]));
        if(n==0)return;
        if(n<few || (n==few && M[R][j]<M[R][at])){few=n;at=j;}
    }
    int rest=cols^(1<<at);
    for(int j=0;j<5;j++)if(rest&(1<<j))other|=choices[j];
    int can=choices[at]&unplaced;
    if(!rest){
        if(can!=unplaced)return;
        if constexpr(R==2)stop("underdetermined system");
        else {
            after[at]=choices[at]^can;
            partition_row<2,D>(s,full,31,after,nullptr);
            return;
        }
    }
    I low=1,high=10000;
    if constexpr(D==1){
        for(int i=0;i<N;i++){
            I a=s.a[i][1],b=s.a[i][0];
            if(a>0&&b<s.den)low=max(low,1+(s.den-b-1)/a);
            if(a<0)high=min(high,(b-s.den)/(-a));
        }
        if(low>high)return;
    }
    int required=unplaced&~other;
    if(required&~can)return;
    // Iterate possible subsets by incrementing only the optional bits.
    int bits=can^required;
    int sub=0;
    do {
        int assigned=sub|required;
        int left=unplaced^assigned;
        sub=(sub-bits)&bits;
        if(!assigned || popcount((unsigned)left)<popcount((unsigned)rest))continue;
        if constexpr(R==4){
            // The higher-index member of a pair of identical terms goes first.
            if((left & twins) & (assigned << 1))continue;
            after[at]=choices[at]^assigned;
        }
        I a[D+1]={-s.den*M[R][at]};
        for(int m=assigned;m;m&=m-1){
            auto &v=s.a[countr_zero((unsigned)m)];
            for(int h=0;h<=D;h++)a[h]+=v[h];
        }
        int p=1;while(p<=D&&!a[p])p++;
        if(p>D){
            if(!a[0])partition_row<R,D>(s,left,rest,choices,after);
            continue;
        }
        if constexpr(D==1){
            ++checks;
            I x=-a[0]/a[1];
            if(x<low||x>high||x*a[1]+a[0])continue;
            if constexpr(R==4){
                if constexpr(N<13){
                    place_known(s,x,left,rest,choices,after);
                    continue;
                }
                assert(has_single_bit((unsigned)rest));
                int k=countr_zero((unsigned)rest);
                after[k]=choices[k]^left;
                complete(s,x,after);
            }else complete(s,x,choices);
        }else{
            // Eliminate x_p by cross multiplication, never divide coefficients.
            Model z;
            if(a[p]<0)for(auto &v:a)v=-v;
            z.den=s.den*a[p];
            bool ok=true;
            for(int i=0;i<N;i++){
                auto &b=s.a[i];
                auto &v=z.a[i];
                for(int h=0;h<D;h++){
                    int k=h+(h>=p);
                    v[h]=b[k]*a[p]-a[k]*b[p];
                }
                bool may=v[0]>=z.den;
                for(int h=1;h<D;h++)may|=v[h]>0;
                if(!may){ok=false;break;}
            }
            if(ok)partition_row<R,D-1>(z,left,rest,choices,after);
        }
    }while(sub);
}

void project(){
    ++graphs;
    // Reduced row echelon form of the first nine marginal equations.
    // Total unimodularity guarantees that every nonzero pivot is +/-1.
    int B[9][N+1]={},pivot[9],rank=0;
    fill(free_at,free_at+5,full);
    twins=0;
    for(int i=0;i<N;i++){
        int u=leftcol[i],v=rightcol[i];
        if(i&&u==leftcol[i-1]&&v==rightcol[i-1])twins|=1<<i;
        B[u][i]=1;
        if(v<4)B[5+v][i]=1;
        free_at[u]-=1<<i;free_at[v]-=1<<i;
    }
    for(int j=0;j<9;j++)B[j][N]=M[j/5][j%5];
    Model s{};s.den=1;
    int d=0;
    for(int i=N-1;i>=0;i--){
        int p=rank;
        while(p<9&&!B[p][i])p++;
        if(p==9){
            d++;assert(d<=4);
            s.a[i][d]=1;continue;
        }
        swap(B[p],B[rank]);
        assert(abs(B[rank][i])==1);
        if(B[rank][i]<0)for(int &b:B[rank])b=-b;
        for(int j=0;j<9;j++)if(j!=rank&&B[j][i]){
            int t=B[j][i];
            for(int k=0;k<=N;k++)B[j][k]-=t*B[rank][k];
        }
        pivot[rank++]=i;
    }
    assert(rank==9&&d==N-9);
    for(int j=0;j<9;j++){
        auto &row=s.a[pivot[j]];
        row[0]=B[j][N];
        for(int i=0;i<N;i++)if(i!=pivot[j]&&B[j][i])
            for(int h=1;h<=4;h++)row[h]-=B[j][i]*s.a[i][h];
    }
    int after[5];
    partition_row<4,N-9>(s,full,31,free_at,after);
}
int u[20],v[20];
void multiplicities(int count,int extra,int pos){
    if(!count){assert(!extra&&pos==N);project();return;}
    count--;
    for(int more=0;more<=extra;more++){
        leftcol[pos+more]=u[count];rightcol[pos+more]=v[count];
        if(count||more==extra)multiplicities(count,extra-more,pos+1+more);
    }
}
int cost[2][32],neigh[5];
void choose(int i,int n){
    if(n+5-i>N)return;
    if(i==5){
        ++supports;
        if(supports%jobs==job)multiplicities(n,N-n,0);
        return;
    }
    for(int m=1;m<32;m++)if(!(m&(1<<i))){
        neigh[i]=m;
        bool ok=true;
        for(int h=0;h<(1<<i);h++){
            int links=m;
            for(int j=0;j<i;j++)if(h&(1<<j))links|=neigh[j];
            if(cost[0][h+(1<<i)]>cost[1][links]){ok=false;break;}
        }
        if(!ok)continue;
        int k=n;
        for(int j=0;j<5;j++)if(m&(1<<j)){u[k]=i;v[k]=j;k++;}
        choose(i+1,k);
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    job=atoi(argv[1]); jobs=atoi(argv[2]);
    for(auto &row:M)for(int &x:row){if(!(cin>>x)||x<=0)return 2;}
    assert(job>=0 && job<jobs);
    for(int j=0;j<5;j++){
        int r=0,c=0;
        for(int i=0;i<5;i++){assert(M[i][j]<=10000);r+=M[j][i];c+=M[i][j];}
        assert(r==c && r==accumulate(M[0],M[0]+5,0) && r<=10000);
    }
    for(int r=0;r<2;r++)for(int m=0;m<32;m++)
        for(int j=0;j<5;j++)if(m&(1<<j))cost[r][m]+=M[r][j];
    for(int i=1;i<31;i++)for(int j=1;j<31;j++)assert(cost[0][i]!=cost[1][j]);
    choose(0,0);
    cout<<job<<" "<<jobs<<" "<<supports<<" "<<graphs<<" "<<checks<<" "<<viable<<endl;
    return 0;
}
