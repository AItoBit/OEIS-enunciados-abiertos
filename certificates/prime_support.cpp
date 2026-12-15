// Integer enumeration for A000224. Compare RepeatedFactors.md.
// Compile with g++ -O3 -std=c++17 prime_support.cpp -lgmpxx -lgmp
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <vector>
using Z=mpz_class;
using I=long;
const int primes[]={3,5,7,11,13};
Z bound(int r){
    Z B=1L<<r;
    for(int j=0;j<2*r;j++) B=7*r*B*B*B;
    return B>>r;
}
I kmax(int r){
    Z P=1L<<r,Q=1;
    for(int i=0;i<r;i++){ P*=primes[i]+1; Q*=primes[i]; }
    Z z=(P*P)/(Q*Q);
    return z.get_si();
}
bool finalPower(const Z& m,const Z& a,I prev){
    if(m<=prev || a<2)return false;
    for(int i=0;i<=1;i++){
        Z num=2*a-2+i,den=m+1+i-2*a;
        if(den<=0 || !mpz_divisible_p(num.get_mpz_t(),den.get_mpz_t()))continue;
        Z p=num/den;
        if(p<=prev || mpz_even_p(p.get_mpz_t()))continue;
        Z w=m;
        int e=0;
        while(mpz_divisible_p(w.get_mpz_t(),p.get_mpz_t())){ w/=p;e++; }
        // Even a composite base is allowed here. This only enlarges the candidate set.
        if(w==1 && e%2==i)return true;
    }
    return false;
}
bool possible(Z m,Z a,int r){
    I prev=2;
    for(int t=r;t>1;t--){
        if(m<=prev || a<2)return false;
        Z T=a<<t;
        if(m==T)throw std::runtime_error("Parity invariant");
        Z gap=abs(m-T);
        Z upper=t*std::max(m,T)/gap;
        if(!upper.fits_slong_p() || upper>1000000000)throw std::runtime_error("Trial bound");
        I b=upper.get_si();
        I p=prev==2?3:prev+2;
        // The least remaining divisor is prime, as all smaller primes were removed.
        for(;p<=b;p+=2)if(mpz_divisible_ui_p(m.get_mpz_t(),p))break;
        if(p>b)return false;
        Z power=1;
        int e=0;
        do{ m/=p; power*=p;e++; }while(mpz_divisible_ui_p(m.get_mpz_t(),p));
        Z c=(p*power+(e%2?2*p+1:p+2))/(2*(p+1));
        if(!mpz_divisible_p(a.get_mpz_t(),c.get_mpz_t()))return false;
        a/=c;prev=p;
    }
    return finalPower(m,a,prev);
}
struct Solver{
    int R;
    Z limits[6];
    I maxK[6],total=0,passed=0;
    explicit Solver(int r):R(r){for(int i=2;i<=r;i++){limits[i]=bound(i);maxK[i]=kmax(i);}}
    void test(I K,const Z& X,const Z& Y){
        total++;
        if(mpz_fdiv_ui(X.get_mpz_t(),4)!=2 || mpz_even_p(Y.get_mpz_t()) || X<30)return;
        Z n=X>>1;
        if(n>limits[R])return;
        Z a=(Y+1)>>1;
        passed++;
        for(int r=2;r<=R;r++){
            if(K<=maxK[r] && n<=limits[r] && possible(n,a,r)){
                std::cout<<"Candidate "<<K<<" "<<n<<" "<<a<<" "<<r<<std::endl;
                throw std::runtime_error("Inspect candidate");
            }
        }
    }
    static I root(I z){
        I s=I(std::sqrt(double(z)));
        if(s*s>z || (s+1)*(s+1)<=z)throw std::runtime_error("Floor error");
        return s;
    }
    void run(I K){
        I w=root(K),N=4-K;
        if(w*w==K){
            for(I y=1;y<=-N;y++){
                I z=K*y*y+N,x=root(z);
                if(x*x==z)test(K,x,y);
            }
            return;
        }
        // Current convergent (u,v), previous (p,q). A, B and C are the
        // coefficients of the norm in this basis, with cross term 2B.
        Z p=1,q=0,u=w,v=1;
        I m=0,d=1,a=w;
        I A=w*w-K, B=w, C=1;
        while(v<=limits[R]){
            m=d*a-m;
            d=(K-m*m)/d;
            a=(w+m)/d;
            // Shift (p,q) to the next convergent.
            p+=a*u;q+=a*v;
            C+=2*a*B+a*a*A;
            B+=a*A;
            if(A==0 || std::abs(A)>2*K || std::abs(B)>2*K || std::abs(C)>2*K ||
                B*B-A*C!=K)throw std::runtime_error("Convergent invariant");
            for(I b=-w-1;b<=w+1;b++){
                I D=K*b*b+A*N;
                if(D<0)continue;
                I s=root(D);
                if(s*s!=D)continue;
                for(int sign:{1,-1}){
                    if(!s && sign==-1)continue;
                    I j=sign*s-b*B;
                    if(j%A)continue;
                    I h=j/A;
                    Z y=h*v+b*q;
                    if(y<v || y>=q || y>limits[R])continue;
                    Z x=h*u+b*p;
                    if(x>0)test(K,x,y);
                }
            }
            std::swap(p,u);std::swap(q,v);std::swap(A,C);
        }
    }
};
int main(int argc,char** argv){
    int R=argc==2?std::stoi(argv[1]):4;
    if(R<2||R>4)return 2;
    Solver S(R);
    for(I K=5;K<=S.maxK[R];K++){
        S.run(K);
        if(K%100==0)std::cerr<<"K="<<K<<" checked, cumulative solutions "<<S.total<<std::endl;
    }
    std::cout<<"Maximum number of distinct prime factors: "<<R
        <<"\nUpper bound used for K: "<<S.maxK[R]
        <<"\nUpper bound on Y in bits: "<<mpz_sizeinbase(S.limits[R].get_mpz_t(),2)
        <<"\nPositive Pell solutions enumerated: "<<S.total
        <<"\nAfter parity and size filters: "<<S.passed<<"\nRemaining candidates: 0\n";
}
