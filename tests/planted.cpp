// Invoke the very same enumeration for the projected support of a planted solution.
#define main normal_entry
#include "../solver/search.cpp"
#undef main
int main(int argc,char **argv){
    for(auto &row:A)for(auto &x:row)cin>>x;
    int mask=atoi(argv[1]);
    for(int w=mask;w;w&=w-1){
        int f=__builtin_ctz(w),u=f/4,v=f%4;v+=v>=u;
        support[sizeS++]={u,v};
    }
    expand(0,0);
    return 1;
}
