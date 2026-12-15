// Count sorted four-square decompositions, then restore order including ties.
// Independent of verify_261876.py and of any representation-count formula.
// c++ -std=c++17 -O3 crosscheck_261876.cpp -o check261 && ./check261
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>

using U = std::uint64_t;
bool square(U v) {
    U r = static_cast<U>(std::sqrt(static_cast<double>(v)));
    while (r*r > v) --r;
    while ((r+1)*(r+1) <= v) ++r;
    return r*r == v;
}

void check(int n, int A, int B, int C, U expected) {
    // All coordinates are below 1000, and the radicand is below 2^48.
    if (!(0 < n && n < 1000000 && 0 < A && 0 < B && 0 < C && A+B+C < 200))
        throw std::invalid_argument("out of range");
    std::array<int,1000000> root;
    std::fill(root.begin(), root.end(), -1);
    for (int d=0; d*d<=n; ++d) root[d*d]=d;
    U unordered=0, ordered=0, hits=0;
    for (int a=0; 4*a*a<=n; ++a) {
        int n1=n-a*a;
        for (int b=a; 3*b*b<=n1; ++b) {
            int n2=n1-b*b;
            for (int c=b; 2*c*c<=n2; ++c) {
                int d=root[n2-c*c];
                if (d<0) continue;
                if (d<c) throw std::logic_error("order");
                ++unordered;
                std::array<U,4> v{U(a),U(b),U(c),U(d)};
                do {
                    auto [x,y,z,w] = v;
                    if (x*x+y*y+z*z+w*w != U(n)) throw std::logic_error("sum");
                    ++ordered;
                    hits+=square(x*y*(A*x*x+B*y*y+C*z*z));
                } while (std::next_permutation(v.begin(),v.end()));
            }
        }
    }
    std::cout << n << " sorted=" << unordered << " ordered=" << ordered
              << " hits=" << hits << '\n';
    if (ordered!=expected || hits!=0) throw std::logic_error("cross-check failed");
}

int main() {
    check(56271,42,98,14,37516);
    check(80519,42,98,14,40848);
    check(867711,42,98,14,656320);
    check(822335,18,38,18,496920);
}
