#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
#include <limits>
using namespace std;
using u64=uint64_t;
// Exact trial division using all primes up to 50001. No probable-prime test.
int main(){
 constexpr int N=100000000;
 vector<bool> isp(N+1,true); isp[0]=isp[1]=false;
 for(int p=2;p<=N/p;++p)if(isp[p])for(int j=p*p;j<=N;j+=p)isp[j]=false;
 vector<int> small; for(int p=2;p<=50001;++p)if(isp[p])small.push_back(p);
 auto prime=[&](u64 x){if(x<=N)return bool(isp[x]);for(u64 p:small){if(p*p>x)return true;if(x%p==0)return false;}assert(x<=u64(50001)*50001);return true;};
 u64 lastn=0,mincount=0,maxoffset=0,maxtwin=0;
 for(u64 n=123;n<=50000;++n){
   u64 lo=n*n,hi=(n+1)*(n+1),p=lo+1; if(p%2==0)++p;
   bool found=false;for(;p+2<hi;p+=2){if(p%3!=2)continue;if(prime(p)&&prime(p+2)){found=true;break;}}
   if(!found){cout<<"A091591 missing "<<n<<"\n";++mincount;}else {lastn=n;if(p-lo>maxoffset){maxoffset=p-lo;maxtwin=n;}}
 }
 cout<<"A091591 range 123..50000, missing "<<mincount<<", last success "<<lastn<<", max first offset "<<maxoffset<<" at "<<maxtwin<<"\n";
 int prev=2,oldgap=0,n=0,score=0,minscore=0,maxscore=0,minidx=0,maxidx=0,minprime=2;
 int rise=0,fall=0,tie=0,shortscore=0,longscore=0,cross=0,firstgap=0;
 for(int p=3;p<=N;p+=2){if(!isp[p])continue;int g=p-prev;++n;
  if(n==1)firstgap=g;
  if(n>=2){int s=(g>oldgap)-(g<oldgap);score+=s;rise+=(s==1);fall+=(s==-1);tie+=(s==0);
   constexpr int T=20; if(g<=T&&oldgap<=T)shortscore+=s;else if(g>T&&oldgap>T)longscore+=s;else cross+=s;
   assert(cross==int(g>T)-int(firstgap>T));assert(score==shortscore+longscore+cross);
   if(score<minscore){minscore=score;minidx=n;minprime=p;}if(score>maxscore){maxscore=score;maxidx=n;}
  }
  if(n==261150){assert(p==3666581&&score==1);cout<<"A092243 witness n="<<n<<" p="<<p<<" score="<<score<<" rises="<<rise<<" falls="<<fall<<" ties="<<tie<<"\n";}
  prev=p;oldgap=g;
 }
 cout<<"A092243 final index "<<n<<" prime "<<prev<<" score "<<score<<" min "<<minscore<<" at "<<minidx<<" prime "<<minprime<<" max "<<maxscore<<" at "<<maxidx<<"\n";
 cout<<"A092243 threshold 20: short "<<shortscore<<" long "<<longscore<<" cross "<<cross<<"\n";
}
