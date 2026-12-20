#include <gmpxx.h>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <string>
using namespace std;
// The logarithm is just a starting guess. All boundaries are verified by integer arithmetic.
int main(int argc,char** argv){
 unsigned long D=argc>1?stoul(argv[1]):20000;
 unsigned long len=0,modpass=0,found=0,minGap=~0UL;
 mpz_class lo=10;
 for(unsigned long d=2;d<=D;d++,lo*=10){
  unsigned long k=max(1UL,(unsigned long)ceill((d-1)*logl(10)/logl(d)));
  mpz_class v;mpz_ui_pow_ui(v.get_mpz_t(),d,k);
  while(v<lo){v*=d;++k;}
  while(k>1 && v/d>=lo){v/=d;--k;}
  assert(v>=lo && v/d<lo);
  mpz_class hi=lo*10;
  for(;v<hi;v*=d,++k){
   ++len; if(mpz_fdiv_ui(v.get_mpz_t(),9)!=k%9)continue;
   ++modpass; string s=v.get_str();assert(s.size()==d);
   unsigned long sum=0;for(char c:s)sum+=c-'0';
   if(sum==k){++found;cout<<"FIXED d="<<d<<" k="<<k<<" n="<<s<<"\n";assert(d==2 && k==5);}
   if(d>2) minGap=min(minGap,sum>k?sum-k:k-sum);
  }
 }
 cout<<"D="<<D<<" length_candidates="<<len<<" mod9_candidates="<<modpass<<" fixed_d_ge_2="<<found<<" min_abs_gap_after_mod9_d_ge_3="<<minGap<<"\n";
}
