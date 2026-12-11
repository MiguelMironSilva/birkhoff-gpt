// Find a short construction from the matrix alone via beam search.
// Subtracting the smallest entry of a permutation clears at least one cell.
// This heuristic provides only an upper bound.
#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
using Matrix = array<int,25>;
using Perm = array<int,5>;
struct Path {
    Matrix a;
    vector<pair<int,Perm>> steps;
};
struct Child {
    Matrix a;
    int score, parent, weight;
    Perm p;
    bool operator<(const Child &b) const {
        if(score!=b.score)return score<b.score;
        if(a!=b.a)return a<b.a;
        return parent<b.parent;
    }
};
int main(int argc,char**argv){
    const size_t width=argc>1?stoi(argv[1]):1000;
    Path start;
    for(int &x:start.a)if(!(cin>>x))return 2;
    vector<Path> beam{start};
    for(int depth=1;depth<=14;depth++){
        vector<Child> children;
        for(size_t k=0;k<beam.size();k++){
            const auto &a=beam[k].a;
            Perm p{0,1,2,3,4};
            do{
                int w=numeric_limits<int>::max();
                for(int i=0;i<5;i++)w=min(w,a[i*5+p[i]]);
                if(!w)continue;
                Matrix b=a;
                for(int i=0;i<5;i++)b[i*5+p[i]]-=w;
                int score=0;
                for(unsigned x:b)if(x)score+=10+bit_width(x);
                if(!score){
                    cout<<"[\n";
                    auto steps=beam[k].steps;
                    steps.emplace_back(w,p);
                    for(auto &[v,t]:steps){
                        cout<<"  ["<<v<<", [";
                        for(int i=0;i<5;i++)cout<<(i?", ":"")<<t[i];
                        cout<<"]]"<<(&v==&steps.back().first?"\n":",\n");
                    }
                    cout<<"]\n";
                    return 0;
                }
                children.push_back({b,score,int(k),w,p});
            }while(next_permutation(p.begin(),p.end()));
        }
        sort(children.begin(),children.end());
        vector<Path> next;
        for(const auto &c:children){
            if(!next.empty()&&next.back().a==c.a)continue;
            next.push_back({c.a,beam[c.parent].steps});
            next.back().steps.emplace_back(c.weight,c.p);
            if(next.size()==width)break;
        }
        beam.swap(next);
    }
    return 1;
}
