#include <cstdint>
#include <iostream>
#include <vector>
#include <cstdlib>
#include <cassert>
using u64=std::uint64_t; using u128=__uint128_t;
int main(int argc,char**argv){
 const int lim=argc>1?std::atoi(argv[1]):30000;
 const int low=argc>2?std::atoi(argv[2]):5;
 assert(lim>=5 && lim<=1000000 && low>=5 && low<lim);
 std::vector<bool> prime(lim,true);prime[0]=prime[1]=false;
 for(int i=2;i<= (lim-1)/i;++i)if(prime[i])for(int j=i*i;j<lim;j+=i)prime[j]=false;
 u64 scanned=0,pc=0,roots=0,hits=0; std::vector<u64> inv(lim);
 for(int p=low;p<lim;++p)if(prime[p]){
  ++pc; const u64 pp=u64(p)*p, M=pp*p;u64 R=0;inv[1]=1;
  for(int j=1;j<p;++j){
   if(j>1){const u64 rem=M%j;assert(rem>0 && rem<(u64)j);inv[j]=M-(u128(M/j)*inv[rem])%M;}
   R=(R+u64(u128(inv[j])*inv[j]%M))%M;++scanned;
   if(R%pp==0){++roots;std::cout<<"ROOT "<<p<<' '<<j<<' '<<R<<'\n'; if(!R){++hits;std::cout<<"HIT "<<p<<' '<<j<<'\n';}}
  }
 }
 std::cout<<"TOTAL primes "<<pc<<" roots "<<roots<<" hits "<<hits<<" residues "<<scanned<<'\n';
}
