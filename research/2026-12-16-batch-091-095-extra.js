// Verify published candidates with deterministic 64-bit Miller-Rabin bases.
// Source of candidates: https://sequencedb.net/s/A101779
// Deterministic bases: https://miller-rabin.appspot.com/
function verify(){
 const known=["2894219","407874179","214580145779","9448481062019","247236503934419","2545206711847799"];
 function pow(a,e,m){let r=1n;for(;e;e>>=1n,a=a*a%m)if(e&1n)r=r*a%m;return r}
 function prime(n){if(n<2n||n>=2n**64n)throw Error("outside certified range");for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n])if(n%p===0n)return n===p;let d=n-1n,s=0;while(d%2n===0n){d/=2n;s++}for(let a of [2n,325n,9375n,28178n,450775n,9780504n,1795265022n]){a%=n;if(a===0n)continue;let x=pow(a,d,n);if(x===1n||x===n-1n)continue;let ok=false;for(let j=1;j<s;j++){x=x*x%n;if(x===n-1n){ok=true;break}}if(!ok)return false}return true}
 const out=[];for(let i=0;i<known.length;i++){const k=BigInt(known[i]),n=i+8;for(let j=1;j<=n;j++)if(!prime(BigInt(j)*(k+1n)-1n))throw Error("failed");out.push([n,known[i]])}
 const p=593;let a=1;for(let n=0;n<24;n++)a=(a*a+2)%p;if(a!==0)throw Error("bad base");let cyc=[a];for(let j=0;j<5;j++){a=(a*a+2)%p;cyc.push(a)}if(a!==0)throw Error("bad period");
 const allowed=Array.from({length:30},(_,i)=>i).filter(i=>i%2===0&&i%3!==0&&[0,2].includes(i%5));
 return {knownPrimeTuples:out,verifiedTerms:out.reduce((s,[n])=>s+n,0),cycle593:cyc,allowedMod30:allowed}
}
console.log(JSON.stringify(verify(),null,2));
