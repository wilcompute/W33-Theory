const fs=require("node:fs"),vm=require("node:vm");
const geo=fs.readFileSync(process.argv[2],"utf8").split("const test=[")[0];
const mesh=JSON.parse(fs.readFileSync(process.argv[3],"utf8").split("\n")[0]);
const extra=`
const m=mesh.m,M=build(m),f=x=>x*Math.cos(3*x);
const xx=e=>e.split(",").map(Number)[0]/m;
const u=M.edges.map(e=>e.id.split(";").reduce((sum,v)=>sum+f(xx(v)),0)/2);
const win=[[.06,.30],[.62,.88]];
const w=(t,[a,b])=>{const y=(t-a)/(b-a);return y<=0||y>=1?0:Math.exp(4-1/(y*(1-y)))};
function act(eps){
 const s=M.edges.map((e,i)=>e.s*(1+eps*u[i])),D=M.Ts.map(t=>t.bd?pi:2*pi);
 for(const {N,tris} of M.sc){
  const e=(i,j)=>i===j?0:s[N[i][j]];
  const P=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(e(0,i)+e(0,j)-e(i,j))/2));
  const D0=fullGramInverse(inv(P));
  for(const {t,opp:[i,j]} of tris)D[t]-=Math.acos(-D0[i][j]/Math.sqrt(D0[i][i]*D0[j][j]));
 }
 return win.map(b=>D.reduce((sum,d,j)=>sum+d*area(...M.Ts[j].e.map(i=>s[i]))*w(M.Ts[j].k.split(";").reduce((r,v)=>r+xx(v),0)/3,b),0));
}
const p=act(1e-5),q=act(-1e-5),d=p.map((v,i)=>(v-q[i])/2e-5);
const z=win.map((_,j)=>mesh.coords.reduce((sum,t,i)=>sum+f(t)*(mesh.ports[j][i]+mesh.ports[2+j][i]),0));
for(let i=0;i<2;i++)if(Math.abs(z[i]-d[i])>1e-6)throw Error(JSON.stringify({d,z}));
console.log(JSON.stringify({central_difference:d,assembled:z},null,2));`;
vm.runInNewContext(geo+extra,{mesh,console,Math,Map,Array,Set,Infinity});
