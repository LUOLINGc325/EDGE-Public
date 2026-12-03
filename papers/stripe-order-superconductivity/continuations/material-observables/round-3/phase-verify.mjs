// Run with node phase-verify.mjs. Inputs called toy below are dimensionless.
function verifyPhase() {
  let checks=0;
  function check(ok,label){
    if(!ok)throw new Error(label);
    checks++;
  }
  const near=(a,b,tol=1e-10)=>Math.abs(a-b)<=tol;
  function rateBounds(m,t){
    return [Math.max(0,m-t)/(2*(2-t)),m<=t?m/(t*t):(2+t-m)/(2*t)];
  }
  function cost(u,t){return u>=t?1/u:0;}
  const cutoffs=[.2,.6,1,1.4,1.8];
  for(const t of cutoffs){
    for(let i=0;i<=20;i++){
      for(let j=0;j<=20;j++){
        const u=i/10,v=j/10,w=.37,m=w*u+(1-w)*v;
        const rate=w*cost(u,t)+(1-w)*cost(v,t);
        const [lower,upper]=rateBounds(m,t);
        check(lower<=rate+1e-10&&rate<=upper+1e-10,"atomic bounds");
      }
      const m=i/10,[lo,hi]=rateBounds(m,t);
      const upper=m<=t?m/t*cost(t,t):(2-m)/(2-t)*cost(t,t)+(m-t)/(2-t)*cost(2,t);
      check(near(upper,hi),"upper attainability");
      if(m>=t){
        const left=t-1e-8,weightRight=(m-left)/(2-left);
        check(near(weightRight/2,lo,3e-8),"lower infimum");
      }
    }
  }
  for(const t of cutoffs){
    for(let j=1;j<20;j++){
      const u=j/10,v=.35,p=.58;
      const A=p*u+(1-p)*v,B=p*u*u+(1-p)*v*v;
      const probability=p*Number(u>=t)+(1-p)*Number(v>=t);
      const lower=Math.max(0,B-t*A)/(2*(2-t));
      const upper=Math.min(1,B/t**2,((2+t)*A-B)/(2*t));
      check(lower<=probability+1e-12&&probability<=upper+1e-12,"finite baseline");
    }
  }
  for(let n=1;n<=30;n++){
    for(const eps of [.0004,.015,.06,.2,.5]){
      const p=(Math.sin(n*eps/2)/Math.sin(eps/2))**2;
      check(-1e-8<=n*n-p&&n*n-p<=eps*eps*n*n*(n*n-1)/12+1e-8,"small jumps");
    }
  }
  const theta=[.41,1.73,2.87],weights=[.38,.6,.21],diffusion=.17;
  const k=n=>diffusion*n*n+theta.reduce((v,a,i)=>v+weights[i]*(1-Math.cos(n*a)),0);
  for(let n=1;n<12;n++){
    const cosineMoment=diffusion+theta.reduce((v,a,i)=>v+weights[i]*(1-Math.cos(a))*Math.cos(n*a),0);
    check(near(cosineMoment,(k(n+1)-2*k(n)+k(n-1))/2),"moments");
  }
  // On a five-state circle, the law of any triple of rectangle corners
  // is uniform in the additive model. The four-corner character is constant.
  const order=5,counts=Array(order**3).fill(0);
  for(let a=0;a<order;a++) for(let b=0;b<order;b++){
    for(let c=0;c<order;c++) for(let d=0;d<order;d++){
      const corners=[(a+c)%order,(a+d)%order,(b+d)%order,(b+c)%order];
      counts[corners[0]*order*order+corners[1]*order+corners[2]]++;
      check((corners[0]-corners[1]+corners[2]-corners[3])%order===0,"rectangle character");
    }
  }
  check(counts.every(v=>v===order),"uniform 3-corner law");
  // The count of midpoint triples on a cube provides an independent
  // deterministic quadrature check of the two tetrahedra of volume 1/6.
  const grid=84;
  let negative=0,positive=0;
  for(let i=0;i<grid;i++)for(let j=0;j<grid;j++)for(let k=0;k<grid;k++){
    const sum=(i+j+k+1.5)/grid;
    if(sum<1)negative++;if(sum>2)positive++;
  }
  check(near(negative/grid**3,1/6,.0001)&&near(positive/grid**3,1/6,.0001),"vortex fractions");
  const wrap=x=>Math.atan2(Math.sin(x),Math.cos(x));
  const winding=p=>Math.round(p.reduce((s,a,i)=>s+wrap(p[(i+1)%p.length]-a),0)/(2*Math.PI));
  for(let j=0;j<200;j++){
    const a=.29*j,b=Math.sin(j),c=.17*j,d=Math.cos(j);
    check(winding([a+c,a+d,b+d,b+c])===0,"separable cell plaquette");
  }
  const square=[0,Math.PI/2,Math.PI,-Math.PI/2];
  check(winding(square)===1&&winding(square.slice().reverse())===-1,"winding signs");
  const n=16,edgeLength=2*Math.PI/n;
  check(Math.cos(Math.PI/n)>.035+edgeLength/2,"unit circle margin");
  const rectangle=1-(1-Math.exp(-1))**2;
  const commensurate=Math.log(2)/Math.log(2/Math.sqrt(3));
  check(commensurate>4&&near(rectangle,.6004235991,1e-8),"material-scale forecasts");
  return {
    lee_width_ratio:.018/.023,lee_quoted_error_rectangle:[.0175/.0235,.0185/.0225],
    separate_second_harmonic_width_drop_predictions_rlu:[4*(.023-.018),.023-.018],
    toy_finite_angle_rate_per_mass:rateBounds(1.4,1),
    normalized_rectangle_prediction:[1,rectangle],
    continuum_signed_vortex_probabilities:[1/6,1/6],
    discretized_tetrahedra:[negative/grid**3,positive/grid**3],
    discrete_increment_width_ratio:commensurate,checks
  };
}
console.log(JSON.stringify(verifyPhase(),null,2));
