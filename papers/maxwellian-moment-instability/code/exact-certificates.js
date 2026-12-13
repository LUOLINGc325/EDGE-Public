// Exact rational finite diagnostics. Run: node code/exact-certificates.js
const result = (() => {
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}const d=gcd(a,b);return [a/d,b/d];}
function add(x,y){return Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);}
function mul(x,y){return Q(x[0]*y[0],x[1]*y[1]);}
function neg(x){return [-x[0],x[1]];}
function inv(x){return Q(x[1],x[0]);}
function serial(x){return {numerator:x[0].toString(),denominator:x[1].toString()};}
function approx(x){return Number(x[0])/Number(x[1]);}
function resolventAtImaginary(m,b){let q=inv(b),dq=neg(mul(q,q));for(let j=m-2;j>=0;j--){const a=Q(j+1);const next=inv(add(b,mul(a,q)));const dnext=neg(mul(add(Q(1),mul(a,dq)),mul(next,next)));q=next;dq=dnext;}return {q,H:dq};}
function jacobiMoments(m){let vec=Array(m).fill(0n);vec[0]=1n;const out=[1n];for(let power=1;power<=2*m;power++){const next=Array(m).fill(0n);for(let i=0;i<m;i++){if(i+1<m)next[i]+=vec[i+1];if(i>0)next[i]+=BigInt(i)*vec[i-1];}vec=next;out.push(vec[0]);}return out;}
function gaussianMoment(k){if(k%2)return 0n;let x=1n;for(let i=1;i<k;i+=2)x*=BigInt(i);return x;}
const checks=[];
for(const m of [2,4,16,36,64]){const n=m-1;const root=Math.sqrt(m);const b=m===2?Q(1,2):Q(1,2*root);const r=resolventAtImaginary(m,b);const growth2=mul(mul(b,b),r.H);const moments=jacobiMoments(m);for(let j=0;j<2*m;j++)if(moments[j]!==gaussianMoment(j))throw Error("moment mismatch "+m+" "+j);if(r.H[0]<=0n)throw Error("no imaginary unstable root");const scaled4=mul(Q(n),mul(growth2,growth2));checks.push({nodes:m,matched_order:2*m-1,n,b:serial(b),H:serial(r.H),growth_squared:serial(growth2),n_growth_fourth:serial(scaled4),gamma_diagnostic:Math.sqrt(approx(growth2)),wave_number_diagnostic:Math.sqrt(approx(r.H)),n_quarter_gamma_diagnostic:n**.25*Math.sqrt(approx(growth2)),exact_checks:{moment_orders_checked:2*m,all_moments_exact:true,H_positive:true,n_growth_fourth_ge_9_over_10000:scaled4[0]*10000n>=9n*scaled4[1]},next_even_moment_defect:(gaussianMoment(2*m)-moments[2*m]).toString()});}
const algebra={
tail_h_negative_at_3_over_4:serial(Q(-112,625)),
tail_net_upper_at_q_half:serial(add(mul(Q(1,2),Q(-112,625)),Q(1,16))),
central_endpoint_integer_comparison:(84n*491520000000000n<7n**20n),
central_left:(84n*491520000000000n).toString(),
central_right:(7n**20n).toString()
};
if(!algebra.central_endpoint_integer_comparison||BigInt(algebra.tail_net_upper_at_q_half.numerator)>=0n)throw Error("constant failure");
return ({language:"JavaScript ES2020 BigInt",kind:"exact_rational_certificate",scope:"finite Gauss-Hermite resolvent and algebraic constants; not a proof of the asymptotic theorem",checks,algebra});
})();
console.log(JSON.stringify(result, null, 2));
