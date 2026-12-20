#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int main(){const int N=1000000,B=16000000;
 vector<bool> prime(B+1,true);prime[0]=prime[1]=false;
 for(int p=2;p<=B/p;++p)if(prime[p])for(int j=p*p;j<=B;j+=p)prime[j]=false;
 vector<int> ps;for(int p=2;p<=B;++p)if(prime[p])ps.push_back(p);assert(ps.size()>N+1);
 int pi=1,total=0,newdrops=0,last=0,maxdrop=0;
 for(int n=2;n<=N;++n){int pinext=pi+prime[n+1];int a=ps[n-1]/pi,b=ps[n]/pinext;
  if(a>b){assert(prime[n+1]);assert(ps[n]<(long long)(pi+1)*a);++total;if(n>100000)++newdrops;last=n;maxdrop=max(maxdrop,a-b);}else if(prime[n+1])assert(ps[n]>=(long long)(pi+1)*a);
  pi=pinext;
 }
 cout<<"N="<<N<<" drops="<<total<<" new_drops="<<newdrops<<" last="<<last<<" max_drop="<<maxdrop<<"\n";
}
