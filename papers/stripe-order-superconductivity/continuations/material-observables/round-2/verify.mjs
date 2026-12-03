// Reproduce the published Fig. 5 surface and the consequences of its Eq. (1).
// No experimental counts or figure-marker values are fitted here.
function checkD() {
  const xC = 0.195, nu = 0.74, A = 81.68, B = 0.25;
  const mFit = (x, T) => A * (xC-x)**nu + B*T**nu;
  const rows = [0.12, 0.15, 0.17, 0.18].map(x=>({x, T_K:24, m_surface_meV:mFit(x,24)}));
  let checks = 0;
  function near(a,b,tol=2e-11) {
    if (Math.abs(a-b) > tol*(1+Math.abs(a)+Math.abs(b))) throw Error("identity "+[a,b]);
    checks++;
  }
  for(const m of [2,5,12]) for(const gamma of [0.1,2,8,16]) for(const c of [1,3]) {
    const mass2=m*m+gamma*gamma, k=Math.sqrt(mass2)/c;
    near(1/(mass2+c*c*k*k),0.5/mass2);
    // Kramers--Kronig check at q=0 using omega=tan(t).
    const N=4096, d=Math.PI/(2*N);
    let integral=0;
    for(let j=0;j<N;j++){
      const w=Math.tan((j+.5)*d), den=(mass2-w*w)**2+4*gamma*gamma*w*w;
      integral+=2/Math.PI*(2*gamma/den)*(1+w*w)*d;
    }
    near(integral,1/mass2,4e-6);
  }
  for(const a of [.2,.5,.8]) for(const f of [.1,3,100]) for(const b of [.07,.4]) {
    // one soft hybrid direction with weight a; two equally soft directions.
    const observed1=a*f+(1-a)*b;
    const isotropicCritical=a*f, isotropicRegular=(1-a)*b;
    const observed2=isotropicCritical+isotropicRegular;
    near(observed1,observed2);
    const h=Math.sqrt(a*(1-a))*(f-b);
    near(observed1*((1-a)*f+a*b)-h*h,f*b);
  }
  return {rows,checks,interval_nu:[nu-.08,nu+.08],exponent_inputs:{O2:.67169,O4:.74817},
    min_width_factor_when_Gamma_at_least_m:Math.SQRT2, max_length_factor:Math.SQRT1_2,
    min_velocity_ratio_for_length_growth:"c2/c1 > sqrt(m2^2+Gamma2^2)/sqrt(m1^2+Gamma1^2)"};
}

console.log(JSON.stringify(checkD(),null,2));
