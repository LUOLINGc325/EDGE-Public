// Run with node window-verify.mjs. Exact discrete sums up to rounding.
function windowVerify() {
  let checks=0;
  function check(v,m){if(!v)throw Error(m);checks++;}
  function conditional(eps,volume){
    const probabilities=[eps,1-2*eps,eps],amp=probabilities.map(Math.sqrt);
    const snapshots=new Map();
    let law=new Float64Array([1]);
    for(let size=1;size<=volume;size++){
      const next=new Float64Array(law.length+2);
      for(let i=0;i<law.length;i++){
        next[i]+=law[i]*eps;next[i+1]+=law[i]*(1-2*eps);next[i+2]+=law[i]*eps;
      }
      law=next;if(size>=volume-2)snapshots.set(size,law);
    }
    const prob=(size,s)=>snapshots.get(size)[s+size]||0;
    const total=prob(volume,0),single=probabilities.map((p,i)=>p*prob(volume-1,1-i)/total);
    let off=0;
    for(let u=-1;u<=0;u++)for(let v=0;v<=1;v++){
      off+=amp[u+1]*amp[v+1]*amp[u+2]*amp[v]*prob(volume-2,-u-v)/total;
    }
    const diagonal=single[1]+single[2],variance=4*(single[0]+single[2]);
    return {P:(diagonal+(volume-1)*off)/volume,w:volume/(volume-1)*variance};
  }
  const projection=[];
  for(const eps of [.02,.1,.23]){
    const pInf=4*eps*(1-2*eps),wInf=8*eps;
    let previous=Infinity;
    for(const v of [128,256,512,1024,2048]){
      const x=conditional(eps,v),error=Math.abs(x.P-pInf)+Math.abs(x.w-wInf);
      check(error<previous,"fixed-number local central limit");previous=error;
      check(x.P>=0&&x.w>=0,"positivity");
      if(v===2048){
        check(error<.002,"finite-size comparison, absolute tolerance at V=2048");
        projection.push({epsilon:eps,volume:v,...x,pInf,wInf,error});
      }
    }
  }
  const side=.25,area=side**2,gamma=(side-Math.sin(Math.PI*side)/Math.PI)**2;
  check(Math.abs(2*.02*area**2-.00015625)<1e-14&&gamma>0,"one-window constants");
  for(let trial=1;trial<=30;trial++){
    const n=512;
    let inverse=0,mass=0;
    for(let k=0;k<n;k++){
      const w=.003+(1+.8*Math.cos(2*Math.PI*k/n))**(1+trial/10);
      inverse+=1/(n*w);
      if(k<n/4)mass+=w/n;
    }
    check(mass+1e-13>=.25**2/inverse,"partial spectral support constraint");
  }
  return {square_window_area:area,onsite_mass_floor_if_P_is_point_020:2*.02*area**2,
    plaquette_window_gram_smallest:gamma,canonical_two_orbital_checks:projection,checks};
}
console.log(JSON.stringify(windowVerify(),null,2));
