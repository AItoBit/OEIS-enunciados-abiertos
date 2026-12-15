// Finite audit for A182510 (rows 165 and 166).
// Run with g++ -std=c++20 -O3 -fsanitize=undefined probe_xor.cpp -o probe_xor
//
// Signed XOR agrees with the infinite two's-complement operation here.
// Write w = v - u + e where e = (v XOR n) - v. Its absolute value is at
// most n, since only bits set in n change. The impulse response for the
// unperturbed recurrence is periodic (1,1,0,-1,-1,0). Thus |a(n)| is at
// most 1 + sum_{k=2}^n k, less than 2^59 throughout this search.
#include <cstdint>
#include <iostream>

int main() {
    constexpr std::int64_t limit = 1'000'000'000;
    std::int64_t previous = 0, current = 1, excess = 1, zeros = 1;
    std::cout << "Zero indices: 0";
    for (std::int64_t n = 2; n <= limit; ++n) {
        const auto next = (current ^ n) - previous;
        if (next == 0) {
            std::cout << ' ' << n;
            ++zeros;
        }
        excess += (next > 0) - (next < 0);
        previous = current;
        current = next;
    }
    std::cout << "\nZeros through " << limit << ": " << zeros
              << "\nPositive count minus negative count: " << excess << '\n';
    return zeros == 8 && excess == 9 ? 0 : 1;
}
