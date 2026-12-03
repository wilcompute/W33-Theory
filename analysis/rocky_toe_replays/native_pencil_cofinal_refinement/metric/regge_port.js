// node regge_port.js PATH/TO/regge_hierarchy_aux.js > regge_port.json
// Import a pinned geometry implementation without its example driver.
const fs=require("node:fs"), vm=require("node:vm");
const source=fs.readFileSync(process.argv[2],"utf8"),cut=source.indexOf("const test=[");
if(cut<0)throw Error("incompatible geometry source");
const extra=`
const MD=middleData(),rows=[];
for(const n of [8,16,32,64,128,256,512]){
 const scans=Array.from({length:n},(_,k)=>new Map(response(n,k,MD).bins));
 const names=[...new Set(scans.flatMap(s=>[...s.keys()]))].sort();
 if(!names.length)throw Error("no intermediate hinges");
 const s=Array.from({length:n},(_,k)=>sqDist(endpoint(n,k),endpoint(n,k+1),2*n));
 const t=s.map((v,k)=>v*Math.sin(pi*(k+.5)/n)); // A fixed fractional squared-length profile.
 const hinges=names.map(id=>{
   const raw=scans.map(p=>p.get(id)?.raw??0);
   const a=scans.find(p=>p.has(id)).get(id).factor;
   const u=raw.map((r,k)=>4*n*n*r*t[k]);
   const v=t.map(q=>a*q/n);
   const scale=n**1.5; // Static inverse-rescaling of the two aggregate factors.
   const minus=gaussianTermSources(u.map((a,i)=>(a/scale+scale*v[i])/Math.sqrt(2)),"m");
   const plus=gaussianTermSources(u.map((a,i)=>(a/scale-scale*v[i])/Math.sqrt(2)),"p");
   const actual=2*dot(u.map(()=>1),u)*dot(v.map(()=>1),v);
   const med=2*(lift(u.map((a,i)=>(a/scale+scale*v[i])/Math.sqrt(2)),"m").value+
                lift(u.map((a,i)=>(a/scale-scale*v[i])/Math.sqrt(2)),"p").value);
   if(Math.abs(actual+med)>1e-8) throw Error("static match");
   return {id,a,raw,u,v,actual,med,minus,plus};
 });
 rows.push({n,edges:s,hinges});
}
console.log(JSON.stringify(rows));
`;
vm.runInNewContext(source.slice(0,cut)+extra,{console,Math,Map,Set,Array,Infinity});
