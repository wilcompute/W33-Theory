// node localized_ports.js PATH/TO/regge_hierarchy_aux.js > localized_ports.json
const fs=require("node:fs"), vm=require("node:vm");
const source=fs.readFileSync(process.argv[2],"utf8"),cut=source.indexOf("const test=[");
if(cut<0)throw Error("incompatible geometry source");
const runPorts=`
const MD=middleData(), rows=[];
for(const n of [16,32,64,128,256,512]){
 const scans=Array.from({length:n},(_,k)=>{
   const {hinge}=stars(n,k), bins=new Map;
   for(const {T,deriv} of hinge.values()){
     const p=parent(T,n,MD);if(!p)continue;
     const x=T.reduce((s,v)=>s+v[0],0)/(3*n);
     const ta=4*n*n*area(sqDist(T[0],T[1],2*n),sqDist(T[0],T[2],2*n),sqDist(T[1],T[2],2*n));
     const b=bins.get(p.id)||{a:p.ratio,raw:0,meas:[0,0,0,0]};
     b.raw+=deriv;
     for(const [j,h] of [1,2*x-1,6*x*x-6*x+1, Math.exp(-32*(x-.25)**2)].entries())b.meas[j]+=ta*deriv*h;
     bins.set(p.id,b);
   } 
   return bins;
 });
 const names=[...new Set(scans.flatMap(s=>[...s.keys()]))].sort();
 if(names.length!==6)throw Error("unexpected hinge count");
 const s=Array.from({length:n},(_,k)=>sqDist(endpoint(n,k),endpoint(n,k+1),2*n));
 const w=(x,a,b)=>x<=a||x>=b?0:(16*(x-a)*(b-x)/(b-a)**2)**2/16;
 const bands=[[.0625,.25],[.75,.9375]];
 const T=bands.map(([a,b])=>s.map((v,k)=>v*w((k+.5)/n,a,b)));
 const scale=n**1.5;
 const hs=names.map(id=>{
   const values=scans.map(m=>m.get(id)), a=values.find(Boolean).a;
   const Us=T.map(t=>t.map((z,k)=>4*n*n*z*(values[k]?.raw??0)));
   const Vs=T.map(t=>t.map(z=>a*z/n));
   const sources=kind=>T.map((_,j)=>gaussianTermSources(Us[j].map((u,k)=>(u/scale+(kind==="m"?1:-1)*scale*Vs[j][k])/Math.sqrt(2)),kind));
   const moments=bands.map(([a,b])=>T.map(t=>t.reduce((acc,z,k)=>acc+4*n*n*z*(values[k]?.meas[0]??0)*w((k+.5)/n,a,b)/n,0)));
   return {id,Us,Vs,minus:sources("m"),plus:sources("p"),moments};
 });
 rows.push({n,hs});
}
console.log(JSON.stringify(rows));
`;
vm.runInNewContext(source.slice(0,cut)+runPorts,{console,Math,Map,Set,Array,Infinity});
