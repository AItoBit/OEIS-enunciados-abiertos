// Independent exact checks of the three counterexamples by Dev Pratap Singh.
// https://github.com/google-deepmind/formal-conjectures/pull/8359
// c++ -O3 -std=c++17 -fopenmp verify_234360.cpp -lgmpxx -lgmp -o verify
// ./verify 4 1 3   (the last case can take a long time).
#include <gmpxx.h>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

int phi(int m) {
    int t = m;
    for (int p = 2; p*p <= m; ++p) {
        if (m % p != 0) continue;
        t -= t/p;
        do { m /= p; } while (m % p == 0);
    }
    return m == 1 ? t : t - t/m;
}
int main(int argc, char **argv) {
    if (argc < 2) throw std::invalid_argument("specify conjectures 1, 3 or 4");
    mpz_class product;
    mpz_primorial_ui(product.get_mpz_t(), 100000);
    for (int a=1; a<argc; ++a) {
        int c=std::stoi(argv[a]);
        int n=(c==1 ? 4722 : c==3 ? 7588 : c==4 ? 3998 : 0);
        if (!n) throw std::invalid_argument("bad conjecture");
        int nonsquare=0, factor=0, fermat=0;
        #pragma omp parallel for schedule(dynamic, 1) reduction(+:nonsquare,factor,fermat)
        for (int k=1; k<n; ++k) {
            mpz_class z, d, p;
            mpz_ui_pow_ui(z.get_mpz_t(), k+1, phi(n-k));
            if (c==1) p=z+k;
            if (c==3) p=k*z+1;
            if (c==4) {
                z *= k*k;
                if (!mpz_perfect_square_p(z.get_mpz_t())) { ++nonsquare; continue; }
                mpz_sqrt(p.get_mpz_t(), z.get_mpz_t());
                --p;
            }
            if (p<=2) std::abort();
            mpz_gcd(d.get_mpz_t(), p.get_mpz_t(), product.get_mpz_t());
            if (d>1 && d<p) { ++factor; continue; }
            if (d==p) {
                // All prime factors are in the primorial, each to exponent one.
                for (int t=2; t<=100000 && t<p; ++t)
                    if (mpz_divisible_ui_p(p.get_mpz_t(), t)) { d=t; break; }
                if (d>1 && d<p) { ++factor; continue; }
            }
            mpz_class b=2, e=p-1;
            mpz_powm(d.get_mpz_t(), b.get_mpz_t(), e.get_mpz_t(), p.get_mpz_t());
            if (d==1) { std::cerr << "unresolved k=" << k << std::endl; std::abort(); }
            ++fermat; // p > 2 and 2^(p-1) != 1 mod p, so p cannot be prime.
        }
        if (nonsquare + factor + fermat != n-1) std::abort();
        std::cout << c << " n=" << n << " nonsquare=" << nonsquare << " divisor=" << factor
                  << " Fermat=" << fermat << " checked=" << n-1 << std::endl;
    }
}
