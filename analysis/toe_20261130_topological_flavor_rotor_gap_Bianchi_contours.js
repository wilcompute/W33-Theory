"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),m=(x,p=3)=>(x%p+p)%p,key=x=>x.join(","),dot=(x,y)=>sum(x.map((v,i)=>v*y[i]));
function topology(){
let pts=a(81,i=>a(4,j=>Math.floor(i/3**j)%3)).filter(v=>v.find(Boolean)===1),B=(x,y)=>m(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]),adj=pts.map((x,i)=>pts.map((y,j)=>i!==j&&!B(x,y)?j:-1).filter(j=>j>=0)),classes=pts.map((_,i)=>i===0?0:adj[0].includes(i)?1:2),quot=a(3,()=>null),counts=a(3,i=>classes.filter(j=>j===i).length);
for(let i=0;i<40;i++){let r=a(3,j=>adj[i].filter(k=>classes[k]===j).length),k=classes[i];if(quot[k])A(key(quot[k])===key(r),"equitable");else quot[k]=r}
A(key(counts)==="1,12,27","shell");return {counts,quotient:quot,normalized_shell_ground:counts.map(x=>Math.sqrt(x/40)),max_amplitude_ratio:Math.sqrt(27),scope:"rooted collinearity graph constant Laplacian zero mode, not physical family identification"}
}
function flavor(){
const z=[0,0],one=[1,0],w=[[1,0],[0,1],[-1,-1]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sc=(x,t)=>x.map(v=>v*t),mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1]],con=x=>[x[0]-x[1],-x[1]],norm=x=>mul(x,con(x))[0],real=x=>x[0]-x[1]/2,cm=(x,y)=>mat(3,3,(i,j)=>x[i].reduce((s,v,k)=>add(s,mul(v,y[k][j])),z)),P=a(3,i=>mat(3,3,(j,k)=>j===i&&k===i?[3,0]:z));
for(let b=0;b<3;b++)for(let c=0;c<3;c++){let v=a(3,j=>w[m(b*j*j+c*j)]);P.push(mat(3,3,(i,j)=>mul(v[i],con(v[j]))))}
for(let i=0;i<12;i++)for(let j=0;j<12;j++){let t=real(cm(P[i],P[j]).reduce((s,r,k)=>add(s,r[k]),z));A(t===(i===j?9:Math.floor(i/3)===Math.floor(j/3)?0:3),"MUB")}
let full=0,cp=0,alignedCP=0,example=null,maxJ=0;
for(let i=0;i<12;i++)for(let j=0;j<12;j++)for(let k=0;k<12;k++){
let H=mat(3,3,(r,c)=>add(add(sc(P[i][r][c],6561),sc(P[j][r][c],81)),P[k][r][c])),p=mul(mul(H[0][1],H[1][2]),H[2][0]),d=H.map((r,i)=>real(r[i])),det=d[0]*d[1]*d[2]-d[0]*norm(H[1][2])-d[1]*norm(H[0][2])-d[2]*norm(H[0][1])+2*real(p);
A(Number.isSafeInteger(det)&&det>=0,"positive det");if(!det)continue;full++;if(p[1]){cp++;if(i===2){alignedCP++;let tr=sum(d),s2=d[0]*d[1]+d[1]*d[2]+d[2]*d[0]-norm(H[0][1])-norm(H[0][2])-norm(H[1][2]),f=x=>x*x*x-tr*x*x+s2*x-det,lo=19683,hi=tr;for(let n=0;n<70;n++){let v=(lo+hi)/2;if(f(v)>0)hi=v;else lo=v}let l3=(lo+hi)/2,ss=tr-l3,prod=det/l3,l2=(ss+Math.sqrt(ss*ss-4*prod))/2,l1=prod/l2,J=Math.abs(p[1]*Math.sqrt(3)/2/((l3-l2)*(l3-l1)*(l2-l1)));let proj=(r)=>{let h2=d[r]**2+sum(H[r].filter((_,s)=>s!==r).map(norm));return Math.max(0,(h2-(l1+l2)*d[r]+l1*l2)/((l3-l1)*(l3-l2)))};if(J>maxJ){maxJ=J;example={indices:[i,j,k],mass_ratios:[Math.sqrt(l1/l3),Math.sqrt(l2/l3),1],J,Vcb:Math.sqrt(proj(1)),Vtb:Math.sqrt(proj(2)),cp_numerator_eisenstein:p}}}}
}
return {rays:12,ordered_triples:1728,full_rank:full,CP_nonzero:cp,aligned_CP_nonzero:alignedCP,max_aligned_J_example:example,subdominant_norm_bound:82/6561,misaligned_Vtb_bound:1/Math.sqrt(3)+82/6561,observed:{Vcb:.04274,Vtb:.99908},scope:"fixed supplied qutrit ray ansatz, no fit, not general flavor no-go"}
}
function mirror(){
let threshold=98,rows=[100,150,248,500,1000,2000].map(g=>{let delta=2*(9*(g-98))/(g-27+Math.sqrt((g-45)**2+2232));A(delta>0&&delta<9&&Math.abs((9-delta)*(g-36-delta)-558)<1e-7,"gap");return {g_over_kappa:g,gap_lower_over_kappa:delta,old_bound:Math.max(0,Math.min(9-2232/g,g/2-36))}});return {threshold,rows}
}
function bianchi(){
let p=1009,mod=x=>m(x,p),inv=x=>{x=mod(x);A(x,"inv");let y=1;for(let e=p-2;e;e>>=1){if(e&1)y=mod(y*x);x=mod(x*x)}return y},mm=(x,y)=>mat(4,4,(i,j)=>mod(sum(x[i].map((v,k)=>mod(v*y[k][j]))))),I=mat(4,4,(i,j)=>+(i===j)),eta=[-1,1,1,1],inverse=x=>mat(4,4,(i,j)=>mod(eta[i]*eta[j]*x[j][i])),boost=(k,t)=>{let c=mod((1+t*t)*inv(1-t*t)),s=mod(2*t*inv(1-t*t)),X=I.map(r=>r.slice());X[0][0]=X[k][k]=c;X[0][k]=X[k][0]=s;return X},prod=(...x)=>x.reduce(mm,I),checks=0,noncommute=0;
for(let n=2;n<102;n++){let U=new Map();for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let x=boost(1+(i+j)%3,n+i*7+j*13);A(key(prod(x,inverse(x)))===key(I),"Lorentz");U.set(key([i,j]),x);U.set(key([j,i]),inverse(x))}let u=(i,j)=>U.get(key([i,j])),F=(i,j,k)=>prod(u(i,j),u(j,k),u(k,i)),L=prod(F(0,1,2),F(0,2,3),F(0,3,1)),R=prod(u(0,1),F(1,2,3),u(1,0));A(key(L)===key(R),"Bianchi");if(key(prod(F(0,2,3),F(0,1,2),F(0,3,1)))!==key(R))noncommute++;checks++}return {prime:p,checks,reordered_failures:noncommute,scope:"exact dual tetrahedron link holonomy algebra; not length-derived curved Regge action"}
}
function selector(){
let U=[[1,0],[0,1],[1,1],[1,2]],G=a(9,i=>[i%3,Math.floor(i/3)]),checks=0,hist={};
for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let h of G){let colors=[i,j,k],s=new Set(colors).size===1?1:2,seen=new Set(),c=new Set(colors).size===1?1:colors[0]===colors[1]||colors[1]===colors[2]||colors[2]===colors[0]?2:3,valid=c!==1||m(dot(U[i],h))===0;
for(let v of a(27,l=>a(3,r=>Math.floor(l/3**r)%3))){if(!v.every((x,r)=>colors[r]!==colors[(r+1)%3]||m(v[(r+1)%3]-x-(r===2?dot(U[colors[r]],h):0))===0))continue;let orbit=G.map(g=>key(v.map((x,r)=>m(x+dot(U[colors[r]],g))))).sort()[0];seen.add(orbit)}
A(seen.size===(valid?3**(c-s):0),"gauge quotient");checks++;hist[seen.size]=(hist[seen.size]||0)+1}
return {small_cycle_checks:checks,orbit_count_hist:hist,original_local_dimension:1996024,unprojected_uniform_minima:702,scope:"exact flat-sector gauge fixing; low-temperature theorem conditional on stated standard contour hypotheses"}
}
return {status:"PASS",topology:topology(),flavor:flavor(),mirror:mirror(),bianchi:bianchi(),selector:selector()}
}
console.log(JSON.stringify(run(),null,2));
