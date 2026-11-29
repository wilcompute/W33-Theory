"use strict";
function run(d){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),m=x=>(x%3+3)%3,A=(x,s)=>{if(!x)throw Error(s)},key=x=>x.join(","),add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1]],con=x=>[x[0]-x[1],-x[1]],inner=(x,y)=>x.reduce((s,v,i)=>add(s,mul(con(v),y[i])),[0,0]),units=[[1,0],[1,1],[0,1]],P=a(81,i=>a(4,j=>Math.floor(i/3**j)%3)).filter(v=>v.find(Boolean)===1),B=(u,v)=>m(u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2]),ix=new Map(P.map((v,i)=>[key(v),i])),canon=v=>v.map(x=>m(x*v.find(Boolean))),R=d.coordinates.flatMap((w,i)=>units.map(u=>w.map(v=>mul(mul(v,u),d.anchors.includes(i)?[1,-1]:[1,0])))),orth=R.map(x=>R.map(y=>{let z=inner(x,y);return 2*z[0]-z[1]===0})),sets=new Map();
function clique(s,c){if(s.length===8){let p=s.map(i=>Math.floor(i/3)),k=key(p);sets.set(k,(sets.get(k)||0)+1);return}if(c.length<8-s.length)return;for(let i=0;i<c.length;i++)clique(s.concat(c[i]),c.slice(i+1).filter(j=>orth[c[i]][j]))}clique([],a(120,i=>i));
let planes=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let p=P[i],q=P[j],s=[i,j,ix.get(key(canon(p.map((v,k)=>m(v+q[k]))))),ix.get(key(canon(p.map((v,k)=>m(v-q[k])))))].sort((a,b)=>a-b);planes.set(key(s),{s,iso:!B(p,q)})}A(planes.size===130,"planes");let L=[...planes.values()].filter(x=>x.iso).map(x=>x.s),N=[...planes.values()].filter(x=>!x.iso).map(x=>x.s);A(L.length===40&&N.length===90,"types");
let expected=new Map();for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(L[i].every(v=>!L[j].includes(v))){let k=key(L[i].concat(L[j]).sort((a,b)=>a-b));A(!expected.has(k),"unique line pair");expected.set(k,3)}
let ngrid=0;for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++)if(N[i].every(v=>N[j].every(w=>!B(P[v],P[w])))){let k=key(N[i].concat(N[j]).sort((a,b)=>a-b));A(!expected.has(k),"unique grid");expected.set(k,9);ngrid++}
A(expected.size===585&&ngrid===45&&sets.size===585,"expected");
let checks=0,colors=0;for(let [k,f] of sets){A(expected.get(k)===f,"fiber");let p=k.split(",").map(Number);for(let i=0;i<40;i++){let c=p.filter(j=>j!==i&&!B(P[i],P[j])).length;A(c===(p.includes(i)?4:2),"tight");checks++}
let seen=new Set(),components=0;for(let i of p)if(!seen.has(i)){components++;let q=[i];seen.add(i);for(let t=0;t<q.length;t++)for(let j of p)if(B(P[q[t]],P[j])&&!seen.has(j)){seen.add(j);q.push(j)}}A(3**components===f,"phase torsor");colors++}
return {status:"PASS",isotropic_lines:L.length,nondegenerate_planes:N.length,disjoint_isotropic_line_pairs:540,orthogonal_nondegenerate_plane_pairs:45,exact_tight_set_checks:checks,phase_component_checks:colors,root_frames:3*540+9*45}
}
const data=require("../data/toe_20261129_native_gram_root_lift.json");
console.log(JSON.stringify(run(data),null,2));
