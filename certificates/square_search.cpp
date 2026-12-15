// Finite witnesses for A261876.conjecture_1 and A280831.conjecture on 8k+7.
// Build: c++ -std=c++17 -O3 square_search.cpp -o check && ./check
#include <cstdint>
#include <cmath>
#include <iostream>
#include <vector>
using i64 = std::int64_t;

bool square1024[1024], square15015[15015];
bool square(i64 x) {
    if (!square1024[x % 1024] || !square15015[x % 15015]) return false;
    i64 r = static_cast<i64>(std::sqrt(static_cast<double>(x)));
    while (r*r > x) --r;
    while ((r+1)*(r+1) <= x) ++r;
    return r*r == x;
}

void check(i64 limit, bool first) {
    // All coordinates are positive and none is divisible by 4, since 7 mod 8
    // forces the four square residues to be 1,1,1,4. The coefficients below
    // give a bound 21*limit^2 or 1681*limit^2, each within signed 64 bits.
    std::vector<bool> represented(limit+1);
    for (i64 x = 1; x*x <= limit; ++x) if (x%4)
    for (i64 y = 1; x*x+y*y <= limit; ++y) if (y%4)
    for (i64 z = 1; x*x+y*y+z*z <= limit; ++z) if (z%4) {
        i64 n = x*x+y*y+z*z;
        if (n%8 != 3 && n%8 != 6) continue;
        // A261876's (x,y,z,w) is our (z,x,y,w).
        i64 v = first ? x*y*(7*x*x+9*y*y+5*z*z) : x*x*x*x+1680*y*y*y*z;
        if (square(v))
            for (i64 w=1; n+w*w<=limit; ++w)
                if ((n+w*w)%8 == 7) represented[n+w*w]=true;
    }
    for (i64 i=7;i<=limit;i+=8)
        if (!represented[i]) throw std::runtime_error(std::to_string(i));
    std::cout << (first ? "A261876" : "A280831") << " all 8k+7 through " << limit << std::endl;
}
int main() {
    for(int i=0;i<1024;++i) square1024[i*i%1024]=true;
    for(int i=0;i<15015;++i) square15015[i*i%15015]=true;
    check(16'000'000,true);
    check(1'000'000,false);
}
