// Exact trial division, no probabilistic primality tests.
#include <cassert>
#include <iostream>
#include <vector>
using U=unsigned long long;
using W=__uint128_t;
int main(){
 std::vector<unsigned> primes;
 for(unsigned i=2;i<=65536;++i){bool ok=true; for(unsigned p:primes){if(p*p>i)break;if(i%p==0){ok=false;break;}}if(ok)primes.push_back(i);}
 auto isprime=[&](U x){if(x<2)return false; assert(x<(1ULL<<32));for(U p:primes){if(p*p>x)break;if(x%p==0)return false;}return true;};
 U record=0,record_n=0,tries=0;
 U max_n=1000000;
 for(U n=1;n<=max_n;++n){
  U k=1;while(!isprime(n*k+1)){++k;++tries;}++tries;
  if(k>record){record=k;record_n=n;}
  if(n>1)assert(k<n);
  W t=k-1; assert(t*t*t*t<W(n)*n*n);
 }
 std::cout<<"All n=1.."<<max_n<<" satisfy row 30; n>1 satisfy row 29; record k="<<record<<" first n="<<record_n<<"; primality calls="<<tries<<"\n";
}
