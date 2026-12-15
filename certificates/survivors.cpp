// Exhaustive finite search on the 31 pairs in A228425.5.
// Uses deterministic Miller-Rabin bases for uint64_t and exact products in 128 bits.
// The largest input is 10^6 and the largest candidate is less than 10^14.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <algorithm>
#include <utility>
#include <array>
using U = std::uint64_t;
using Wide = __uint128_t;
U product(U x,U y,U d){return Wide(x)*y%d;}
U power(U a,U n,U d){
    U r=1;
    for(; n; n>>=1,a=product(a,a,d))
        if(n&1) r=product(r,a,d);
    return r;
}
bool prime(U n){
    if(n<2) return false;
    for(U q:{2,3,5,7,11,13,17,19,23,29,31,37,41,43})
        if(n%q==0) return n==q;
    U d=n-1;
    unsigned s=0;
    while(!(d&1)) {++s;d>>=1;}
    for(U a:{2,325,9375,28178,450775,9780504,1795265022}){
        if(a%n==0) continue;
        U r=power(a%n,d,n);
        if(r==1||r==n-1) continue;
        for(unsigned j=1;j<s&&r!=n-1;j++) r=product(r,r,n);
        if(r!=n-1) return false;
    }
    return true;
}
U poly(U k,U x){return (k-2)*x*(x-1)/2+x;}
int main(int argc,char** argv){
    const U B=argc==2?std::strtoull(argv[1],nullptr,10):100000;
    if(B<2||B>1000000) return 2;
    constexpr std::pair<U,U> pairs[]{
        {3,4},{3,6},{3,28},{3,46},{3,52},{3,82},{3,88},
        {4,7},{4,15},{4,25},{4,27},{4,37},{4,43},{4,63},{4,67},{4,97},
        {6,25},{6,43},{6,73},{7,10},{7,18},{7,100},
        {10,15},{10,19},{10,27},{10,37},{10,55},{10,75},{10,79},{10,87},{10,99}};
    static_assert(std::size(pairs)==31);
    std::cout << "k,m,upper_n,verified,max_first_x,first_n_at_max,prime_at_max\n";
    for(auto [k,m]:pairs){
        U best=0,where=0,p=0;
        for(U n=2;n<=B;n++){
            U x=1;
            for(;x<n;x++){
                U v=poly(k,x)+poly(m,n-x);
                if(prime(v)){
                    if(x>best){best=x;where=n;p=v;}
                    break;
                }
            }
            if(x==n){
                std::cerr<<"No split for k="<<k<<" m="<<m<<" n="<<n<<std::endl;
                return 1;
            }
        }
        std::cout<<k<<','<<m<<','<<B<<','<<B-1<<','<<best<<','<<where<<','<<p<<std::endl;
    }
}
