// Exercise the row projection on the support known to contain the witness.
#define main full_sweep_main
#include "../solver/audit.cpp"
#undef main
int main(int argc, char** argv){
    for(auto &row:M)for(int &x:row)cin>>x;
    int n=0;
    for(int m=atoi(argv[1]);m;m&=m-1){
        int f=countr_zero((unsigned)m);
        u[n]=f/4;v[n]=f%4+(f%4>=f/4);n++;
    }
    multiplicities(n,N-n,0);
    return 0;
}
