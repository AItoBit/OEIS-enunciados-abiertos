// Exclude consecutive polygonal orders by finding a total with only composite sums.
// Build: g++ -O3 -std=c++17 consecutive_sieve.cpp -o consecutive_sieve
// Usage: ./consecutive_sieve 1000000000
// The largest allowed k is 10^12. All polygonal values for n <= 120 fit in uint64_t.
// A failed base-2 Fermat test certifies compositeness. Passing need not imply prime.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <array>

using U = std::uint64_t;
constexpr int N = 120;

static U polySum(U k, U x, U y) {
    return (k-2)*x*(x-1)/2 + (k-1)*y*(y-1)/2 + x + y;
}

static bool possible(U v) {
    for (U p : {2,3,5,7,11,13,17,19,23,29,31,37,41,43}) {
        if (v % p == 0) return v == p;
    }
    U a = 2, b = 1;
    for (U t = v - 1; t; t >>= 1) {
        if (t & 1) b = (__uint128_t(b) * a) % v;
        a = (__uint128_t(a) * a) % v;
    }
    return b == 1;
}

static bool possibleSum(U k, U n) {
    for (U x=1; x<n; ++x) if (possible(polySum(k,x,n-x))) return true;
    return false;
}

// For k >= 8 and n >= 3, every sum exceeds 7. Modulo 210 the sums depend
// only on k mod 210 because the consecutive factors are even before scaling.
static bool possibleClass(U r, U n) {
    for (U x=1; x<n; ++x)
        if (std::gcd(polySum(210+r,x,n-x), U(210)) == 1) return true;
    return false;
}

int main(int argc, char **argv) {
    U X = argc==2 ? std::strtoull(argv[1],nullptr,10) : 1000000000ULL;
    if (X < 100 || X > 1000000000000ULL) return 2;
    std::array<U,N+1> rejected{}, last{};
    std::vector<U> survivors;
    auto scan = [&](U k) {
        for (int n=3; n<=N; ++n) {
            if (!possibleSum(k,n)) {
                ++rejected[n];
                if (k>last[n]) last[n]=k;
                return;
            }
        }
        survivors.push_back(k);
    };
    for (U k=3; k<8; ++k) scan(k);
    std::cout << "Limit " << X << ". Surviving residues mod 210 for k >= 8:";
    for (U r=0; r<210; ++r) {
        U first = r<8 ? r+210 : r;
        int n=3;
        for (; n<=6; ++n) if (!possibleClass(r,n)) break;
        if (n<=6) {
            if (first<=X) {
                rejected[n] += 1+(X-first)/210;
                U k=first+(X-first)/210*210;
                if (k>last[n]) last[n]=k;
            }
            continue;
        }
        std::cout << " " << r << std::flush;
        for (U k=first; k<=X; k+=210) scan(k);
    }
    std::cout << "\nRejecting total, orders rejected at this stage, largest rejected order\n";
    U total=0;
    for (int n=3; n<=N; ++n) if (rejected[n]) {
        std::cout << n << " " << rejected[n] << " " << last[n] << "\n";
        total += rejected[n];
    }
    std::cout << "Rejected: " << total << ". Unexcluded:";
    for (auto k: survivors) std::cout << " " << k;
    std::cout << "\n";
    if (total + survivors.size() != X-2) return 3;
}
