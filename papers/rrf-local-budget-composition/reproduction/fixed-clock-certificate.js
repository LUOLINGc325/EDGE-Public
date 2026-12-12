"use strict";

/*
 * Exact certificate for the weak-weak equal-contact curvature lemma.
 * Builds all polynomials from the displayed rational identities.
 * Every decisive arithmetic operation is integer BigInt arithmetic.
 * No CAS, numerical sampling, root approximation, or proof assistant is used.
 * Run runWeakWeakEqualContactCertificate() in JavaScript; ordinary Node also
 * prints the returned report through the guarded console call below.
 */

function runWeakWeakEqualContactCertificate() {
  const checks = [];
  function assert(name, ok) {
    if (!ok) throw new Error("Certificate failed: " + name);
    checks.push(name);
  }

  // Sparse bivariate integer polynomials. Keys are "firstExponent,secondExponent".
  function p(c=0n) { return c === 0n ? new Map() : new Map([["0,0",BigInt(c)]]); }
  function mon(i,j,c=1n) { return c === 0n ? new Map() : new Map([[i+","+j,BigInt(c)]]); }
  function add(...xs) {
    const r=new Map();
    for (const x of xs) for (const [k,c] of x) {
      const v=(r.get(k)||0n)+c;
      if (v===0n) r.delete(k); else r.set(k,v);
    }
    return r;
  }
  function sc(x,c) {
    c=BigInt(c);
    return c===0n ? new Map() : new Map([...x].map(([k,v])=>[k,v*c]));
  }
  function mul(...xs) {
    let r=p(1n);
    for (const x of xs) {
      const out=new Map();
      for (const [ka,a] of r) {
        const [ia,ja]=ka.split(",").map(Number);
        for (const [kb,b] of x) {
          const [ib,jb]=kb.split(",").map(Number),key=(ia+ib)+","+(ja+jb);
          out.set(key,(out.get(key)||0n)+a*b);
        }
      }
      r=new Map([...out].filter(([,v])=>v!==0n));
    }
    return r;
  }
  function pow(x,n) { let r=p(1n); for(let i=0;i<n;i++)r=mul(r,x); return r; }
  function derivative(x,axis) {
    const r=new Map();
    for(const [key,c] of x) {
      const d=key.split(",").map(Number),n=d[axis];
      if(n) { d[axis]--; r.set(d.join(","),c*BigInt(n)); }
    }
    return r;
  }
  function entries(x) {
    return [...x].map(([k,c])=>{const[i,j]=k.split(",").map(Number);return{i,j,c};})
      .sort((a,b)=>b.i-a.i||b.j-a.j);
  }
  function leading(x) { return entries(x)[0]||null; }
  function divideExact(x,y) {
    let rem=new Map(x),q=new Map(),dy=leading(y),guard=0;
    if(!dy)throw new Error("zero polynomial divisor");
    while(rem.size) {
      if(++guard>100000)throw new Error("polynomial division guard");
      const dx=leading(rem);
      if(dx.i<dy.i||dx.j<dy.j||dx.c%dy.c!==0n)return null;
      const term=mon(dx.i-dy.i,dx.j-dy.j,dx.c/dy.c);
      q=add(q,term); rem=add(rem,sc(mul(term,y),-1n));
    }
    return q;
  }
  function same(name,x,y) { assert(name,add(x,sc(y,-1n)).size===0); }
  function divided(name,x,y) {
    const q=divideExact(x,y);
    assert(name,q!==null);
    same(name+" multiplication readback",x,mul(y,q));
    return q;
  }

  // Self-contained SHA-256 over the ASCII canonical coefficient listing.
  function sha256(s) {
    const K=[
      0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
    ];
    const h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
    const bytes=Array.from(s,c=>c.charCodeAt(0));
    if(bytes.some(x=>x>127))throw new Error("SHA input must be ASCII");
    const bitLength=bytes.length*8;
    bytes.push(128); while(bytes.length%64!==56)bytes.push(0);
    for(let i=7;i>=0;i--)bytes.push(Math.floor(bitLength/2**(8*i))&255);
    const rr=(x,n)=>(x>>>n)|(x<<(32-n));
    for(let off=0;off<bytes.length;off+=64) {
      const w=Array(64).fill(0);
      for(let i=0;i<16;i++)w[i]=((bytes[off+4*i]<<24)|(bytes[off+4*i+1]<<16)|(bytes[off+4*i+2]<<8)|bytes[off+4*i+3])>>>0;
      for(let i=16;i<64;i++) {
        const a=w[i-15],b=w[i-2];
        const s0=rr(a,7)^rr(a,18)^(a>>>3),s1=rr(b,17)^rr(b,19)^(b>>>10);
        w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0;
      }
      let [a,b,c,d,e,f,g,z]=h;
      for(let i=0;i<64;i++) {
        const S1=rr(e,6)^rr(e,11)^rr(e,25),ch=(e&f)^(~e&g);
        const t1=(z+S1+ch+K[i]+w[i])>>>0;
        const S0=rr(a,2)^rr(a,13)^rr(a,22),maj=(a&b)^(a&c)^(b&c),t2=(S0+maj)>>>0;
        z=g;g=f;f=e;e=(d+t1)>>>0;d=c;c=b;b=a;a=(t1+t2)>>>0;
      }
      const v=[a,b,c,d,e,f,g,z];for(let i=0;i<8;i++)h[i]=(h[i]+v[i])>>>0;
    }
    return h.map(x=>x.toString(16).padStart(8,"0")).join("");
  }
  assert("SHA-256 empty test",sha256("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
  assert("SHA-256 abc test",sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");

  function canonical(x) { return entries(x).map(v=>v.i+","+v.j+":"+v.c+"\n").join(""); }
  function stats(x) {
    const es=entries(x),cs=es.map(v=>v.c);
    return {
      terms:es.length,
      negative_terms:cs.filter(c=>c<0n).length,
      positive_terms:cs.filter(c=>c>0n).length,
      first_degree:Math.max(...es.map(v=>v.i)),
      second_degree:Math.max(...es.map(v=>v.j)),
      total_degree:Math.max(...es.map(v=>v.i+v.j)),
      minimum_nonzero_coefficient:cs.reduce((a,b)=>a<b?a:b).toString(),
      constant_coefficient:(x.get("0,0")||0n).toString(),
      sha256:sha256(canonical(x))
    };
  }
  function positive(name,x,count) {
    const s=stats(x);
    assert(name+" exact nonzero coefficient count",s.terms===count);
    assert(name+" all nonzero coefficients strictly positive",s.positive_terms===count&&s.negative_terms===0);
    return s;
  }

  const e=mon(1,0),z=mon(0,1),one=p(1n),nu=add(one,sc(e,-1n)),mu=add(one,sc(e,-3n));
  const side=add(nu,sc(pow(z,2),-2n));
  const T=add(mul(add(one,sc(e,3n)),pow(z,2)),sc(mul(e,nu),-1n));
  const K=add(mul(mu,pow(z,2)),mul(add(one,e),z),sc(mul(e,nu),2n));
  const V=add(sc(mul(add(one,sc(pow(e,2),3n)),pow(z,2)),2n),mul(pow(nu,2),add(one,sc(e,3n))));
  const S=sc(add(sc(pow(z,3),2n),sc(mul(add(one,sc(e,-2n)),pow(z,2)),2n),
    mul(nu,add(sc(pow(e,2),3n),sc(e,-2n),p(2n)),z),
    sc(mul(e,nu,add(p(2n),sc(e,-3n))),-1n)),4n);
  const a=mul(z,K),d=mul(add(one,sc(z,-1n)),T),plus=add(a,d),minus=add(a,sc(d,-1n));
  const B0=add(sc(pow(a,2),-1n),sc(mul(a,d),6n),sc(pow(d,2),-1n));
  const R0=add(pow(a,2),sc(mul(a,d),-4n),sc(pow(d,2),7n));

  // Den = 2 V (1-z)^2 T^2 plus^2 minus^2.
  // Nf/Den = f - f0(q), Ng/Den = 1/t^2 - invt0^2(q).
  const Nf=add(mul(S,add(one,sc(z,-1n)),pow(T,2),pow(plus,2),pow(minus,2)),
    sc(mul(V,a,pow(minus,3),R0),-2n));
  const Ng=sc(mul(V,pow(add(one,sc(z,-1n)),2),pow(plus,2),
    add(sc(mul(e,pow(z,2),pow(add(one,sc(pow(z,2),-1n)),2),pow(minus,2)),4n),
      sc(mul(pow(T,2),B0),-1n))),2n);

  // g_low = f + 1/(64 t^2).
  // g_high = f + q^2/(24 t^2), q=2a/d.
  const Plow=divided("low exact side factor",add(sc(Nf,64n),Ng),sc(side,2n));
  const Phigh=divided("high exact side factor",add(sc(mul(pow(d,2),Nf),6n),mul(pow(a,2),Ng)),
    sc(mul(pow(add(one,sc(z,-1n)),2),side),2n));
  const base={low:stats(Plow),high:stats(Phigh)};

  // Analytic-domain identities used in the proof.
  same("q budget identity",add(mul(z,K),sc(mul(add(one,z),T),-1n)),
    mul(e,add(one,sc(z,3n)),side));
  const qzNumerator=add(mul(derivative(sc(a,2n),1),d),sc(mul(sc(a,2n),derivative(d,1)),-1n));
  const Qside=sc(side,-1n);
  const qzPositive=sc(mul(nu,add(
    mul(add(one,sc(e,3n)),pow(Qside,2)),
    sc(mul(add(one,e),add(nu,sc(mul(e,z),3n)),Qside),2n),
    mul(mu,add(one,e),add(nu,sc(mul(e,z),2n)))
  )),1n);
  same("Q-high q_z positive decomposition",qzNumerator,qzPositive);

  const B=add(p(7n),sc(z,-3n),sc(pow(z,2),-19n),sc(pow(z,3),15n));
  same("B factorization",B,mul(add(one,sc(z,-1n)),add(p(7n),sc(z,4n),sc(pow(z,2),-15n))));
  same("B lower-gap positivity identity",add(B,p(-5n),sc(z,9n)),
    add(p(2n),mul(z,add(p(2n),sc(z,-3n)),add(p(3n),sc(z,-5n)))));
  same("q>7 domain polynomial",add(sc(a,2n),sc(d,-7n)),
    add(sc(mul(add(p(7n),sc(z,-3n)),pow(e,2)),-1n),mul(B,e),sc(mul(pow(z,2),add(p(5n),sc(z,-9n))),-1n)));

  // Low domain:
  // e=X/[3(1+X)],
  // z=-(3+2X+6Y+6XY)/[6(1+X)(1+Y)], X,Y>0.
  const X=e,Y=z;
  const lowEntries=entries(Plow),Ltotal=Math.max(...lowEntries.map(v=>v.i+v.j)),Lz=Math.max(...lowEntries.map(v=>v.j));
  assert("low clearing degrees",Ltotal===26&&Lz===20);
  const en=sc(X,2n),ed=sc(add(one,X),6n);
  const zn=sc(add(p(3n),sc(X,2n),sc(Y,6n),sc(mul(X,Y),6n)),-1n),yd=add(one,Y);
  const cache={};
  function cp(key,x,n) { const k=key+":"+n;return cache[k]||(cache[k]=pow(x,n)); }
  let Low=new Map();
  for(const v of lowEntries)Low=add(Low,sc(mul(cp("len",en,v.i),cp("lzn",zn,v.j),
    cp("led",ed,Ltotal-v.i-v.j),cp("lyd",yd,Lz-v.j)),v.c));
  const lowResult=positive("low transformed polynomial",Low,557);

  // High large-z block: 5/9<=z<1, 0<e<1/3.
  // e=X/[3(1+X)], z=(5+9Y)/[9(1+Y)], X>0,Y>=0.
  const highEntries=entries(Phigh),He=Math.max(...highEntries.map(v=>v.i)),Hz=Math.max(...highEntries.map(v=>v.j));
  assert("high original degrees",He===18&&Hz===24);
  const he=X,hed=sc(add(one,X),3n),hzn=add(p(5n),sc(Y,9n)),hzd=sc(add(one,Y),9n);
  let Large=new Map();
  for(const v of highEntries)Large=add(Large,sc(mul(cp("hen",he,v.i),cp("hed",hed,He-v.i),
    cp("hzn",hzn,v.j),cp("hzd",hzd,Hz-v.j)),v.c));
  const largeResult=positive("high large-z transformed polynomial",Large,475);
  assert("high z=5/9 seam has a positive constant term",BigInt(largeResult.constant_coefficient)>0n);

  // High small-z block: 0<z<5/9, z^2(5-9z)/B(z)<e<z^2.
  // First Phigh(eta*z^2,z)=z^16 R(eta,z).
  const zfactor=Math.min(...highEntries.map(v=>2*v.i+v.j));
  assert("high small-z extracted power",zfactor===16);
  const Rentries=highEntries.map(v=>({i:v.i,j:2*v.i+v.j-zfactor,c:v.c}));
  assert("high small-z R degrees",Math.max(...Rentries.map(v=>v.i))===18&&Math.max(...Rentries.map(v=>v.j))===26);
  // eta=[(5-9z)+B(z)X]/[B(z)(1+X)].
  // Clear [B(z)(1+X)]^18, then substitute z=5Y/[9(1+Y)].
  function binom(n,k) { let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r; }
  function umul(a,b) {
    const r=Array(a.length+b.length-1).fill(0n);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];
    return r;
  }
  function upow(a,n) { let r=[1n];for(let i=0;i<n;i++)r=umul(r,a);return r; }
  const Bu=[7n,-3n,-19n,15n],Nu=[5n,-9n],combos=Array.from({length:19},(_,i)=>umul(upow(Nu,i),upow(Bu,18-i)));
  let SmallStage=new Map();
  for(const v of Rentries)for(let i=0;i<=v.i;i++) {
    const cz=combos[i],co=v.c*binom(v.i,i);
    for(let bx=0;bx<=18-v.i;bx++) {
      const xx=v.i-i+bx,cx=co*binom(18-v.i,bx);
      for(let zz=0;zz<cz.length;zz++) {
        const key=xx+","+(v.j+zz);
        SmallStage.set(key,(SmallStage.get(key)||0n)+cx*cz[zz]);
      }
    }
  }
  SmallStage=new Map([...SmallStage].filter(([,c])=>c!==0n));
  const stageEntries=entries(SmallStage),Sz=Math.max(...stageEntries.map(v=>v.j));
  assert("high small-z second clearing degree",Sz===80);
  let Small=new Map();
  for(const v of stageEntries) {
    const co=v.c*5n**BigInt(v.j)*9n**BigInt(Sz-v.j);
    for(let j=0;j<=Sz-v.j;j++) {
      const key=v.i+","+(v.j+j);
      Small.set(key,(Small.get(key)||0n)+co*binom(Sz-v.j,j));
    }
  }
  Small=new Map([...Small].filter(([,c])=>c!==0n));
  const smallResult=positive("high small-z transformed polynomial",Small,1539);

  const results={base_polynomials:base,low:lowResult,high_large_z:largeResult,high_small_z:smallResult};
  assert("low base polynomial hash",base.low.sha256==="d5fb31a47f94f9c2bd3bce57a7ad6d1856abff64301bba0bf47efa229d15702e");
  assert("high base polynomial hash",base.high.sha256==="4a7904b12b04857d33906ca4928dc266300681829ffee786d255555073a6c7c5");
  const EXPECTED_HASHES={"low":"0d5e167104f1e5020784f4e2cdec2bdd420ac80333c92cea9cc9728a880cb41d","high_large_z":"1c9b2d65ae756a34eb7477d9332f2621731cf1a5b1ebe7b5d2ea722d1dc53b41","high_small_z":"fd181c866769d8c0cbb718c6d3b460d504e3bdeeef0fbc2c26b45ef7a56743a8"};
  if(EXPECTED_HASHES)for(const [key,value]of Object.entries(EXPECTED_HASHES))assert(key+" coefficient hash",results[key].sha256===value);

  return {
    schema:"weak-weak-equal-contact-exact-polynomial-certificate-v1",
    proof_scope:"Strict curvature ordering for two physical nonbudget weak contacts with identical t>1 and k; analytic domain proof is in Part M.",
    checks_passed:checks.length,checks,
    coefficient_canonicalization:"Descending first exponent, then descending second exponent; ASCII i,j:coefficient followed by newline.",
    clearing_factors:{
      low:"[6(1+X)]^26 (1+Y)^20",
      high_large_z:"[3(1+X)]^18 [9(1+Y)]^24",
      high_small_z_stage_1:"Phigh(eta*z^2,z)=z^16 R(eta,z); multiply by [B(z)(1+X)]^18",
      high_small_z_stage_2:"[9(1+Y)]^80"
    },
    ...results,
    arithmetic:"BigInt polynomial construction, exact division, and coefficient signs; SHA-256 uses exact 32-bit integer operations.",
    floating_point_used_for_positivity:false
  };
}


function runGlobalFixedClockIdentities() {

const scalar=n=>new Map(BigInt(n)===0n?[]:[["0,0",BigInt(n)]]);
const mon=(z,e,c=1n)=>new Map([[z+","+e,BigInt(c)]]);
function add(a,b,m=1n) {
  const o=new Map(a);
  for(const [k,v] of b) {
    const c=(o.get(k)||0n)+m*v;
    if(c===0n)o.delete(k);else o.set(k,c);
  }
  return o;
}
function mul(a,b) {
  const o=new Map();
  for(const [ka,va]of a)for(const [kb,vb]of b) {
    const a0=ka.split(",").map(Number),b0=kb.split(",").map(Number);
    const k=(a0[0]+b0[0])+","+(a0[1]+b0[1]);
    const c=(o.get(k)||0n)+va*vb;
    if(c===0n)o.delete(k);else o.set(k,c);
  }
  return o;
}
const sc=(p,n)=>mul(p,scalar(n)), sq=p=>mul(p,p);
function df(p,axis) {
  const o=new Map();
  for(const [k,c]of p) {
    const a=k.split(",").map(Number),n=a[axis];
    if(n){a[axis]--;o.set(a.join(","),c*BigInt(n));}
  }
  return o;
}
const checks=[];
function eq(label,a,b) {
  if(add(a,b,-1n).size)throw new Error("FAILED: "+label);
  checks.push(label);
}
const one=scalar(1n), z=mon(1,0), e=mon(0,1);
const nu=add(one,e,-1n),mu=add(one,sc(e,3),-1n);
const zp=add(one,z),zm=add(one,z,-1n),z2=sq(z),ez2=add(e,z2);
const T=add(mul(add(one,sc(e,3)),z2),mul(e,nu),-1n);
const Q=add(add(mul(add(one,sc(e,3)),sq(z2)),
                 mul(add(one,sc(sq(e),3)),z2)),mul(e,nu));
const E=add(add(sc(z2,2),sc(mul(nu,z),2)),nu);
const V=add(sc(mul(add(one,sc(sq(e),3)),z2),2),
            mul(sq(nu),add(one,sc(e,3))));
const Lh=add(add(add(one,sc(e,2),-1n),sc(sq(e),3)),sc(z,2));
eq("fixed-t coefficient of de",
   add(sc(mul(e,df(T,1)),2),T,-1n),
   sc(mul(mu,ez2),-1));
eq("fixed-t coefficient of dz",
   add(mul(mul(df(T,0),z),add(one,z2,-1n)),
       mul(T,add(one,sc(z2,3),-1n)),-1n),
   Q);
eq("rate derivative along a fixed-height contact",
   add(Q,mul(mul(mu,ez2),add(one,z2,-1n)),-1n),
   sc(sq(ez2),2));
const nh=mul(e,add(nu,sc(z,2))),dh=mul(mul(z,zp),mu);
eq("partial derivative h_e",
   add(mul(df(nh,1),dh),mul(nh,df(dh,1)),-1n),
   mul(mul(Lh,z),zp));
eq("partial derivative h_z",
   add(mul(df(nh,0),dh),mul(nh,df(dh,0)),-1n),
   sc(mul(mul(e,E),mu),-1));
eq("global material monotonicity factor",
   add(sc(mul(Lh,Q),2),mul(mul(mul(E,sq(mu)),ez2),zm),-1n),
   mul(mul(add(one,sc(z,3)),ez2),V));
eq("global clock monotonicity factor",
   add(mul(mul(nu,mu),sq(ez2)),mul(add(one,e),Q)),
   mul(ez2,V));
eq("strict clock elasticity upper bound",
   add(add(nu,sc(z,2)),mul(nu,add(one,sc(z,3))),-1n),
   sc(mul(mu,z),-1));

const Z=add(add(sc(mul(add(one,sc(e,3)),z2),2),
               sc(mul(add(one,e),z),4)),add(one,sc(sq(e),3)));
const S=sc(add(
  add(sc(mul(z2,z),2),sc(mul(add(one,sc(e,2),-1n),z2),2)),
  add(mul(mul(nu,add(add(sc(sq(e),3),sc(e,2),-1n),scalar(2))),z),
      sc(mul(mul(e,nu),add(scalar(2),sc(e,3),-1n)),-1))
),4);
eq("fixed-material h differential system",
   sc(mul(zp,Lh),2),add(mul(mu,E),Z));
eq("fixed-material clock determinant",
   add(mul(nu,Z),sc(mul(add(one,e),E),2),-1n),sc(V,-1));
eq("physical endpoint curvature numerator",
   add(mul(nu,add(mul(zp,Z),
                  sc(mul(add(z,sc(e,3),-1n),E),2))),
       mul(V,zm),-1n),S);
return {checks_passed:checks.length,checks,arithmetic:"Exact BigInt polynomial identities."};

}
function runCompleteFixedClockCertificate() {
  const local=runWeakWeakEqualContactCertificate();
  const global=runGlobalFixedClockIdentities();
  return {
    schema:"complete-fixed-clock-exact-certificate-v1",
    checks_passed:local.checks_passed+global.checks_passed,
    local_curvature:local,
    global_derivatives:global,
    arithmetic:"BigInt polynomial construction, exact division, convolution and coefficient signs; hashes use exact 32-bit integer operations.",
    floating_point_sign_tests:false
  };
}
if(typeof console!=="undefined"&&typeof console.log==="function") {
  console.log(JSON.stringify(runCompleteFixedClockCertificate(),null,2));
}
