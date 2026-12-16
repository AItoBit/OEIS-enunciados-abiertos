#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int main(){
 mpz_class f=1; int hit=0, min_tail=1000000, min_index=0;
 for(int k=0;k<=15000;k++){
   if(k) f*=k;
   auto s=f.get_str(); int c=count(s.begin(),s.end(),'6');
   if(c==24){cout<<"66 hit "<<k<<'\n';hit++;}
   if(k>=10000 && c<min_tail){min_tail=c;min_index=k;}
 }
 cout<<"66 range 0..15000 hits "<<hit<<" tail minimum "<<min_tail<<" at "<<min_index<<'\n';
 vector<int> d; for(int z=103;z;z/=3)d.push_back(z%3);
 int pal=0, div4=0;
 for(int i=0;i<=20000;i++){
   auto r=d; reverse(r.begin(),r.end()); while(r.size()>1&&r.back()==0)r.pop_back();
   if(d==r){cout<<"68 palindrome "<<i<<'\n';pal++;}
   int mod4=0; for(auto it=d.rbegin();it!=d.rend();it++)mod4=(3*mod4+*it)%4;
   if(i>=2){assert(mod4==0);div4++;}
   if(i==20000)break;
   int carry=0; vector<int> next; next.reserve(d.size()+1);
   for(size_t j=0;j<d.size();j++){int s=d[j]+d[d.size()-1-j]+carry;next.push_back(s%3);carry=s/3;}
   if(carry)next.push_back(carry);
   d=move(next);
 }
 cout<<"68 range 0..20000 palindromes "<<pal<<" div4 checks "<<div4<<" final digits "<<d.size()<<'\n';
}
