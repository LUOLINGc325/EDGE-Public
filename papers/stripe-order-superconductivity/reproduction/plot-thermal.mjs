import {readFileSync, writeFileSync} from "node:fs";
import {createHash} from "node:crypto";
// node plot-thermal.mjs /path/to/d3.js output.svg
// Source: https://github.com/d3/d3/blob/v3.5.17/d3.js
const source=readFileSync(process.argv[2],"utf8");
if(createHash("sha256").update(source).digest("hex")!=="0c0b24005903a9d71beb93837fc1fc618b81780f14601c729030227c16b3ef51")throw Error("D3 source does not match the pinned release file");
const lib={exports:{}};
const d3=new Function("module","exports",source+"\nreturn module.exports;")(lib,lib.exports);
function thermalFigure(d3) {
  const bc=2*Math.log(1+Math.sqrt(2));
  function d(r) {
    if(r<=0)return 1;
    if(r>=1)return 0;
    const b=bc/r;
    const c4=(2*Math.tanh(b/2)-1)/(2*Math.tanh(b/2)-Math.tanh(b));
    const c2=2*(1-Math.tanh(b))/(2*Math.tanh(b/2)-Math.tanh(b));
    const m=b>80?1:Math.pow(-Math.expm1(-4*Math.log(Math.sinh(b/2))),1/8);
    function J(u,w) {
      const z=Math.exp(-2*u*b),t=Math.exp(-2*w*b);
      const cross=u===w?2*b*z:(t-z)/(u-w);
      return ((1-z*t)/(u+w)-cross)/((1+z)*(1+t));
    }
    return 2*m*(c4*c4*J(1,1)+2*c4*c2*J(1,.5)+c2*c2*J(.5,.5));
  }
  const out=['<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="0 0 860 385">',
    '<title id="title">Thermal displacement of the scaled pressure corners</title>',
    '<desc id="desc">The dimensionless displacement approaches one at zero temperature and zero at the classical Ising critical point, with a limiting one-eighth power. Hopping tends to zero before temperature is varied.</desc>',
    '<rect x="0" y="0" width="860" height="385" fill="white"/>',
    '<g font-family="Arial, sans-serif" fill="#18252c">'];
  function textAt(x,y,s,opt=''){out.push('<text x="'+x+'" y="'+y+'" '+opt+'>'+s+'</text>');}
  function rule(x1,y1,x2,y2,opt=''){out.push('<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" '+opt+'/>');}
  textAt(46,35,"Thermal displacement of the two density boundaries",'font-size="22" font-weight="600"');
  textAt(46,60,"Square-lattice model in the weak-hopping limit",'font-size="15" fill="#455a64"');
  const l=69,r=517,top=94,bt=310;
  const X=d3.scale.linear().domain([0,1]).range([l,r]);
  const Y=d3.scale.linear().domain([0,1.04]).range([bt,top]);
  for(const y of [0,.25,.5,.75,1]) {rule(l,Y(y),r,Y(y),'stroke="#d9e3e6"');textAt(l-10,Y(y)+4,d3.format(".2f")(y),'text-anchor="end" font-size="12"');}
  for(const x of [0,.25,.5,.75,1]) {rule(X(x),bt,X(x),bt+4,'stroke="#3d4b50"');textAt(X(x),bt+20,d3.format(".2f")(x),'text-anchor="middle" font-size="12"');}
  rule(l,bt,r,bt,'stroke="#3d4b50"');rule(l,top,l,bt,'stroke="#3d4b50"');
  textAt((l+r)/2,bt+47,"Temperature  T / Tᵢ",'text-anchor="middle" font-size="15"');
  textAt(l,top-10,"d",'font-size="16" font-style="italic"');
  const samples=[];
  for(let i=0;i<=600;i++){const x=1-(1-i/600)**6;samples.push([x,d(x)]);}
  const line=d3.svg.line().x(p=>X(p[0])).y(p=>Y(p[1]));
  out.push('<path d="'+line(samples)+'" fill="none" stroke="#106759" stroke-width="3"/>');
  const rx=bc/2,dy=d(rx);
  out.push('<circle cx="'+X(rx)+'" cy="'+Y(dy)+'" r="4" fill="#a84028"/>');
  textAt(X(rx)-8,Y(dy)+23,"v/T = 2",'text-anchor="end" fill="#903a25" font-size="13"');
  const l2=594,r2=816,t2=110,b2=267;
  const X2=d3.scale.linear().domain([-8,-2]).range([l2,r2]);const Y2=d3.scale.linear().domain([-1.03,-.12]).range([b2,t2]);
  for(const ex of [-8,-6,-4,-2]){rule(X2(ex),b2,X2(ex),b2+4,'stroke="#3d4b50"');textAt(X2(ex),b2+19,"10"+({"-8":"⁻⁸","-6":"⁻⁶","-4":"⁻⁴","-2":"⁻²"})[ex],'text-anchor="middle" font-size="12"');}
  for(const y of [.1,.2,.4,.6]){rule(l2,Y2(Math.log10(y)),r2,Y2(Math.log10(y)),'stroke="#d9e3e6"');textAt(l2-8,Y2(Math.log10(y))+4,y,'text-anchor="end" font-size="12"');}
  rule(l2,t2,l2,b2,'stroke="#3d4b50"');rule(l2,b2,r2,b2,'stroke="#3d4b50"');
  textAt(l2,top-10,"Near the Ising temperature",'font-size="16" font-weight="600"');
  const curve=[];for(let i=0;i<=150;i++){const log=-8+i*6/150;curve.push([log, Math.log10(d(1-10**log))]);}
  const line2=d3.svg.line().x(p=>X2(p[0])).y(p=>Y2(p[1]));
  out.push('<path d="'+line2(curve)+'" fill="none" stroke="#106759" stroke-width="2.8"/>');
  textAt((l2+r2)/2,b2+43,"1 − T / Tᵢ  (log scale)",'text-anchor="middle" font-size="14"');
  textAt((l2+r2)/2,b2+68,"Limiting log–log slope  1/8",'text-anchor="middle" font-size="13" fill="#455a64"');
  textAt(46,376,"The two scaled chemical-potential boundaries are −d and +d. The hopping limit is taken first.",'font-size="12" fill="#455a64"');
  out.push('</g></svg>');return {svg:out.join('\n')+'\n',sample:d(bc/2)};
}
const result=thermalFigure(d3);
if(Math.abs(result.sample-.8302991762929921)>1e-10)throw Error("Equation (23) check");
writeFileSync(process.argv[3],result.svg);
