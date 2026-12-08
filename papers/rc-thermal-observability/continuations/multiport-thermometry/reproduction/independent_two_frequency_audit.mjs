/* Independent exact audit. Run with Node.js 20 or newer:
   node independent_two_frequency_audit.mjs
   Output is a JSON evidence record. No external packages, files, or network.
   Developed independently from the adjugate-polynomial certificate.
*/

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
const Z=q(0),O=q(1);
function qa(x,y){return q(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
function qs(x,y){return q(x[0]*y[1]-y[0]*x[1],x[1]*y[1])}
function qm(x,y){return q(x[0]*y[0],x[1]*y[1])}
function qd(x,y){return q(x[0]*y[1],x[1]*y[0])}
function qn(x){return [-x[0],x[1]]}
function qe(x,y){return x[0]===y[0]&&x[1]===y[1]}
function qt(x){return x[1]===1n?x[0].toString():x[0]+"/"+x[1]}
function cx(a=Z,b=Z){return [a,b]}
const CZ=cx(),CO=cx(O);
function ca(x,y){return [qa(x[0],y[0]),qa(x[1],y[1])]}
function cs(x,y){return [qs(x[0],y[0]),qs(x[1],y[1])]}
function cm(x,y){return [qs(qm(x[0],y[0]),qm(x[1],y[1])),qa(qm(x[0],y[1]),qm(x[1],y[0]))]}
function cc(x){return [x[0],qn(x[1])]}
function cd(x,y){let n=ca(cm(cx(y[0]),cx(y[0])),cm(cx(y[1]),cx(y[1])))[0];let z=cm(x,cc(y));return [qd(z[0],n),qd(z[1],n)]}
function cn(x){return [qn(x[0]),qn(x[1])]}
function cz(x){return x[0][0]===0n&&x[1][0]===0n}
function csolve(a,b){
 a=a.map((r,i)=>r.concat(b[i]));let n=a.length,m=b[0].length;
 for(let k=0;k<n;k++){let z=k;while(z<n&&cz(a[z][k]))z++;if(z===n)throw Error("singular");[a[z],a[k]]=[a[k],a[z]];let piv=a[k][k];for(let j=k;j<n+m;j++)a[k][j]=cd(a[k][j],piv);for(let i=0;i<n;i++)if(i!==k){let w=a[i][k];for(let j=k;j<n+m;j++)a[i][j]=cs(a[i][j],cm(w,a[k][j]));}}
 return a.map(r=>r.slice(n));
}
function cdet(a){a=a.map(r=>r.slice());let n=a.length,det=CO;for(let k=0;k<n;k++){let z=k;while(z<n&&cz(a[z][k]))z++;if(z===n)return CZ;if(z!==k){[a[z],a[k]]=[a[k],a[z]];det=cn(det)}let piv=a[k][k];det=cm(det,piv);for(let i=k+1;i<n;i++){let w=cd(a[i][k],piv);for(let j=k;j<n;j++)a[i][j]=cs(a[i][j],cm(w,a[k][j]));}}return det}
function qdet(a){a=a.map(r=>r.slice());let n=a.length,det=O;for(let k=0;k<n;k++){let z=k;while(z<n&&a[z][k][0]===0n)z++;if(z===n)return Z;if(z!==k){[a[z],a[k]]=[a[k],a[z]];det=qn(det)}let piv=a[k][k];det=qm(det,piv);for(let i=k+1;i<n;i++){let w=qd(a[i][k],piv);for(let j=k;j<n;j++)a[i][j]=qs(a[i][j],qm(w,a[k][j]));}}return det}
function qrank(a){a=a.map(r=>r.slice());let n=a.length,m=a[0].length,r=0;for(let k=0;k<m&&r<n;k++){let z=r;while(z<n&&a[z][k][0]===0n)z++;if(z===n)continue;[a[z],a[r]]=[a[r],a[z]];let piv=a[r][k];for(let i=r+1;i<n;i++){let w=qd(a[i][k],piv);for(let j=k;j<m;j++)a[i][j]=qs(a[i][j],qm(w,a[r][j]));}r++;}return r}
function network(d,omega){
 let G=[[q(3),Z,q(-1),q(-1),Z],[Z,qa(d,O),q(-1),qn(d),Z],[q(-1),q(-1),q(4),q(-1),q(-1)],[q(-1),qn(d),q(-1),qa(d,q(2)),Z],[Z,Z,q(-1),Z,O]];
 let A=G.map((r,i)=>r.map((v,j)=>cx(v,i===j?q(omega):Z)));
 let vectors=[[1,0,0,0,0],[1,0,-1,0,0],[1,0,0,-1,0],[0,1,-1,0,0],[0,1,0,-1,0],[0,0,1,-1,0],[0,0,1,0,-1]];
 let B=G.map((_,i)=>vectors.map(v=>cx(q(v[i]))));
 let X=csolve(A,B),Xd=X.map(r=>r.map(()=>CZ));
 for(let j=0;j<7;j++){let s=cs(X[1][j],X[3][j]);for(let i=0;i<5;i++)Xd[i][j]=cn(cm(X[i][4],s));}
 let rows=[[],[],[],[]],deriv=[[],[],[],[]];
 for(let j=0;j<7;j++){
  let g=j===4?d:O,gp=j===4?O:Z,h0=X[0][j],h1=X[1][j],h0p=Xd[0][j],h1p=Xd[1][j];
  let z00=cm(h0,cc(h0)),z11=cm(h1,cc(h1)),z01=cm(h0,cc(h1));
  let z00p=ca(cm(h0p,cc(h0)),cm(h0,cc(h0p))),z11p=ca(cm(h1p,cc(h1)),cm(h1,cc(h1p))),z01p=ca(cm(h0p,cc(h1)),cm(h0,cc(h1p)));
  let val=[z00[0],z11[0],z01[0],z01[1]],dp=[z00p[0],z11p[0],z01p[0],z01p[1]];
  for(let i=0;i<4;i++){rows[i].push(qm(g,val[i]));deriv[i].push(qa(qm(gp,val[i]),qm(g,dp[i])))}
 }
 let detA=cdet(A),D=cm(detA,cc(detA))[0];
 return {rows,deriv,D,X,Xd,detA};
}
function combined(d){let n1=network(d,1),n2=network(d,2);return {F:n1.rows.concat(n2.rows.slice(0,3)),Fp:n1.deriv.concat(n2.deriv.slice(0,3)),D1:n1.D,D2:n2.D}}
function bdet(a){a=a.map(r=>r.slice());let n=a.length,sgn=1n,prev=1n;for(let k=0;k<n-1;k++){let z=k;while(z<n&&a[z][k]===0n)z++;if(z===n)return 0n;if(z!==k){[a[z],a[k]]=[a[k],a[z]];sgn=-sgn}let piv=a[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let num=a[i][j]*piv-a[i][k]*a[k][j];if(num%prev!==0n)throw Error("nonexact Bareiss");a[i][j]=num/prev}for(let i=k+1;i<n;i++)a[i][k]=0n;prev=piv;}return sgn*a[n-1][n-1];}

function runAudit() {
  const one = combined(q(1));
  let derivative = Z;
  const derivativeTerms = [];
  for (let column = 0; column < 7; column++) {
    const replaced = one.F.map((row, i) =>
      row.map((entry, j) => j === column ? one.Fp[i][j] : entry));
    const term = qdet(replaced);
    derivativeTerms.push(qt(term));
    derivative = qa(derivative, term);
  }
  const values = [], determinantModuli = [];
  for (let epsilon = 0; epsilon <= 14; epsilon++) {
    const d = epsilon + 1;
    const z = combined(q(d));
    const cleared = z.F.map((row, i) => row.map(entry => {
      const x = qm(entry, i < 4 ? z.D1 : z.D2);
      if (x[1] !== 1n) throw Error("Row clearing did not produce an integer");
      return x[0];
    }));
    values.push(bdet(cleared));
    determinantModuli.push({d, D1: qt(z.D1), D2: qt(z.D2)});
  }
  let differenceRow = values.slice(0, 14), differences = [];
  while (differenceRow.length) {
    differences.push(differenceRow[0]);
    const previous = differenceRow;
    differenceRow = previous.slice(1).map((x, i) => x - previous[i]);
  }
  const coefficients = Array.from({length: 14}, () => Z);
  let falling = [1n], factorial = 1n;
  for (let k = 0; k < 14; k++) {
    if (k > 0) factorial *= BigInt(k);
    for (let j = 0; j < falling.length; j++) {
      coefficients[j] = qa(coefficients[j], q(differences[k] * falling[j], factorial));
    }
    const next = Array(falling.length + 1).fill(0n);
    for (let j = 0; j < falling.length; j++) {
      next[j] -= BigInt(k) * falling[j];
      next[j + 1] += falling[j];
    }
    falling = next;
  }
  let checkAt14 = Z;
  for (let j = 13; j >= 0; j--) checkAt14 = qa(qm(checkAt14, q(14)), coefficients[j]);
  const abs = x => x < 0n ? -x : x;
  if (coefficients.some(x => x[1] !== 1n)) throw Error("Nonintegral numerator coefficient");
  if (coefficients[13][0] !== 0n) throw Error("Unexpected nonzero degree thirteen coefficient");
  let tailNumerator = 0n;
  for (let k = 2; k <= 12; k++) {
    tailNumerator += abs(coefficients[k][0]) * (100n ** BigInt(12-k));
  }
  const tailDenominator = 100n ** 11n;
  const leadingAbsolute = abs(coefficients[1][0]);
  const dominationGap = leadingAbsolute * tailDenominator - 8n * tailNumerator;
  const expectedDerivative = q(-216n, 73670886263458969n);
  const kernel = [0n, -1n, 1n, -1n, 1n, 44n, -2n].map(x => q(x));
  const kernelImage = one.F.map(row => row.reduce((s, x, j) => qa(s, qm(x, kernel[j])), Z));
  const denominatorChecks = determinantModuli.map(z => {
    const d = BigInt(z.d);
    return {
      d:z.d,
      D1Matches:BigInt(z.D1) === 1864n + 3404n*d + 2645n*d*d,
      D2Matches:BigInt(z.D2) === 54925n + 47030n*d + 35249n*d*d
    };
  });
  const result = {
    version: "independent-rational-two-frequency-audit-v1",
    method: [
      "exact rational complex Gaussian elimination",
      "implicit response differentiation, not finite differences",
      "determinant multilinearity",
      "integer Bareiss determinants at fourteen interpolation points",
      "finite-difference interpolation under the independently proved degree <= 13 bound",
      "a fifteenth independent parameter check"
    ],
    conventions: {
      conductance_order: ["ground", "02", "03", "12", "13", "23", "24"],
      parameter: "g_13 = d; all other conductances and all capacitances equal one",
      response: "(G(d)+i*omega*I)^(-1) b_e",
      spectrum: "Phi/(2*k_B)",
      rows: ["omega1:S00", "omega1:S11", "omega1:ReS01", "omega1:ImS01",
             "omega2:S00", "omega2:S11", "omega2:ReS01"],
      exact_arithmetic: "BigInt rational; approximate ratio is display only"
    },
    at_d_one: {
      F: one.F.map(row => row.map(qt)),
      F_derivative: one.Fp.map(row => row.map(qt)),
      determinant: qt(qdet(one.F)),
      rank: qrank(one.F),
      determinant_derivative: qt(derivative),
      derivative_column_terms: derivativeTerms,
      D1: qt(one.D1), D2: qt(one.D2),
      kernel_image: kernelImage.map(qt)
    },
    numerator: {
      variable: "epsilon = d - 1",
      proven_degree_bound: 13,
      reconstructed_degree: coefficients.findLastIndex(x => x[0] !== 0n),
      coefficients: coefficients.map(qt),
      cleared_determinants_d_1_through_15: values.map(String),
      extra_point: {
        epsilon:14, direct:values[14].toString(), interpolated:qt(checkAt14),
        matches:qe(checkAt14,q(values[14]))
      }
    },
    denominator_samples: determinantModuli,
    tail_certificate: {
      epsilon_radius: "1/100",
      numerator: tailNumerator.toString(),
      denominator: tailDenominator.toString(),
      linear_coefficient_absolute: leadingAbsolute.toString(),
      ratio_approximation: Number(tailNumerator) / Number(leadingAbsolute * tailDenominator),
      eight_tail_less_than_linear: dominationGap > 0n,
      positive_integer_gap: dominationGap.toString()
    },
    assertions: {
      determinant_zero: qe(qdet(one.F), Z),
      rank_six: qrank(one.F) === 6,
      derivative_matches: qe(derivative, expectedDerivative),
      kernel_vector_annihilated: kernelImage.every(x=>qe(x,Z)),
      denominator_formulas_match_all_samples: denominatorChecks.every(x=>x.D1Matches&&x.D2Matches),
      degree_thirteen_coefficient_zero: coefficients[13][0] === 0n,
      interpolation_extra_point_matches: qe(checkAt14, q(values[14])),
      strict_tail_domination: dominationGap > 0n
    }
  };
  if (Object.values(result.assertions).some(x=>!x)) throw Error("Audit assertion failed");
  return result;
}

console.log(JSON.stringify(runAudit(), null, 2));
