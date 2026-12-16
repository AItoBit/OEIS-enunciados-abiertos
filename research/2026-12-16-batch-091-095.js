// OEIS rows 91–95. Run with Node.js. All integer operations are below 2^53.
function experiment(){
function sieve(N){const a=new Uint8Array(N+1);a.fill(1,2);for(let p=2;p*p<=N;p++)if(a[p])for(let q=p*p;q<=N;q+=p)a[q]=0;return a}
function check(v){if(!v)throw Error("check failed")}
const A=sieve(12000000), P=[];for(let i=2;i<A.length;i++)if(A[i])P.push(i);
let N=1200;check(P.length>=N*(N+1)/2-1);
const small=P.filter(p=>p<500),r=small.map(()=>1),fac91=new Map();
for(let n=2;n<=N;n++){const t=n*(n+1)/2-1;for(let j=0;j<small.length;j++){let p=small[j],b=1;for(let i=t-n;i<t;i++)b=b*P[i]%p;r[j]=(b-r[j]+p)%p;if(n>=4&&r[j]===0&&!fac91.has(n))fac91.set(n,p)}}
const even91=[...fac91].filter(([n])=>n%2===0);
let maxSteps=0,maxStart=0,unresolved=[];
for(let n=1;n<=1000;n++){let x=n,hit=false;for(let j=1;j<=200000;j++){let s=0;for(let t=x;t;t=Math.floor(t/10))s+=t%10;x+=s;if(x%n===0){hit=true;if(j>maxSteps){maxSteps=j;maxStart=n}break}}if(!hit)unresolved.push(n)}
const A93=sieve(40000000), best={};
for(let x=210;x*12<=40000000;x+=210){let i=1;while(i<=12&&A93[i*x-1])i++;for(let n=8;n<i;n++)if(!(n in best))best[n]=x-1;}
for(const [n,k] of Object.entries(best))for(let i=1;i<=+n;i++)check(A93[i*(k+1)-1]);
N=100000;const fac94=new Map(),classes=[];
for(const p of P){if(p>=20000)break;const seen=new Int32Array(p);seen.fill(-1);let a=1,j=0;while(seen[a]===-1){seen[a]=j++;a=(a*a+2)%p}const start=seen[a],period=j-start,z=seen[0];if(z===-1)continue;let fresh=0;const end=z>=start?N:z;for(let n=z;n<=end;n+=period)if(n>=5&&!fac94.has(n)){fac94.set(n,p);fresh++}if(fresh)classes.push([p,z,z>=start?period:0,fresh])}
const miss=[];for(let n=5;n<=N;n++)if(!fac94.has(n)&&miss.length<20)miss.push(n);
let maxP=0,maxN=0,tot=0;N=5000000;
for(let n=4;n<=N;n++){let found=false;for(let i=1;P[i]<n;i++){const p=P[i],q=2*n+1-2*p;if(A[q]){found=true;tot+=i;if(p>maxP){maxP=p;maxN=n}break}}check(found)}
return {row91:{limit:1200,evenCertified:even91.length,oddCertifiedByParity:599,evenUncovered:Array.from({length:599},(_,i)=>4+2*i).filter(n=>!fac91.has(n)).slice(0,20)},row92:{checked:1000,unresolved,maxSteps,maxStart},row93:{limitMultiplier:Math.floor(40000000/12/210)*210,witnesses:best},row94:{limit:100000,certified:fac94.size,firstUncovered:miss,classes},row95:{limitN:N,checked:N-3,maxP,maxN,checks:tot,q:2*maxN+1-2*maxP}}
}
console.log(JSON.stringify(experiment(), null, 2));
