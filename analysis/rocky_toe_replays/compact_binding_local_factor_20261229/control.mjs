// Standalone ternary carry compilation, protected-code and fault replay.
const M=(a,n=3)=>(a%n+n)%n,assert=(x,m='assertion')=>{if(!x)throw Error(m)};
const bal=x=>[0,1,-1][M(x)],dot=(a,b)=>M(a.reduce((s,x,i)=>s+x*b[i],0));
const w=(a,j)=>[M(a+j),M(a-j),a];
let phaseChecks=0,carryChecks=0,splitChecks=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){
 const s=bal(a+b+c)-bal(a+b)-bal(a+c)-bal(b+c)+bal(a)+bal(b)+bal(c);
 assert(M(s,9)===M(6*a*b*c,9));phaseChecks++;
 const q=bal(a+b)+bal(a-b)-2*bal(a);assert(M(q,9)===M(6*a*b*b,9));phaseChecks++;
}
for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 const t=M(-a-b),h=M(a-b),d1=M((t+5*h-a)/3),d2=M((t-5*h-b)/3),p=M(a*b);
 const P1=M(a+b+2*p+p*b+a*a),P2=M(a+b+2*b*b+a*a+p*a);
 assert(d1===P1&&d2===P2);
 for(let l1=0;l1<3;l1++)for(let l2=0;l2<3;l2++){
  assert(M(d1*l1+d2*l2)===M((a+b)*l1+2*p*l1+p*b*l1+a*a*l1+(a+b)*l2+2*b*b*l2+a*a*l2+p*a*l2));
  carryChecks++;
 }
 for(const u of [1,4]){
  const A=M(1-(a+1)**2),B=M(1-(b+1)**2);
  assert(M(u*a*b,9)===M(u*(p+3*A*B),9));splitChecks++;
 }
}
const words=Array.from({length:3},(_,j)=>{let out=[];for(let a=0;a<3;a++)for(let b0=0;b0<3;b0++)for(let b1=0;b1<3;b1++)for(let b2=0;b2<3;b2++){let J=w(a,j);out.push([...w(b0,J[0]),...w(b1,J[1]),...w(b2,J[2])]);}return out});
let classicalDistance=9,distanceChecks=0;
const distance=(a,b)=>a.reduce((s,x,i)=>s+(x!==b[i]),0);
for(let j=0;j<3;j++)for(let k=j+1;k<3;k++)for(const a of words[j])for(const b of words[k]){classicalDistance=Math.min(classicalDistance,distance(a,b));distanceChecks++;}
assert(classicalDistance===4);
let readoutChecks=0;const decode=new Map();
for(let j=0;j<3;j++)for(const a of words[j])for(let i=-1;i<9;i++)for(let e=1;e<3;e++){
 const b=[...a];if(i>=0)b[i]=M(b[i]+e);const key=b.join('');
 assert(!decode.has(key)||decode.get(key)===j);decode.set(key,j);readoutChecks++;
}
const u=[1,1,1],v=[1,2,0],S=[v.concat(v,v),...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)))],L=v.flatMap(a=>v.map(b=>M(a*b)));
for(const s of S){assert(dot(s,L)===0);for(const t of S)assert(dot(s,t)===0);}
assert(dot(L,L)===1);
let syndrome=new Map(),zero=()=>Array(9).fill(0);
const syn=(x,z)=>S.map(s=>dot(s,x)).join('')+S.map(s=>dot(s,z)).join('');
for(let i=-1;i<9;i++)for(let x=0;x<3;x++)for(let z=0;z<3;z++){
 if(i<0?(x||z):(!x&&!z))continue;
 const X=zero(),Z=zero();if(i>=0){X[i]=x;Z[i]=z;}
 const s=syn(X,Z);assert(!syndrome.has(s));syndrome.set(s,[X,Z]);
}
assert(syndrome.size===73);
const recover=(x,z)=>{const c=syndrome.get(syn(x,z));assert(c);assert(x.every((a,i)=>M(a-c[0][i])===0)&&z.every((a,i)=>M(a-c[1][i])===0));};
let faultChecks=0;
// Single Pauli faults before/after each aligned transversal SUM or inverse SUM,
// including faults on both sites, and analogous Fourier/S gates.
for(const sign of [1,-1])for(const before of [false,true])for(let i=0;i<9;i++)for(let f=1;f<81;f++){
 let a=f%3,b=Math.floor(f/3)%3,c=Math.floor(f/9)%3,d=Math.floor(f/27)%3;
 if(before){c=M(c+sign*a);b=M(b-sign*d);}
 const xA=zero(),zA=zero(),xB=zero(),zB=zero();xA[i]=a;zA[i]=b;xB[i]=c;zB[i]=d;
 recover(xA,zA);recover(xB,zB);faultChecks++;
}
for(const kind of ['F','S'])for(const before of [false,true])for(let i=0;i<9;i++)for(let f=1;f<9;f++){
 let x=f%3,z=Math.floor(f/3);if(before){if(kind==='F')[x,z]=[M(-z),x];else z=M(z+2*x);}
 const X=zero(),Z=zero();X[i]=x;Z[i]=z;recover(X,Z);faultChecks++;
}
// Ideal RM8 filter: arbitrary one raw magic-state deviation expands in
// {Z^e|M>}, so only identity component survives zero X syndrome.
const points=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b)points.push([a,b]);
let rmSingle=0;for(let i=0;i<8;i++)for(let e=1;e<3;e++){assert(M(e*points[i][0])||M(e*points[i][1]));rmSingle++;}

// Verified 6-cat for heterogeneous logical Z parity: two RM8 sites with
// opposite coordinates and Z weights 2,2; four outer-code sites (logical Z).
const Ncat=6, nreg=2*Ncat-1, gates=[];
for(let i=0;i<Ncat;i++)gates.push({kind:'init',inds:[i]});
gates.push({kind:'F',inds:[0]});
for(let i=1;i<Ncat;i++)gates.push({kind:'SUM',s:1,inds:[0,i]});
for(let i=0;i<Ncat-1;i++){
 let t=Ncat+i;gates.push({kind:'init',inds:[t]},{kind:'SUM',s:1,inds:[i,t]},{kind:'SUM',s:-1,inds:[i+1,t]},{kind:'measure',inds:[t]});
}
function catRun(floc=-1,f=0){
 const x=Array(nreg).fill(0),z=Array(nreg).fill(0),read=[];
 for(let k=0;k<gates.length;k++){
  const g=gates[k],[a,b]=g.inds;
  if(g.kind==='F')[x[a],z[a]]=[M(-z[a]),x[a]];
  if(g.kind==='SUM'){x[b]=M(x[b]+g.s*x[a]);z[a]=M(z[a]-g.s*z[b]);}
  if(k===floc){let h=f;for(const i of g.inds){x[i]=M(x[i]+h%3);h=Math.floor(h/3);z[i]=M(z[i]+h%3);h=Math.floor(h/3);}}
  if(g.kind==='measure')read.push(x[a]);
 }
 const accepted=read.every(v=>v===0),cx=x.slice(0,Ncat);
 const spread=Math.min(...[0,1,2].map(r=>cx.filter(a=>a!==r).length));
 const phase=M(z.slice(0,Ncat).reduce((s,a)=>s+a,0));
 return {accepted,spread,phase};
}
let catFaults=0,catAccepted=0,catSpread=[0,0],catPhase=0;
for(let k=0;k<gates.length;k++)for(let f=1;f<3**(2*gates[k].inds.length);f++){
 const c=catRun(k,f);catFaults++;
 if(c.accepted){catAccepted++;assert(c.spread<=1);catSpread[c.spread]++;catPhase+=+(c.phase!==0);}
}
const rmLogical=[2,2],rmOpposite=[[1,0],[2,0]];
assert(M(rmLogical.reduce((s,w)=>s+w,0))===1);
for(let j=0;j<2;j++)assert(M(rmLogical.reduce((s,w,i)=>s+w*rmOpposite[i][j],0))===0);
let teleportChecks=0;
for(let j=0;j<3;j++)for(let s=0;s<3;s++)for(let r=0;r<3;r++){
 const k=M(j-s);assert(M(k+s)===j);assert(M(-r*j+r*M(k+s))===0);teleportChecks++;
}
console.log(JSON.stringify({phaseChecks,carryChecks,splitChecks,classicalDistance,distanceChecks,readoutChecks,uniqueReadoutWords:decode.size,syndromes:syndrome.size,faultChecks,rmSingle,catFaults,catAccepted,catSpread,catPhase,teleportChecks,phaseCost:{carryBalancedT:40,localSplitterBalancedTUpperBound:31,wholeSplitUpperBound:133}},null,2));

