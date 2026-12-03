// Run with node verify.mjs; no external modules. Charge is counted in electron units.
function verifyBridge() {
  let checks=0;
  function require(ok,label) {
    if(!ok) throw new Error(label);
    checks++;
  }
  const near=(a,b,tol=1e-10)=>Math.abs(a-b)<=tol*(1+Math.abs(a)+Math.abs(b));
  const count=x=>{let n=0;for(;x;x&=x-1) n++;return n;};
  const zeroMatrix=n=>Array.from({length:n},()=>Array(n).fill(0));
  function largestSymmetric(m) {
    // Jacobi rotations; eigenvalues, including repeated ones, need no seed vector.
    const a=m.map(row=>row.slice()),n=a.length;
    for(let step=0;step<120*n*n;step++){
      let u=0,v=1;
      for(let i=0;i<n;i++) for(let j=i+1;j<n;j++)
        if(Math.abs(a[i][j])>Math.abs(a[u][v])){u=i;v=j;}
      if(Math.abs(a[u][v])<1e-13)break;
      const ang=.5*Math.atan2(2*a[u][v],a[v][v]-a[u][u]);
      const c=Math.cos(ang),s=Math.sin(ang),l=a[u][u],r=a[v][v],z=a[u][v];
      for(let i=0;i<n;i++) if(i!==u&&i!==v){
        const x=a[i][u],y=a[i][v];
        a[i][u]=a[u][i]=c*x-s*y; a[i][v]=a[v][i]=s*x+c*y;
      }
      a[u][u]=c*c*l-2*s*c*z+s*s*r;
      a[v][v]=s*s*l+2*s*c*z+c*c*r; a[u][v]=a[v][u]=0;
    }
    return Math.max(...a.map((row,i)=>row[i]));
  }
  let canonicalStates=0;
  for(const n of [4,6,8]){
    for(let particles=1;particles<n;particles++){
      for(const seed of [1,4,9]){
        const amps=Array(1<<n).fill(0);
        for(let s=0;s<amps.length;s++) if(count(s)===particles)
          amps[s]=Math.sin((s+1)*seed*.923)+.38*Math.cos(s+seed);
        const norm=Math.sqrt(amps.reduce((q,x)=>q+x*x,0));
        for(let i=0;i<amps.length;i++)amps[i]/=norm;
        // Basis states have either zero or two electrons per site.
        const gram=zeroMatrix(n),spectrum=Array(n).fill(0),avg=2*particles/n;
        for(let s=0;s<amps.length;s++){
          if(count(s)===particles-1){
            const v=Array.from({length:n},(_,i)=>s&(1<<i)?0:amps[s|(1<<i)]);
            for(let i=0;i<n;i++)for(let j=0;j<n;j++)gram[i][j]+=v[i]*v[j];
          }
          const probability=amps[s]**2;
          if(!probability)continue;
          for(let k=0;k<n;k++){
            let x=0,y=0;
            for(let j=0;j<n;j++){
              const phase=2*Math.PI*k*j/n,val=2*((s>>j)&1)-avg;
              x+=val*Math.cos(phase);y+=val*Math.sin(phase);
            }
            spectrum[k]+=probability*(x*x+y*y)/(n*n);
          }
        }
        require(near(spectrum[0],0)&&near(spectrum.reduce((a,x)=>a+x,0),avg*(2-avg)),"fixed N and Parseval");
        const pairing=largestSymmetric(gram)/n;
        for(const a of [-1,-.6,.2]){
          const integrated=spectrum.reduce((v,x,k)=>v+x*(1+a*a+2*a*Math.cos(2*Math.PI*k/n)),0);
          let direct=0;
          for(let s=0;s<amps.length;s++)if(amps[s])
            for(let j=0;j<n;j++){
              const d=2*((s>>j)&1)-avg+a*(2*((s>>((j+1)%n))&1)-avg);
              direct+=amps[s]**2*d*d/n;
            }
          require(near(direct,integrated),"charge filter identity");
          require(pairing<=(Math.sqrt(direct)+Math.sqrt(direct+6/n))**2+1e-10,"finite bound");
          require(pairing<=(direct+24/n)/2+1e-10,"optimal thermodynamic coefficient and overlap");
        }
        canonicalStates++;
      }
    }
  }
  for(let k=4;k<=28;k+=2) {
    const m=k/2,diag=m/k,off=m*(k-m)/(k*(k-1));
    const gram=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>i===j?diag:off));
    require(near(largestSymmetric(gram),m*(k-m+1)/k),"plaquette Dicke mode");
    require(near(largestSymmetric(gram.map((row,i)=>row.map((v,j)=>i===j?v:0))),diag),"dephased natural mode");
  }
  // An independent exact sign calculation for the four singlet-bond plaquette.
  const edges=[[0,1,1],[2,3,1],[0,2,-1],[1,3,-1]];
  const wave=Array(256).fill(0);
  for(const [l,r,sign] of edges){
    wave[(1<<(2*l))|(1<<(2*r+1))]+=sign/(2*Math.sqrt(2));
    wave[(1<<(2*l+1))|(1<<(2*r))]-=sign/(2*Math.sqrt(2));
  }
  require(near(wave.reduce((s,x)=>s+x*x,0),1),"d-wave singlet normalization");
  for(let i=0;i<4;i++){
    const occ=wave.reduce((s,a,j)=>s+a*a*(((j>>(2*i))&1)+((j>>(2*i+1))&1)),0);
    require(near(occ,.5),"uniform four-vertex mean in occupied plaquette");
  }
  for(const w of [.04,.2,.7])for(const atom of [.05,.5]){
    for(const m of [1,4,16,128,1024]){
      const c=-atom/(w+m*atom);
      const finite=w*(1+m*c*c)+atom*(1+m*c)**2;
      require(near(finite,w+w*atom/(w+m*atom))&&finite>=w,"Bragg weight and prediction");
    }
  }
  for(const [a,b] of [[1,.2],[.9,.4],[1.7,-.52]]){
    const n=2048;let reciprocal=0;
    for(let k=0;k<n;k++)reciprocal+=1/(n*(a+2*b*Math.cos(2*Math.PI*k/n)));
    require(near(1/reciprocal,Math.sqrt(a*a-4*b*b)),"harmonic-mean formula");
  }
  for(const beta of [.2,1,4])for(const omega of [.1,1,2]){
    const tail=omega+Math.PI,ratio=(1+Math.exp(-beta*tail))/(tail*(-Math.expm1(-beta*tail)));
    require(ratio<=1/(omega*Math.tanh(.5*beta*omega)),"equal-time high-energy budget");
  }
  const wLo=.008,wHi=.072,I=2/(1/wLo+1/wHi);
  const centers=[.245,.25],weights=centers.map(H=>4*Math.sin(4*Math.PI*H)**2);
  require(near(I,.0144)&&near(I/2,.0072)&&near((wLo+wHi)/4,.02),"conditioned inverse example");
  require(near(weights[0],.0157705973710444)&&weights[1]<1e-25,"measured wavevector kernel");
  for(const epsilon of [.2,.1,.02,.005,.001]){
    const chargeVar=8*epsilon,pair=4*epsilon*(1-2*epsilon);
    require(near(pair/chargeVar,.5-epsilon),"sharp two-orbital coefficient");
    const amp=[Math.sqrt(epsilon),Math.sqrt(1-2*epsilon),Math.sqrt(epsilon)];
    require(near((amp[0]*amp[1]+amp[1]*amp[2])**2,pair),"two-orbital pair signal");
  }
  for(let i=-20;i<=40;i++){
    const h=t=>Math.min(1,Math.max(0,t/2)),t=i/10;
    require(near(h(t)+h(2-t),1),"two-charge spectral shift identity");
  }
  return {canonical_hardcore_pair_states:canonicalStates,normalized_model_charge:[7/64,63/64],
    four_cell_reference:{H_rlu:centers,weights},
    conditional_static_variance_cap:.063**2/4,
    stm_oxygen_sum_to_difference_rms:[1/Math.sqrt(12.5),1/Math.sqrt(11.1)],
    synthetic:{prediction_error:I,pair_weight_cap:I/2},checks};
}
console.log(JSON.stringify(verifyBridge(),null,2));
