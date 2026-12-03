// Finite checks for (28), (33)–(36), and (39). No package dependencies.
const fractions=[0.5,0.875];
function series(u,N=50000) {
  let total=0;
  for(let m=1;m<=N;m++)total+=Math.sin(Math.PI*u*m)**2/m**3;
  return total/Math.PI**3;
}
function slab(p,u) {
  let total=0;
  for(let m=1;m<p;m++)total+=Math.sin(Math.PI*m*u)**2/Math.sin(Math.PI*m/p)**3;
  return total/(2*p**3);
}
const slabs=fractions.map(u=>{
  const expected=series(u);
  const rows=[16,32,64,128,256,512].map(p=>({p,normalized:slab(p,u)}));
  if(Math.abs(rows.at(-1).normalized-expected)>1e-4)throw Error("periodic slab limit");
  return {u,series:expected,series_tail_bound:1/(2*Math.PI**3*50000**2),trial_coefficient:Math.sqrt(2*expected),rows};
});
const side=4,V=side*side, vectors=[];
for(let y=0;y<side;y++)for(let x=0;x<side;x++)if(x||y){
  const kx=2*Math.PI*x/side,ky=2*Math.PI*y/side,hat=2*Math.hypot(Math.sin(kx/2),Math.sin(ky/2));
  vectors.push({kx,ky,hat,cos:Array.from({length:V},(_,i)=>Math.cos(kx*(i%side)+ky*Math.floor(i/side))),sin:Array.from({length:V},(_,i)=>Math.sin(kx*(i%side)+ky*Math.floor(i/side)))});
}
let count=0,maxSumRuleError=0,maxGradientError=0;
let minima=[0.05,1,5].map(alpha=>({alpha,diagonal_one_layer_min_energy_per_site:Infinity,broken_edges:null}));
for(let mask=0;mask<(1<<V);mask++){
  const n=Array.from({length:V},(_,i)=>(mask>>>i)&1);
  if(n.reduce((a,b)=>a+b,0)!==8)continue;
  count++;
  let D=0;
  for(let y=0;y<side;y++)for(let x=0;x<side;x++){
    const occ=n[x+side*y];
    D+=Math.abs(occ-n[(x+1)%side+side*y])+Math.abs(occ-n[x+side*((y+1)%side)]);
  }
  let mass=0,gradient=0,coulomb=0;
  for(const k of vectors){
    const re=n.reduce((s,v,i)=>s+v*k.cos[i],0),im=n.reduce((s,v,i)=>s+v*k.sin[i],0);
    const intensity=(re**2+im**2)/V**2;
    mass+=intensity;gradient+=k.hat**2*intensity;coulomb+=intensity/k.hat;
  }
  maxSumRuleError=Math.max(maxSumRuleError,Math.abs(mass-.25));
  maxGradientError=Math.max(maxGradientError,Math.abs(gradient-D/V));
  for(const r of minima){
    const e=D/(2*V)+r.alpha*coulomb/2;
    if(e<r.diagonal_one_layer_min_energy_per_site-1e-12){r.diagonal_one_layer_min_energy_per_site=e;r.broken_edges=D;}
  }
}
if(count!==12870||maxSumRuleError>1e-10||maxGradientError>1e-10)throw Error("finite Fourier enumeration");
const output={slabs,one_layer_4_by_4:{count,maxSumRuleError,maxGradientError,minima},scope:"Enumerated classical diagonal configurations and commensurate trial spectra. The finite-hopping lower and pair-mode bounds are analytical."};
console.log(JSON.stringify(output,null,2));
