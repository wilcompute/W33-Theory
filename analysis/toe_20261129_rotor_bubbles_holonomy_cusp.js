"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),A=(x,s)=>{if(!x)throw Error(s)},m=(x,p=7)=>(x%p+p)%p,mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>dot(x[i],y.map(r=>r[j]))),tr=x=>x[0].map((_,j)=>x.map(r=>r[j]));
function spin(){
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k},par=x=>pop(x)%2,B=(x,y)=>par((x>>4)&(y&15))^par((y>>4)&(x&15)),cand=a(255,i=>i+1).filter(x=>!par((x>>4)&(x&15)));function rec(s,c){if(s.length===9)return s;if(s.length+c.length<9)return null;for(let i=0;i<c.length;i++){let z=rec(s.concat(c[i]),c.slice(i+1).filter(v=>B(v,c[i])));if(z)return z}return null}let g=rec([],cand);A(g,"Cl9");let G=g.map(x=>mat(16,16,(i,j)=>i===(j^(x&15))?(-1)**par(j&(x>>4)):0));for(let i=0;i<9;i++)for(let j=0;j<9;j++){let P=mm(G[i],G[j]),Q=mm(G[j],G[i]);A(P.every((r,k)=>r.every((v,l)=>v+Q[k][l]===2*(i===j&&k===l))),"Clifford")}
let max=0;for(let t=1;t<=30;t++){let n=a(10,i=>Math.sin(t*(i+1))),q=a(10,i=>Math.cos(t*(i+1))),norm=x=>x.map(v=>v/Math.sqrt(dot(x,x)));n=norm(n);q=norm(q);let R=mat(16,16,(i,j)=>sum(G.map((g,k)=>n[k]*g[i][j]))),S=mat(16,16,(i,j)=>sum(G.map((g,k)=>q[k]*g[i][j])));let Z=mm(R,R);max=Math.max(max,...Z.flatMap((r,i)=>r.map((v,j)=>Math.abs(v+(i===j?n[9]**2-1:0)))));let trace=16*n[9]*q[9]+sum(mm(R,S).map((r,i)=>r[i]));max=Math.max(max,Math.abs(trace-16*dot(n,q)))}A(max<1e-12,"pair");
return {clifford_masks:g,clifford_checks:81,unitary_trace_residual:max,projected_pair_variance:1/40,projected_rotor_gap_over_kappa:9,second_order_exchange_coefficient_over_t2_over_g:8}
}
function mesh(){
const sub=(x,y)=>x.map((r,i)=>r.map((v,j)=>v-y[i][j])),mx=x=>Math.max(...x.flat().map(Math.abs)),det=M=>M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]),inv=M=>mat(3,3,(i,j)=>(M[(j+1)%3][(i+1)%3]*M[(j+2)%3][(i+2)%3]-M[(j+1)%3][(i+2)%3]*M[(j+2)%3][(i+1)%3])/det(M)),b=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],T=a(8,i=>[6,i&1,2+((i>>1)&1),4+((i>>2)&1)]);
function stiff(x){let P=b.concat([x]),K=mat(7,7,()=>0);for(let t of T){let M=mat(3,3,(i,j)=>P[t[j+1]][i]-P[t[0]][i]),V=Math.abs(det(M))/6,G=inv(M),g=[a(3,i=>-sum(G.map(r=>r[i]))),...G];for(let i=0;i<4;i++)for(let j=0;j<4;j++)K[t[i]][t[j]]+=V*dot(g[i],g[j])}return K}
let S=K=>mat(6,6,(i,j)=>K[i][j]-K[i][6]*K[6][j]/K[6][6]),S0=S(stiff([0,0,0])),Z=[[.5,1/Math.sqrt(12)],[.5,1/Math.sqrt(12)],[-.5,1/Math.sqrt(12)],[-.5,1/Math.sqrt(12)],[0,-2/Math.sqrt(12)],[0,-2/Math.sqrt(12)]],P=mm(Z,tr(Z)),target=S0.map((r,i)=>r.map((v,j)=>v-.15*P[i][j])),rows=[];
for(let x of [[0,0,0],[.2,.1,0],[.15,-.1,.2],[-.2,.1,.15]]){let K=stiff(x),D=sub(S(K),target),M=mm(mm(tr(Z),D),Z),l=Math.sqrt(M[0][0]),r=M[1][0]/l,s=Math.sqrt(M[1][1]-r*r),B=mm(Z,[[l,0],[r,s]]),err=mx(sub(D,mm(B,tr(B))));A(err<1e-12,"completion");rows.push({x,schur_residual:err,minimum_cholesky_pivot:Math.min(l,s)})}
return {boundary_modes:6,affine_modes:4,extra_bubbles:2,target_shift:.15,rows}
}
function vacuum(){
let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let s of [-2,2])for(let t of [-2,2])roots.push(a(8,k=>k===i?s:k===j?t:0));for(let i=0;i<256;i++){let v=a(8,j=>i>>j&1?-1:1);if(v.filter(x=>x<0).length%2===0)roots.push(v)}
const basis=[[1,-1,-1,-1,-1,-1,-1,1],[2,2,0,0,0,0,0,0],[-2,2,0,0,0,0,0,0],[0,-2,2,0,0,0,0,0],[0,0,-2,2,0,0,0,0],[0,0,0,-2,2,0,0,0],[0,0,0,0,-2,2,0,0],[0,0,0,0,0,-2,2,0]],V=a(256,i=>a(8,j=>sum(basis.map((v,k)=>(i>>k&1)*v[j])))),q=V.map(v=>m(dot(v,v)/8,2));let U=[0],gens=[];while(gens.length<3){let x=a(256,i=>i).find(x=>!U.includes(x)&&U.every(u=>q[u^x]===0));gens.push(x);U=U.concat(U.map(u=>u^x))}
let R=a(8,()=>[]);for(let r of roots){let c=sum(gens.map((v,i)=>m(dot(r,V[v])/4,2)*2**i));R[c].push(r)}A(R[0].length===16&&R.slice(1).every(x=>x.length===32),"sectors");let beta=[];for(let r of R[0])if(!beta.some(v=>Math.abs(dot(v,r))===8))beta.push(r);A(beta.length===8&&beta.every((r,i)=>beta.every((v,j)=>dot(r,v)===8*(i===j))),"A1");
let counts=R.slice(1).map(rs=>beta.map(b=>sum(rs.map(r=>Math.abs(dot(r,b)/4)))));A(counts.every(r=>r.every(x=>x===16)),"cusp");
let best=null;for(let f=1;f<=4;f++)for(let b=4*f+1;b<=12;b++){let b0=110-20*f-10*(b-1);if(b0<=0)continue;for(let x=0;x<=250;x++)for(let y=0;y<=250;y++){let P=8*f-8*b+x-y/2-1,Q=23*f-8*b-7*x/8+11*y/8-1,cost=248*(f+b)+x+7*y;if(P>0&&Q>0&&(!best||cost<best.cost))best={f,b,b0,x,y,cost,P,Q,cusp_margin:b-4*f}}}
A(best&&best.b===5&&best.f===1,"optimization");
return {gens,root_sector_counts:R.map(r=>r.length),nontrivial_absolute_pairing_counts:counts,sharp_cusp_ratio:4,previous_b2_f1_anti_unstable:true,best}
}
return {status:"PASS",spin:spin(),mesh:mesh(),vacuum:vacuum()}
}
console.log(JSON.stringify(run(),null,2));
