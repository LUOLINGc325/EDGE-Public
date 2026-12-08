"use strict";
/* Exact certificates for the multiport RC manuscript.
   No external packages; all determinant/rank arithmetic uses BigInt.
   Executed in the hosted V8 evaluator in this run.
   The last line is the standalone Node.js entry point, not a claim that Node ran here.
*/


function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a}
function rankBig(m){if(!m.length)return 0;let a=m.map(r=>r.map(BigInt));const n=a[0].length;let r=0;for(let j=0;j<n&&r<a.length;j++){let p=r;while(p<a.length&&a[p][j]===0n)p++;if(p===a.length)continue;[a[r],a[p]]=[a[p],a[r]];for(let i=r+1;i<a.length;i++){if(a[i][j]===0n)continue;let x=a[r][j],y=a[i][j],g=gcd(x,y);x/=g;y/=g;for(let k=j;k<n;k++)a[i][k]=a[i][k]*x-a[r][k]*y;let d=0n;for(let k=j+1;k<n;k++)d=gcd(d,a[i][k]);if(d>1n)for(let k=j+1;k<n;k++)a[i][k]/=d;}r++;}return r}
function makeA(n,edges,weights,root=0,ground=1){let a=Array.from({length:n},()=>Array(n).fill(0));edges.forEach(([i,j],k)=>{let g=weights?.[k]??1;a[i][i]+=g;a[j][j]+=g;a[i][j]-=g;a[j][i]-=g});a[root][root]+=ground;return a}
function kernelSystem(n,edges,ports,weights,root=0,ground=1){let A=makeA(n,edges,weights,root,ground);let U=Array.from({length:n},(_,i)=>i).filter(i=>!ports.includes(i));let pairs=[];for(let a=0;a<U.length;a++)for(let b=a+1;b<U.length;b++)pairs.push([U[a],U[b]]);let graph=new Set(edges.map(([i,j])=>Math.min(i,j)+","+Math.max(i,j)));let mat=[],rows=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!graph.has(i+","+j)){rows.push([i,j]);mat.push(pairs.map(([a,b])=>{let vi=Number(i===a)-Number(i===b),vj=Number(j===a)-Number(j===b);return (A[i][a]-A[i][b])*vj+vi*(A[j][a]-A[j][b]);}));}return {A,pairs,rows,mat}}
function obsRank(A,ports){let n=A.length,rows=[],curr=ports.map(i=>Array.from({length:n},(_,j)=>BigInt(i===j)));let Ab=A.map(row=>row.map(BigInt));for(let k=0;k<n;k++){rows.push(...curr);curr=curr.map(r=>Array.from({length:n},(_,j)=>r.reduce((s,v,i)=>s+v*Ab[i][j],0n)));}return rankBig(rows)}
function assess(n,edges,ports,weights){let s=kernelSystem(n,edges,ports,weights);return {n,ports,weights:weights??"unit",hiddenDimension:s.pairs.length-rankBig(s.mat),observable:obsRank(s.A,ports)===n}}


const cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const cneg=a=>[-a[0],-a[1]];
function cdet(A){const n=A.length;if(n===0)return [1n,0n];if(n===1)return A[0][0];let d=[0n,0n];for(let j=0;j<n;j++){if(A[0][j][0]===0n&&A[0][j][1]===0n)continue;let t=cmul(A[0][j],cdet(A.slice(1).map(r=>r.filter((x,k)=>k!==j))));d=cadd(d,j%2?cneg(t):t);}return d}
function adjRows(H,omega,ports){const n=H.length;const A=H.map((r,i)=>r.map((x,j)=>[BigInt(x),i===j?BigInt(omega):0n]));return ports.map(p=>Array.from({length:n},(_,j)=>{const t=cdet(A.filter((r,i)=>i!==j).map(r=>r.filter((x,k)=>k!==p)));return(p+j)%2?cneg(t):t;}));}
function spectralMatrix(H,edges,weights,ports,freqs){let out=[];const n=H.length;for(const w of freqs){const ar=adjRows(H,w,ports);let cols=[[-1,0],...edges].map(([i,j],k)=>{let ts=ar.map(r=>i===-1?r[0]:cadd(r[i],cneg(r[j])));const conj=a=>[a[0],-a[1]];const a=cmul(ts[0],conj(ts[0]))[0],b=cmul(ts[1],conj(ts[1]))[0],c=cmul(ts[0],conj(ts[1]));const g=BigInt(k===0?1:weights[k-1]);return [a*g,b*g,c[0]*g,c[1]*g];});for(let k=0;k<4;k++)out.push(cols.map(c=>c[k]));}return out;}
function detBig(A){let a=A.map(r=>r.map(BigInt)),n=a.length,sign=1n,prev=1n;if(n===0)return 1n;for(let k=0;k<n-1;k++){let p=k;while(p<n&&a[p][k]===0n)p++;if(p===n)return 0n;if(p!==k){[a[k],a[p]]=[a[p],a[k]];sign=-sign}let pivot=a[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++)a[i][j]=(a[i][j]*pivot-a[i][k]*a[k][j])/prev;a[i][k]=0n;}prev=pivot;}return sign*a[n-1][n-1];}


function trim(p){while(p.length>1&&p[p.length-1]===0n)p.pop();return p}
function padd(p,q){let r=Array(Math.max(p.length,q.length)).fill(0n);p.forEach((v,i)=>r[i]+=v);q.forEach((v,i)=>r[i]+=v);return trim(r)}
function pneg(p){return p.map(v=>-v)}
function pmul(p,q){let r=Array(p.length+q.length-1).fill(0n);p.forEach((a,i)=>q.forEach((b,j)=>r[i+j]+=a*b));return trim(r)}
function pdet(A){let n=A.length;let memo=new Map();function recur(row,mask){if(row===n)return [1n];let key=mask;if(memo.has(key))return memo.get(key);let s=[0n],pos=0;for(let j=0;j<n;j++)if(!(mask&(1<<j))){let t=pmul(A[row][j],recur(row+1,mask|(1<<j)));s=padd(s,pos%2?pneg(t):t);pos++}memo.set(key,s);return s}return recur(0,0)}
function pdivmonic(p,q){let r=p.slice(),s=Array(Math.max(1,p.length-q.length+1)).fill(0n);for(let k=p.length-q.length;k>=0;k--){const lead=r[k+q.length-1];if(lead%q[q.length-1]!==0n)return null;const a=lead/q[q.length-1];s[k]=a;for(let j=0;j<q.length;j++)r[k+j]-=a*q[j];}return {quotient:trim(s),remainder:trim(r)}}


function check(condition, label) { if (!condition) throw new Error("certificate failed: " + label); }
function same(a,b) { return JSON.stringify(a) === JSON.stringify(b); }
function evalPoly(p,x){return p.reduceRight((s,a)=>s*x+a,0n)}
function binomial(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
function shiftPolyOne(p){return p.map((_,k)=>p.reduce((s,a,i)=>i>=k?s+a*binomial(i,k):s,0n))}
function multiply(A,B){return A.map(r=>B[0].map((_,j)=>r.reduce((s,a,k)=>s+a*B[k][j],0n)))}
function transpose(A){return A[0].map((_,j)=>A.map(r=>r[j]))}
function columnKrylov(A,ports,powers){let n=A.length,Ab=A.map(r=>r.map(BigInt));let columns=ports.map((p,i)=>{let v=Array.from({length:n},(_,j)=>j===p?1n:0n);for(let k=0;k<powers[i];k++)v=Ab.map(r=>r.reduce((s,a,j)=>s+a*v[j],0n));return v});return transpose(columns)}
function runCertificates(){
 const edges=[[0,2],[0,3],[1,2],[1,3],[2,3],[2,4]];
 const weights=[1,1,1,1,1,1], G=makeA(5,edges,weights);
 const M=[
  [0,0,0,0,0],[0,0,0,0,0],[0,0,4,-5,1],
  [0,0,-5,6,-1],[0,0,1,-1,0]
 ].map(r=>r.map(BigInt));
 const Gb=G.map(r=>r.map(BigInt));
 const GM=multiply(Gb,M),MG=multiply(M,Gb);
 const Q2=GM.map((r,i)=>r.map((x,j)=>x+MG[i][j]));
 const theta2=[0n,...edges.map(([i,j])=>-Q2[i][j])];
 check(same(theta2.map(String),["0","-1","1","-1","1","44","-2"]),"unit hidden temperature direction");
 check(Q2[0].reduce((a,b)=>a+b,0n)===0n,"unchanged ground bath");
 for(let i=0;i<5;i++)check(M[i].reduce((a,b)=>a+b,0n)===0n,"zero covariance row sums");
 check(detBig(columnKrylov(G,[0,1,0,0,0],[0,0,1,2,3]))===4n,"state observability minor");
 const balanced=assess(5,edges,[0,1],weights);
 const unbalanced=assess(5,edges,[0,1],[1,1,1,2,1,1]);
 check(balanced.observable&&balanced.hiddenDimension===1,"balanced bridge");
 check(unbalanced.observable&&unbalanced.hiddenDimension===0,"unbalanced bridge");
 const bowEdges=[[0,1],[1,2],[2,0],[2,3],[3,4],[4,2]],bowWeights=[1,2,3,4,5,6];
 const bowG=makeA(5,bowEdges,bowWeights);
 const bowDet=detBig(columnKrylov(bowG,[0,0,0,0,0],[0,1,2,3,4]));
 check(bowDet===-1217744n,"root-observable clique-block example");
 const bowGood=assess(5,bowEdges,[0,3],bowWeights),bowBad=assess(5,bowEdges,[0,1],bowWeights);
 check(bowGood.observable&&bowGood.hiddenDimension===0,"sufficient two-port clique layout");
 check(bowBad.observable&&bowBad.hiddenDimension===1,"missed clique twin pair");
 const mats=[0,1,2].map(d=>spectralMatrix(makeA(5,edges,[1,1,1,d,1,1]),edges,[1,1,1,d,1,1],[0,1],[1,2]));
 // Rank-one update proves cleared columns are degree <=2; parameter-edge column is <=1.
 const pmat=mats[0].map((r,i)=>r.map((v,j)=>{
   const second=mats[2][i][j]-2n*mats[1][i][j]+v;
   check(second%2n===0n,"integer polynomial coefficient");
   const a2=second/2n,a1=mats[1][i][j]-v-a2;
   return trim([v,a1,a2]);
 }));
 for(let i=0;i<8;i++)check(pmat[i][4].length<=2,"parameter-edge column degree");
 const selected=pmat.slice(0,7);
 const pInD=pdet(selected),pInEpsilon=shiftPolyOne(pInD);
 const expected=[
  "0","-29690864164486656","302728354128169344",
  "1625033615615445744","2827029107668477968",
  "1647594865450193868","-1439800720882910892",
  "-3402828673457759496","-2944490086491307920",
  "-1469210713129437444","-445881404459889324",
  "-77225531127571440","-5912550776154600"
 ];
 check(same(pInEpsilon.map(String),expected),"entire spectral numerator identity");
 check(rankBig(mats[1].slice(0,7))===6,"finite spectral rank at balance");
 const deriv=pInEpsilon[1],den=7913n**4n*137204n**3n;
 const common=gcd(deriv,den);
 check(deriv/common===-216n&&den/common===73670886263458969n,"normalized determinant derivative");
 const A1=-pInEpsilon[1];
 let tailNumerator=0n;
 for(let k=2;k<=12;k++)tailNumerator+=(pInEpsilon[k]<0n?-pInEpsilon[k]:pInEpsilon[k])*100n**BigInt(12-k);
 const scale=100n**11n;
 const margin=A1*scale-8n*tailNumerator;
 check(margin===41498197219902238028319540385035691200n,"one-eighth tail dominance");
 // Independent integer-point evaluation of the reconstructed source-column polynomials.
 const actual3=spectralMatrix(makeA(5,edges,[1,1,1,3,1,1]),edges,[1,1,1,3,1,1],[0,1],[1,2]);
 for(let i=0;i<8;i++)for(let j=0;j<7;j++)check(evalPoly(pmat[i][j],3n)===actual3[i][j],"polynomial response evaluation");
 const detAt3=detBig(actual3.slice(0,7));
 check(evalPoly(pInD,3n)===detAt3,"full determinant cross-check");
 const point15=spectralMatrix(makeA(5,edges,[1,1,1,15,1,1]),edges,[1,1,1,15,1,1],[0,1],[1,2]);
 check(detBig(point15.slice(0,7))===-811978151900857993742001696000n,"d=15 direct determinant");
 return {
  arithmetic:"BigInt exact integers; no floating-point rank decisions",
  all_certificates_passed:true,
  balanced_bridge:balanced,unbalanced_bridge:unbalanced,
  covariance_witness:M.map(r=>r.map(String)),
  twice_source_covariance:Q2.map(r=>r.map(String)),
  twice_temperature_direction:theta2.map(String),
  unit_state_observability_determinant:"4",
  clique_block_root_observability_determinant:String(bowDet),
  clique_block_good:bowGood,clique_block_bad:bowBad,
  selected_data_order:["w1_S00","w1_S11","w1_ReS01","w1_ImS01","w2_S00","w2_S11","w2_ReS01"],
  temperature_order:["ground","02","03","12","13","23","24"],
  spectrum_normalization:"Phi/(2*k_B)",
  determinant_numerator_variable:"epsilon=d-1",
  determinant_numerator_coefficients:pInEpsilon.map(String),
  determinant_derivative_at_balance:{numerator:"-216",denominator:"73670886263458969"},
  denominator_polynomials_in_d:[["1864","3404","2645"],["54925","47030","35249"]],
  tail_dominance_margin:String(margin),
  extra_direct_d15_determinant:"-811978151900857993742001696000",
  proof_scope:"Finite exact algebraic certificates only; analytic proofs and graph induction are in the manuscript; no Lean execution."
 };
}

console.log(JSON.stringify(runCertificates(), null, 2));
