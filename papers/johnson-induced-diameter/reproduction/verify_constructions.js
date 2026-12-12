"use strict";

function popcount(x){let n=0;while(x){x&=x-1;n++;}return n;}
function verifyRootedCubeFamilies(){
  const vcount=16, cubeEdges=[];
  const neighbors=Array.from({length:vcount},(_,v)=>Array.from({length:4},(_,i)=>v^(1<<i)));
  for(let v=0;v<vcount;v++)for(const w of neighbors[v])if(v<w)cubeEdges.push([v,w]);
  const id=new Map(cubeEdges.map(([v,w],i)=>[v*16+w,i]));
  const ix=(v,w)=>id.get(Math.min(v,w)*16+Math.max(v,w));
  let connected=0,accepted=0,pairs=0;
  const byOrder={};
  for(let subset=1;subset<1<<16;subset+=2){
    const has=v=>Boolean(subset&(1<<v));
    const component=new Set([0]);
    const queue=[0];
    for(let i=0;i<queue.length;i++)for(const u of neighbors[queue[i]]){
      if(has(u)&&!component.has(u)){component.add(u);queue.push(u);}
    }
    if(queue.length!==popcount(subset))continue;
    connected++;
    const parent=cubeEdges.map((_,i)=>i);
    const find=i=>{while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i];}return i;};
    const join=(i,j)=>{parent[find(i)]=find(j);};
    for(const v of queue)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
      if(v&((1<<i)|(1<<j)))continue;
      const vi=v^(1<<i),vj=v^(1<<j),w=vi^(1<<j);
      if(has(vi)&&has(vj)&&has(w)){join(ix(v,vi),ix(vj,w));join(ix(v,vj),ix(vi,w));}
    }
    const roots=new Map(neighbors[0].filter(has).map((v,i)=>[find(ix(0,v)),i]));
    if(cubeEdges.some(([v,w],i)=>has(v)&&has(w)&&!roots.has(find(i))))continue;
    if(roots.size!==neighbors[0].filter(has).length)throw Error("Repeated root direction");
    const m=roots.size, basis=Array.from(roots.keys());
    const word=new Map(queue.map(v=>[v,0]));
    const seen=new Set([0]);
    for(const v of queue)for(const w of neighbors[v])if(has(w)){
      const idx=basis.indexOf(find(ix(v,w)));
      const expected=word.get(v)^(1<<idx);
      if(!seen.has(w)){seen.add(w);word.set(w,expected);}
      else if(word.get(w)!==expected)throw Error("Cycle parity");
    }
    const sets=queue.map(v=>new Set(Array.from({length:m},(_,i)=>2*i+((word.get(v)>>i)&1))));
    for(let i=0;i<queue.length;i++)for(let j=0;j<i;j++){
      const diff=[...sets[i]].filter(x=>!sets[j].has(x)).length;
      if(!diff||(diff===1)!==(popcount(queue[i]^queue[j])===1))throw Error("Johnson inducedness");
      pairs++;
    }
    accepted++;
    byOrder[queue.length]=(byOrder[queue.length]??0)+1;
  }
  return {labelled_families:32768,connected,accepted,obstructed:0,pairs_checked:pairs,by_order:byOrder};
}
function verifyTripodHost(m){
  if(!Number.isSafeInteger(m)||m<135)throw Error("Use an integer M of at least 135.");
  const core=[[0,1],[0,2],[0,3]];
  for(let v=3;v<m-1;v++)core.push([v,v+1]);
  const degree=Array(m).fill(0);
  for(const [u,v] of core){degree[u]++;degree[v]++;}
  const representations=Array.from({length:m},(_,v)=>[[v],[v]]);
  const graph=new Set();
  const add=(a,b)=>{representations.push([a,b]);return representations.length-1;};
  const edge=(i,j)=>graph.add(Math.min(i,j)+":"+Math.max(i,j));
  for(const [u,v] of core){
    const w=add([u,v],[u,v]);edge(u,w);edge(v,w);
  }
  for(let v=0;v<m;v++)for(let s=10;s<=18-degree[v];s++){
    const p=(v+s)%m,q=(v+s+20)%m,t=(v+2*s+70)%m;
    const w=add([v,p],[v,q]),u=add([v,p],[q,t]);
    edge(v,w);edge(w,u);
  }
  const n=representations.length;
  if(n!==16*m+3||graph.size!==n-1)throw Error("Tree size");
  const distCounts=new Map();
  const overlap=(a,b)=>a.filter(x=>b.includes(x)).length;
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){
    const [a,b]=representations[i],[c,d]=representations[j];
    const distance=a.length+c.length-overlap(a,c)-overlap(b,d);
    if(distance<1||distance>4||(distance===1)!==graph.has(j+":"+i))throw Error("Invalid distance");
    distCounts.set(distance,(distCounts.get(distance)??0)+1);
  }
  if(!distCounts.has(4))throw Error("Diameter witness");
  return {M:m,vertices:n,edges:graph.size,rank:m,corank:m,host_size:2*m,image_diameter:4,all_pair_checks:n*(n-1)/2,distance_distribution:Object.fromEntries(distCounts)};
}
const report={rooted_cube_families:verifyRootedCubeFamilies(),tripod_boundary:verifyTripodHost(135)};
console.log(JSON.stringify(report, null, 2));
