// Width-limited search using greedy completions, following the strategy
// in Czegel (2026), section 3.4. Only produces upper bounds.
#include <algorithm>
#include <array>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using Matrix = array<int,25>;
using Perm = array<int,5>;
using Terms = vector<pair<int,Perm>>;
struct Path { Matrix a; Terms steps; };
struct Child {
    Matrix a;
    int score;
    unsigned tie;
    int parent, weight;
    Perm p;
};
vector<Perm> perms;

inline int weight(const Matrix &a,const Perm &p){
    int v=a[p[0]];
    for(int i=1;i<5;i++)v=min(v,a[5*i+p[i]]);
    return v;
}
void subtract(Matrix &a,const Perm &p,int v){
    for(int i=0;i<5;i++)a[5*i+p[i]]-=v;
}
int greedy(Matrix a, Terms *record=nullptr){
    int depth=0;
    while(true){
        int best=0, zeros=-1;
        Perm pick{};
        for(auto &p:perms){
            int w=weight(a,p);
            if(w<best||!w)continue;
            int z=0;
            for(int i=0;i<5;i++)z+=a[5*i+p[i]]==w;
            if(w>best || z>zeros){zeros=z;best=w;pick=p;}
        }
        if(!best){
            for(int v:a)if(v)return 1000;
            return depth;
        }
        subtract(a,pick,best);
        if(record)record->emplace_back(best,pick);
        depth++;
    }
}
void emit(const Terms &terms){
    cout<<"[\n";
    for(size_t i=0;i<terms.size();i++){
        auto &[v,p]=terms[i];
        cout<<"  ["<<v<<", [";
        for(int j=0;j<5;j++)cout<<(j?", ":"")<<p[j];
        cout<<"]]"<<(i+1==terms.size()?"\n":",\n");
    }
    cout<<"]\n";
}
int main(int argc,char **argv){
    size_t width=argc>1?stoul(argv[1]):100;
    mt19937 rng(argc>2?stoul(argv[2]):0);
    int cap=argc>3?stoi(argv[3]):14;
    Path start;
    for(int &x:start.a)if(!(cin>>x)||x<0||x>10000)return 2;
    Perm t{0,1,2,3,4};
    do{perms.push_back(t);}while(next_permutation(t.begin(),t.end()));
    vector<Path> beam{start};
    for(int depth=1;depth<=cap;depth++){
        vector<Child> children;
        for(size_t k=0;k<beam.size();k++)for(auto &p:perms){
            int w=weight(beam[k].a,p);
            if(!w)continue;
            auto b=beam[k].a;
            subtract(b,p,w);
            int score=greedy(b);
            if(depth+score<=cap){
                auto steps=beam[k].steps;
                steps.emplace_back(w,p);
                greedy(b,&steps);
                emit(steps);
                return 0;
            }
            children.push_back({b,score,unsigned(rng()),int(k),w,p});
        }
        sort(children.begin(),children.end(),[](const auto &a,const auto &b){
            if(a.score!=b.score)return a.score<b.score;
            if(a.tie!=b.tie)return a.tie<b.tie;
            return a.a<b.a;
        });
        vector<Path> next;
        for(auto &c:children){
            next.push_back({c.a,beam[c.parent].steps});
            next.back().steps.emplace_back(c.weight,c.p);
            if(next.size()==width)break;
        }
        beam.swap(next);
    }
    return 1;
}
