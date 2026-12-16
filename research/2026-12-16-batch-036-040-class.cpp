#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int main(){
 const int B=2383747, H=100;
 vector<unsigned char> sf(B+1,1),fund(B+1,0);
 sf[0]=0;
 for(int p=2;p*p<=B;p++) if(sf[p]) for(int j=p*p;j<=B;j+=p*p) sf[j]=0;
 for(int d=3;d<=B;d++) fund[d]=(d%4==3 && sf[d])||(d%4==0 && sf[d/4] && ((d/4)%4==1||(d/4)%4==2));
 vector<int> h(B+1);
 for(int a=1;3*a*a<=B;a++) for(int b=0;b<=a;b++) {
  int d=4*a*a-b*b;
  for(int c=a;d<=B;c++,d+=4*a) if(fund[d]) h[d]+= (b==0||b==a||c==a)?1:2;
 }
 vector<int> cnt(H+1),rad(H+1),mag(H+1),odd(H+1),even(H+1);
 for(int d=3;d<=B;d++) if(fund[d]){
  assert(h[d]>0);
  int n=h[d]; if(n>H)continue;
  cnt[n]++; rad[n]=max(rad[n],d%4==0?d/4:d); mag[n]=d;
  (d%2?odd:even)[n]=d;
 }
 int total=0;cout<<"h,count,maxrad,maxabs,maxodd,maxeven\n";
 for(int n=1;n<=H;n++){
  total+=cnt[n]; assert(rad[n]==mag[n]&&rad[n]%24==19);
  if(n%2==0) assert(odd[n]>even[n]);
  if(n>1&&n%2) assert(even[n]==0);
  cout<<n<<","<<cnt[n]<<","<<rad[n]<<","<<mag[n]<<","<<odd[n]<<","<<even[n]<<"\n";
 }
 assert(total==42272);cerr<<"Total "<<total<<"\n";
}
