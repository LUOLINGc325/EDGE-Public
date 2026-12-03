// Run with Node.js or another ECMAScript implementation. No package dependencies.
const close = (a,b,eps=1e-11) => Math.abs(a-b)<eps;
const histogram = Array(33).fill(0);
for (let bits=0;bits<65536;bits++) {
  const bit=(x,y) => (bits >>> (4*(y%4)+(x%4)))&1;
  let d=0;
  for (let y=0;y<4;y++) for (let x=0;x<4;x++) {
    d+=Math.abs(bit(x,y)-bit(x+1,y))+Math.abs(bit(x,y)-bit(x,y+1));
  }
  histogram[d]++;
}
if (histogram.reduce((a,b)=>a+b,0)!==65536 || histogram[0]!==2) throw Error("Ising count");
const traces=[0.05,0.2,0.5].map(z => {
  const one=histogram.reduce((s,count,k)=>s+count*z**k,0);
  const exact=one**2, bound=4*(1+z)**64;
  if (exact>bound*(1+1e-12)) throw Error("defect upper bound");
  return {z,exact,bound};
});
const scales=[8,16,32,64].map(b => {
  const a=2**(-b), K=12, tau=1/(K*Math.log(1/a));
  return {minus_log2_a:b,thermal_to_quantum:tau/a**2,entropy_error_to_quantum:4*tau*Math.log1p(Math.exp(-1/(4*tau)))/a**2};
});
const infrared=[64,256,1024,4096].map(L=>{
  const n=0.75;
  const intensity=m=>(Math.sin(Math.PI*n*m)/(L*Math.sin(Math.PI*m/L)))**2;
  let mass=0, small=0;
  for(let m=1;m<L;m++){const s=intensity(m);mass+=s;if(Math.min(m,L-m)<=Math.floor(Math.sqrt(L))) small+=s;}
  if(!close(mass,n*(1-n)) || small<=0 || small>mass+1e-12) throw Error("sum rule");
  return {L,low_mode_mass:small,total_mass:mass,limit:n*(1-n)};
});
const bc=2*Math.log(1+Math.sqrt(2));
function displacement(b) {
  const t1=Math.tanh(b/2), t2=Math.tanh(b), den=2*t1-t2;
  const c4=(2*t1-1)/den, c2=2*(1-t2)/den;
  const magnetization=Math.pow(-Math.expm1(-4*Math.log(Math.sinh(b/2))),1/8);
  const G=tau=>c4*Math.sinh(b-2*tau)/Math.cosh(b)+c2*Math.sinh((b-2*tau)/2)/Math.cosh(b/2);
  const pieces=4096;
  let quadrature=G(0)**2+G(b)**2;
  for(let i=1;i<pieces;i++)quadrature+=(i%2?4:2)*G(b*i/pieces)**2;
  quadrature*=b/(3*pieces);
  function productIntegral(u,w) {
    const S=z=>Math.abs(z)<1e-12?b:Math.sinh(z*b)/z;
    return (S(u+w)-S(u-w))/(2*Math.cosh(u*b)*Math.cosh(w*b));
  }
  const exact=c4*c4*productIntegral(1,1)+2*c4*c2*productIntegral(1,.5)+c2*c2*productIntegral(.5,.5);
  if (Math.abs(G(0)-1)>1e-10 || exact<=0 || Math.abs(quadrature-exact)>3e-8)throw Error("thermal selection kernel");
  return {b,displacement:2*magnetization*exact,ising_magnetization:magnetization,double_integral_check:Math.abs(quadrature-exact)};
}
const fixed_temperature=[bc+1e-6,bc+1e-3,2,3,6,12,24].map(displacement);
console.log(JSON.stringify({fixed_temperature,one_graph_defect_histogram:histogram,traces,scales,infrared,interpretation:"Exact finite combinatorial checks and one explicit classical domain sequence. The asymptotic theorem does not assign a numerical value to its operator-remainder constant."},null,2));
