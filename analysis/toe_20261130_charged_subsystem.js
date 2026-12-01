function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)},perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]],sg=p=>(-1)**sum(p.map((x,i)=>p.slice(i+1).filter(y=>y<x).length)),id=x=>sum(x.map((v,i)=>v*3**i));
const E=I(4).map(i=>I(3).map(c=>{let v=Array(81).fill(0),idx=I(4).filter(j=>j!==i);for(const p of perms([0,1,2])){let x=Array(4);x[i]=c;idx.forEach((j,k)=>x[j]=p[k]);v[id(x)]=(-1)**i*sg(p)}return v}));
const dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),G=E.map(a=>E.map(b=>dot(a[0],b[0])));ok(G.every((r,i)=>r.every((x,j)=>x===(i===j?6:-2))),"gram");
const states=I(81).map(i=>I(4).map(j=>Math.floor(i/3**j)%3)),modes=[[[1,0],[0,1],[-1,0],[0,-1]],[[1,0],[-1,0],[1,0],[-1,0]],[[1,0],[0,-1],[-1,0],[0,1]]];
const V=modes.map(coeff=>I(3).map(c=>I(81).map(k=>[sum(coeff.map((z,i)=>z[0]*E[i][c][k])),sum(coeff.map((z,i)=>z[1]*E[i][c][k]))])));
const inner=(a,b)=>[sum(a.map((z,i)=>z[0]*b[i][0]+z[1]*b[i][1])),sum(a.map((z,i)=>z[0]*b[i][1]-z[1]*b[i][0]))];
for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){let z=inner(V[j][a],V[k][b]);ok(z[0]===(j===k&&a===b?32:0)&&z[1]===0,"orthogonal")}
let tests=0,cross=0,local=[];
for(let k=0;k<4;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){let M=V.map(v=>V.map(w=>I(3).map(c=>I(3).map(d=>{let r=0,i=0;for(let s=0;s<81;s++)if(states[s][k]===b){let t=s+(a-b)*3**k,z=v[c][t],y=w[d][s];r+=z[0]*y[0]+z[1]*y[1];i+=z[0]*y[1]-z[1]*y[0]}return [r,i]}))));
for(let p=0;p<3;p++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let z=M[p][p][c][d];ok(z[0]===8*(+(a===b&&c===d)+ +(a===c&&b===d))&&z[1]===0,"depolarizing");tests++}if(M[0][1].flat().some(z=>z[0]||z[1]))cross++;if(a===0&&b===0)local.push(M.map(r=>r.map(z=>z[0][0])))}
return {gram:G,multiplicity:3,normalized_modes_squared:32,local_channel:"rho/4 + I tr(rho)/4",matrix_element_checks:tests,cross_mode_nonzero_observables:cross,example_local_compressions:local,one_site_orthogonal_color_trace_distance:.25}
}
console.log(JSON.stringify(run(),null,2));
