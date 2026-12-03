// Run with node verify-canonical.mjs. Only standard JavaScript is needed.
// Original figure inputs: KernelW/arxiv2506.13631 @ 984eae099f0afbaaf15bcaedb31cfd7b82d214be.
const check = (ok, message) => { if (!ok) throw Error(message); };
const emit = value => console.log(JSON.stringify(value));
// Figure 1 requests scipy.interpolate.interp1d(kind="quadratic"). Express the
// C1 quadratic in u=200(x-5.5), with Y=4y and truncated-power basis.
const uSamples = [0n, 50n, 90n, 136n, 160n, 180n];
const heights = [4n, 3n, 2n, 0n, -2n, -4n];
const knots = [70n, 113n, 148n];
const denominator = 13124490000n;
const coefficients = [52497960000n, -234384200n, -562112n, -1503237n, -6950444n, 4682984n];
const positive = n => n > 0n ? n : 0n;
function numerator(p, q = 1n) {
  const squares = knots.reduce((sum, a, i) =>
    sum + coefficients[i+3] * positive(p-a*q)**2n, 0n);
  return coefficients[0]*q*q + coefficients[1]*p*q + coefficients[2]*p*p + squares;
}
for (const [i, u] of uSamples.entries()) {
  check(numerator(u) === denominator*heights[i], "Original spline nodes");
}
for (const u of [0n, ...knots, 180n]) {
  const derivative = coefficients[1]+2n*coefficients[2]*u+
    knots.reduce((sum,a,i)=>sum+2n*coefficients[i+3]*positive(u-a),0n);
  check(derivative < 0n, "Strictly decreasing spline");
}
function signAt(p, q, yNumerator, yDenominator) {
  return yDenominator*numerator(p,q)-4n*denominator*q*q*yNumerator;
}
const unit = 100000000n;
check(signAt(200n*601228660n-1100n*unit,unit,2n,5n)>0n &&
      signAt(200n*601228661n-1100n*unit,unit,2n,5n)<0n, "Root at 0.4");
check(signAt(90n,1n,1n,2n)===0n, "Root at 0.5");
check(signAt(80n,1n,2n,5n)>0n && signAt(60n,1n,1n,2n)>0n, "Caption coordinates");
for (const [yNumerator,yDenominator] of [[2n,5n],[1n,2n]]) {
  let right=20n;
  while (signAt(right,11n,yNumerator,yDenominator)>0n) right+=20n;
  const left=right-20n;
  const a=signAt(left,11n,yNumerator,yDenominator);
  const b=signAt(right,11n,yNumerator,yDenominator);
  emit({ordinate:Number(yNumerator)/Number(yDenominator),
    polylineCrossing:5.5+(Number(left)+20*Number(a)/Number(a-b))/2200});
}
// T/t, raw nxx/t, raw nyy/t. Fig2 uses original lines 1,7. Fig4 uses 1,13
// from *_fig3.csv and was Fig3 in the author's manuscript.
const examples = [
  [2,5.9,-.4,[[.008,.008668863795270071,.20049715521675993],
              [.128,.0011616270158539693,.20281740029996098]]],
  [4,5.8,-.5,[[.008,.04888261412210816,.20318843595090144],
              [.128,.043818346953495964,.20479001840587774]]],
];
for (const [figure,v,mu,rows] of examples) {
  const delta=2*v+mu-5.2;
  for (const [temperature,xx,yy] of rows) {
    const logBound=Math.log(6.4)+1-delta/temperature;
    check(delta>temperature && Math.log(xx)>logBound && Math.log(yy)>logBound,"Thermal comparison");
    emit({figure,temperature,xx,yy,delta,log10UpperCurvature:logBound/Math.LN10});
  }
}
// Independent finite-occupation enumeration of the virtual hops. The
// diagonal dispersion has hopping +0.3t. Each NN spin hop is counted once.
const L=6, vol=L*L;
const site=(x,y)=>((x+L)%L)+L*((y+L)%L);
const bonds=[[1,0],[-1,0],[0,1],[0,-1]];
const diagonals=[[1,1],[1,-1],[-1,1],[-1,-1]];
const checker=Array.from({length:2*vol},(_,k)=>{
  const i=k%vol, parity=(i%L+Math.floor(i/L))%2;
  return Number(Math.floor(k/vol)===parity);
});
function numberOfAttractions(occ) {
  let sum=0;
  for (let y=0;y<L;y++) for (let x=0;x<L;x++) {
    const i=site(x,y);
    for (const [dx,dy] of bonds) sum+=occ[i]*occ[vol+site(x+dx,y+dy)];
  }
  return sum;
}
let allowedEdges=0, diagonalEdges=0, correction=0;
const initial=numberOfAttractions(checker);
for (let spin=0;spin<2;spin++) for (let y=0;y<L;y++) for(let x=0;x<L;x++) {
  const from=spin*vol+site(x,y);
  for(const [dx,dy] of [...bonds,...diagonals]) {
    const to=spin*vol+site(x+dx,y+dy);
    if (!checker[from] || checker[to]) continue;
    const occupied=checker.slice();
    occupied[from]=0; occupied[to]=1;
    const cost=initial-numberOfAttractions(occupied);
    const isDiagonal=Boolean(dx && dy);
    check(cost===4 && !isDiagonal,"Virtual hop energy");
    allowedEdges++; diagonalEdges+=Number(isDiagonal);
    correction-=(isDiagonal?.09:1)/cost;
  }
}
check(initial===2*vol && allowedEdges===4*vol && correction/vol===-1,
      "Second-order energy per site in units t²/v");
emit({L,initialAttractions:initial,allowedEdges,diagonalEdges,quadraticCoefficient:correction/vol});
