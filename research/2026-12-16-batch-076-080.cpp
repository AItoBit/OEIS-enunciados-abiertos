// Exact Fermat compositeness witnesses. Compile with -lgmpxx -lgmp.
#include <gmpxx.h>
#include <iostream>
#include <cstdlib>
int main(int argc,char**argv){
 int B=argc>1?std::atoi(argv[1]):100;
 for(int p=2;p<=B;++p){
   bool prime=true;for(int q=2;q*q<=p;++q)if(p%q==0){prime=false;break;}
   if(!prime)continue;
   for(int d=p;d<=B;d*=p){
     if(d<=2)continue;
     mpz_class b,N=1,z=1,R,e,base;
     mpz_ui_pow_ui(b.get_mpz_t(),10,d);
     for(int j=1;j<p;++j){z*=b;N+=z;}
     e=N-1;
     int witness=0;
     for(int a:{2,3,5,7,11}){base=a;mpz_powm(R.get_mpz_t(),base.get_mpz_t(),e.get_mpz_t(),N.get_mpz_t());if(R!=1){witness=a;break;}}
     std::cout<<d<<" "<<p<<" "<<witness<<std::endl;
   }
 }
}
