// Node.js: node clock.js
const run=()=>{
const assert=(b,m)=>{if(!b)throw Error(m)}, sign=(v,d)=>d===0?1:d===1?1-2*(v[0]&1):1-2*((v[0]+v[1])&1), delta=.12;
const gamma=(d,p)=>d===0?[p^1,1]:d===1?[p^2,1-2*(p&1)]:[p,1-2*(((p&1)+(p>>1))&1)];
let algebra=0;for(let p=0;p<4;p++){for(let d=0;d<3;d++)for(let e=0;e<3;e++){let [q,s]=gamma(d,p),[u,t]=gamma(e,q),[q0,s0]=gamma(e,p),[u0,t0]=gamma(d,q0);assert(u===u0&&s*t+s0*t0===(d===e?2:0),"Clifford");algebra++}}
let samples=[4,8,12].map(L=>{
 const n=L**3, co=i=>[i%L,Math.floor(i/L)%L,Math.floor(i/L/L)], ix=([x,y,z])=>((x+L)%L)+L*((y+L)%L)+L*L*((z+L)%L),p=v=>(v[0]&1)+2*(v[1]&1),inc=(v,d,s)=>v.map((x,k)=>x+(d===k?s:0)),coords=Array.from({length:n},(_,i)=>co(i));
 let checks=0,mx=0,flux=0, massGap=Infinity,nodes=0;
 const rows=coords.map(v=>Array.from({length:6},(_,l)=>{let d=l>>1, dir=1-2*(l&1),u=inc(v,d,dir),anchor=dir===1?v:u;return [ix(u),sign(v,d)*(d===0?1+delta*(1-2*(anchor[0]&1)):1)]}));
 for(let v of coords)for(let d=0;d<3;d++)for(let e=d+1;e<3;e++){assert(sign(v,d)*sign(inc(v,d,1),e)*sign(inc(v,e,1),d)*sign(v,e)===-1,"flux");flux++}
 for(let a=0;a<L/2;a++)for(let b=0;b<L/2;b++)for(let c=0;c<L;c++){let k=[a,b,c].map(x=>2*Math.PI*x/L),C=k.map(Math.cos),S=k.map(Math.sin);let f=Math.hypot(...C);nodes+=+(f<1e-12);massGap=Math.min(massGap,4*Math.hypot(f,delta*S[0]));
 let cos=new Float64Array(n),sin=new Float64Array(n),pars=new Uint8Array(n);
 for(let i=0;i<n;i++){let v=coords[i],ph=k[0]*v[0]+k[1]*v[1]+k[2]*v[2];cos[i]=Math.cos(ph);sin[i]=Math.sin(ph);pars[i]=p(v)}
 for(let i=0;i<n;i++){for(let j=0;j<4;j++){let ar=0,ai=0,br=0,bi=0; for(let [u,s] of rows[i])if(pars[u]===j){ar+=s*cos[u];ai+=s*sin[u]}
 for(let d=0;d<3;d++){let [q,s]=gamma(d,j);if(q!==pars[i])continue;br+=2*s*C[d];if(d===0)bi+=2*delta*S[0]*(1-2*(pars[i]&1))}
 mx=Math.max(mx,Math.abs(ar-br*cos[i]+bi*sin[i]),Math.abs(ai-br*sin[i]-bi*cos[i]));checks+=2;}}
 }
 assert(mx<1e-11&&nodes===2&&Math.abs(massGap-4*delta)<1e-12,"Bloch");
 return {L,n,flux,checks,mx,massGap,nodes};
});
const dos=[.30,.20,.10].map(R=>{let L=160,count=0;for(let a=0;a<L/2;a++)for(let b=0;b<L/2;b++)for(let c=0;c<L;c++){let f=Math.hypot(...[a,b,c].map(z=>Math.cos(2*Math.PI*z/L)));if(f>1e-12&&f<R)count+=2;}return {R,L,count,ratio:count/L**3/R**3,asymptotic:2/(3*Math.PI**2)}});
return {algebra,samples,dos};};
console.log(JSON.stringify(run(),null,2));
