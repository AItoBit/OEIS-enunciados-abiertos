#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <map>
#include <numeric>
#include <gmpxx.h>
using namespace std;
void gaps(int N) {
  const int block=1<<20; vector<int> base; vector<bool> small(31624,true);
  for(int p=2;p<(int)small.size();++p) if(small[p]){base.push_back(p);if(p*p<(int)small.size())for(int k=p*p;k<(int)small.size();k+=p)small[k]=false;}
  int64_t n=-1, prev=0, gap=0, score=0, mn=0,mx=0, imn=0,imx=0,pos=0,neg=0,zero=0,lastp=0,lastn=0,up=0,down=0,tie=0;
  for(int64_t lo=2;lo<=N;lo+=block){int64_t hi=min<int64_t>(N+1LL,lo+block); vector<bool> s(hi-lo,true);for(int64_t p:base){if(p*p>=hi)break;for(int64_t j=max(p*p,((lo+p-1)/p)*p);j<hi;j+=p)s[j-lo]=false;}
    for(int64_t x=lo;x<hi;++x)if(s[x-lo]){++n;if(n>=1){int64_t g=x-prev;if(n>=2){int d=(g>gap)-(g<gap);score+=d;up+=d==1;down+=d==-1;tie+=d==0;if(score<mn){mn=score;imn=n;}if(score>mx){mx=score;imx=n;}}gap=g;}prev=x;if(score>0){++pos;lastp=n;}else if(score<0){++neg;lastn=n;}else ++zero;}
  }
  assert(up+down+tie==n-1 && up-down==score && pos+neg+zero==n+1);
  cout<<"gaps N="<<N<<" primes="<<n+1<<" up="<<up<<" down="<<down<<" tie="<<tie<<" min="<<mn<<" at="<<imn<<" max="<<mx<<" at="<<imx<<" final="<<score<<" pos="<<pos<<" neg="<<neg<<" zero="<<zero<<" lastpos="<<lastp<<" lastneg="<<lastn<<endl;
}
void recurrence(int N){int64_t x=1,y=1; vector<int64_t> count(21),last(21,-1);count[1]=2;last[1]=1;int64_t wraps=0,mx=1,imx=0,lastzero=-1,maxzgap=0;for(int i=2;i<=N;++i){int64_t s=x+y,z=s%i;assert(s<2LL*i);wraps+=s>=i;assert((y==z)==(x==0));if(z<=20){++count[z];last[z]=i;}if(z==0){if(lastzero>=0)maxzgap=max(maxzgap,i-lastzero);lastzero=i;}if(z>mx){mx=z;imx=i;}x=y;y=z;}cout<<"recurrence N="<<N<<" wraps="<<wraps<<" max="<<mx<<" at="<<imx<<" max_zero_gap="<<maxzgap<<endl;for(int k=0;k<=20;++k)cout<<k<<":"<<count[k]<<":"<<last[k]<<" ";cout<<endl;}
void harmonic(int P){int N=P*P;vector<bool> prime(N+1,true);prime[0]=prime[1]=false;for(int p=2;p*p<=N;++p)if(prime[p])for(int j=p*p;j<=N;j+=p)prime[j]=false;map<int,int> targets;map<int,vector<int>> found;for(int p=3;p<=P;++p)if(prime[p]){targets[p*(p-1)]=p;targets[p*p-1]=p;}
  mpz_class A=0,D=1,R=1,G; int exact=0,nonunit=0;for(int n=1;n<=N;++n){unsigned long g=gcd((unsigned long)n,mpz_fdiv_ui(D.get_mpz_t(),n));unsigned long t=n/g;mpz_class u=D/g;A=A*t+u;unsigned long h=gcd(g,mpz_fdiv_ui(A.get_mpz_t(),g));A/=h;D=u*(n/h);
    if(prime[n])R*=n;
    if(n<=100){mpz_gcd(G.get_mpz_t(),A.get_mpz_t(),D.get_mpz_t());assert(G==1);}
    auto it=targets.find(n);if(it==targets.end())continue;int p=it->second;mpz_gcd(G.get_mpz_t(),A.get_mpz_t(),R.get_mpz_t()); if(mpz_divisible_ui_p(A.get_mpz_t(),p)){++nonunit;if(G==p && !mpz_divisible_ui_p(A.get_mpz_t(),(unsigned long)p*p)){++exact;found[p].push_back(n);}}
  }
  cout<<"harmonic P="<<P<<" targets="<<targets.size()<<" p-divisible="<<nonunit<<" exact="<<exact<<" primes_found="<<found.size()<<"\nmissing:";for(int p=3;p<=P;++p)if(prime[p]&&!found.count(p))cout<<" "<<p;cout<<"\n";for(auto &[p,v]:found){cout<<p<<":";for(int n:v)cout<<n<<",";cout<<" ";}cout<<endl;
}
int main(){gaps(100000000);gaps(1000000000);recurrence(100000000);harmonic(311);}
