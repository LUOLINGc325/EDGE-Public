// Run using node verify.mjs. Matrices are Hermitian [[a,x+iy],[x-iy,b]].
function verify() {
  const M=(a,x,y,b)=>({a,x,y,b});
  const scale=(s,A)=>M(s*A.a,s*A.x,s*A.y,s*A.b);
  const sum=(A,B)=>M(A.a+B.a,A.x+B.x,A.y+B.y,A.b+B.b);
  const sub=(A,B)=>sum(A,scale(-1,B));
  const pole=(a,x,y)=>M(a,a*x,a*y,a*(x*x+y*y));
  const dark=b=>M(0,0,0,b);
  const det=A=>A.a*A.b-A.x*A.x-A.y*A.y;
  const sech=A=>A.a===0?0:A.b-(A.x*A.x+A.y*A.y)/A.a;
  const witness=(A,tx,ty,r)=>A.b-2*(tx*A.x+ty*A.y)+A.a*(tx*tx+ty*ty-r*r);
  const report={};
  let checks=0;
  const near=(a,b)=>{
    if(Math.abs(a-b)>2e-10*(1+Math.abs(a)+Math.abs(b))) throw Error("equality "+[a,b]);
    checks++;
  };
  const le=(a,b)=>{
    if(a>b+2e-10*(1+Math.abs(a)+Math.abs(b))) throw Error("inequality "+[a,b]);
    checks++;
  };
  const matNear=(A,B)=>{for(const k of ["a","x","y","b"])near(A[k],B[k]);};
  // The closure floor and a realization with two collinear endpoints of a disk.
  // These endpoints lie on a chord through the requested ratio mean, normal
  // to the vector from the disk center; the mean and either endpoint are legal.
  const realize=(A,tx,ty,r,budget)=>{
    if(A.a===0){near(A.x,0);near(A.y,0);return {requiredDark:A.b};}
    const mx=A.x/A.a,my=A.y/A.a,dx=mx-tx,dy=my-ty;
    const Vmax=A.a*Math.max(0,r*r-dx*dx-dy*dy);
    const residual=Math.max(0,sech(A));
    const varUsed=Math.min(residual,Vmax);
    const left=Math.max(0,residual-varUsed);
    const pure=Math.min(left,budget), intrinsic=left-pure;
    const n=Math.hypot(dx,dy), px=n===0?1:-dy/n,py=n===0?0:dx/n,sd=Math.sqrt(varUsed/A.a);
    const t1=[mx+sd*px,my+sd*py],t2=[mx-sd*px,my-sd*py];
    le(Math.hypot(t1[0]-tx,t1[1]-ty),r);
    le(Math.hypot(t2[0]-tx,t2[1]-ty),r);
    const first=sum(pole(A.a/2,...t1),dark(intrinsic));
    matNear(sum(sum(first,pole(A.a/2,...t2)),dark(pure)),A);
    near(intrinsic,Math.max(0,witness(A,tx,ty,r)-budget));
    return {intrinsic,variance:varUsed,dark:pure};
  };
  let seed=783671;
  const random=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;};
  for(let k=0;k<150;k++){
    const tx=2*random()-1,ty=2*random()-1,r=.01+random(),a=.1+random();
    const theta=2*Math.PI*random(),rad=r*random();
    const x=tx+rad*Math.cos(theta),y=ty+rad*Math.sin(theta);
    const A=sum(pole(a,x,y),dark(1.5*random()));
    realize(A,tx,ty,r,random()*.25);
    const l=.1+random(),h=l+.1+random();
    const U=pole(random(),random(),random()),V=sum(pole(random(),random(),random()),dark(.03));
    const K=sum(U,V),F=sum(scale(l*l,U),scale(h*h,V));
    const lo=scale(1/(h*h-l*l),sub(scale(h*h,K),F));
    const hi=scale(1/(h*h-l*l),sub(F,scale(l*l,K)));
    matNear(U,lo);matNear(V,hi);
    const left=sech(K);
    const mean=[K.x/K.a,K.y/K.a];
    const within=sech(U)+sech(V);
    const between=[U,V].reduce((t,T)=>t+T.a*((T.x/T.a-mean[0])**2+(T.y/T.a-mean[1])**2),0);
    near(left,within+between);
  }
  const example=M(1,.4,.1,.33);
  report.single_bin=realize(example,.35,.05,.2,.025);
  const U=M(1,0,0,.5),V=M(1,0,0,0),K=sum(U,V),F=sum(U,scale(9,V));
  const darkCost=A=>Math.max(0,witness(A,0,0,.5));
  report.bands={K,F,dark_if_collapsed:darkCost(K),dark_if_resolved:darkCost(U)+darkCost(V),given_dark_budget:.10};
  near(report.bands.dark_if_collapsed,0);near(report.bands.dark_if_resolved,.25);
  // Cross-response weight floor and its saturating positive remainder.
  for(const [a,b,s] of [[1,1,.3],[.1,1,.25],[0,2,0],[.4,.4,.4]]) {
    const low=Math.min(a,b);
    const W=s===0?0:(s<=low?2*s:low+s*s/low);
    let u=0,v=0;
    if(s>0){u=s<=low?s:(a===low?low:s*s/low);v=s*s/u;}
    le(u,a);le(v,b);near(u+v,W);near(u*v,s*s);
  }
  const A=pole(1,1,0),B=pole(1,-1,0);
  near(det(A),0);near(det(B),0);near(det(sum(A,B)),4);
  report.material_numbers={relative_diffracting_amplitude_if_equal_transfer:1/Math.sqrt(50),
    nematic_second_moment_floor_from_reported_areas:.45*.3**2,
    reference_q_charge_rlu:.235,ybco_tested_half_q_rlu:.327/2};
  report.checks=checks;
  return report;
}
console.log(JSON.stringify(verify(),null,2));
