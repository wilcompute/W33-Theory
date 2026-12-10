"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((x,y)=>x+y,0);
const C=[];for(let m=0;m<4096;m++){let x=0;for(let j=0;j<12;j++)if(m>>j&1)x^=0xae3<<j;C.push(x|(pop(x)%2<<23))}
const oct=C.filter(x=>pop(x)===8);ck(oct.length===759,"octads");
const N=1<<20,F=N-1,A=new Uint16Array(N);for(let x of C)A[x>>4]|=1<<(x&15);
for(let i=0;i<20;i++)for(let x=0;x<N;x++)if(x&(1<<i))A[x]|=A[x^(1<<i)];
const hist=Array.from({length:21},()=>Array(5).fill(0)),labels=Array.from({length:21},()=>Array(16).fill(0));
const orth=Array.from({length:16},(_,x)=>Array.from({length:16},(_,y)=>pop(x&y)%2===0?1<<y:0).reduce((a,b)=>a|b,0));
let clean=0;for(let x=0;x<N;x++){let a=A[x],b=A[F^x],r=Math.log2(pop(a)),s=Math.log2(pop(b)),k=pop(x);ck(Number.isInteger(r)&&r+s===4,"rank");hist[k][r]++;if(!r)clean++;let mask=65535;for(let l=0;l<16;l++)if(a&(1<<l)){labels[k][l]++;mask&=orth[l]}ck(mask===b,"complement")}
const blocks=oct.filter(x=>(x&15)===15).map(x=>x>>4);let unions=[];
for(let m=0;m<32;m++){let x=0;for(let i=0;i<5;i++)if(m>>i&1)x|=blocks[i];let a=A[x],r=Math.log2(pop(a)),rad=0;for(let l=0;l<16;l++)if((a&(1<<l))&&((a&orth[l])===a))rad++;unions.push({mask:m,blocks:pop(m),rank:r,radical:Math.log2(rad),quantum_qubits:r-Math.log2(rad)})}
let pat=Array(16).fill(0);for(let x of oct)pat[x&15]++;
const shell=new Map(),inc=(v,w)=>{let k=v.join(",");shell.set(k,(shell.get(k)||0)+w)};
for(let i=0;i<24;i++)for(let j=i+1;j<24;j++)for(let a of [-4,4])for(let b of [-4,4]){let v=[0,0,0,0];if(i<4)v[i]=a;if(j<4)v[j]=b;inc(v,1)}
for(let p=0;p<16;p++)for(let s=0;s<16;s++)if(!(s&~p))inc(Array.from({length:4},(_,j)=>p>>j&1?(s>>j&1?-2:2):0),pat[p]*2**(7-pop(p)));
for(let i=0;i<24;i++)for(let s=0;s<16;s++)inc(Array.from({length:4},(_,j)=>(i===j?-3:1)*(s>>j&1?-1:1)),256);
ck(shell.size===193&&sum([...shell.values()])===196560&&shell.get("0,0,0,0")===17400,"Leech");
const a=68/5,b=567/5,d=10,c0=136*a,c1=b*21;
const bond2=-d*a*a/18,tri3=-6*d*a**3/18**2,bond4=c0*c0/18**3-c0*c1/(18**2*40),wedge4=-4*a*a*136*(a/18+b/38)/18**2+2*(d*a*a)**2/18**3,square4=-20*d*a**4/18**3;
const graphs=[{name:"bond",edges:[[0,1]]},{name:"wedge",edges:[[0,1],[1,2]]},{name:"triangle",edges:[[0,1],[1,2],[2,0]]},{name:"square",edges:[[0,1],[1,2],[2,3],[3,0]]},{name:"K4",edges:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}];
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
let cycles=[];for(let L of [3,4,5,6,7,8]){let c=0;for(let p of perms(Array.from({length:L},(_,i)=>i))){let S=0,w=1;for(let j=0;j<L-1;j++){S|=1<<p[j];let d=pop(S^(((S<<1)&((1<<L)-1))|(S>>(L-1))));w/=9*d}c+=w}
let choose=1;for(let j=1;j<L;j++)choose*= (L-1+j)/j;let expected=choose/18**(L-1);ck(Math.abs(c/expected-1)<1e-10,"cycle denominators");cycles.push({L,orders:perms(Array.from({length:L},(_,i)=>i)).length,coefficient:-10*a**L*expected})}
let gravity=[];for(let x=0;x<=4;x++)for(let y=0;y<=4;y++)for(let z=0;z<=4;z++){let q=x*x+y*y+z*z;if(!q)continue;let p=Math.sqrt(q),h=2,pi=3,R=q*h,B=p*pi,U=R/q,W=B/q;let H=U*R+W*B-q*(U*U+W*W)/2;ck(Math.abs(H-(pi*pi+q*h*h)/2)<1e-10,"aux");gravity.push({q,omega:p,curvature_only:p**3})}
function rank(M){M=M.map(r=>r.slice());let k=0;for(let j=0;j<M[0].length&&k<M.length;j++){let i=k;while(i<M.length&&Math.abs(M[i][j])<1e-10)i++;if(i===M.length)continue;[M[k],M[i]]=[M[i],M[k]];let v=M[k][j];M[k]=M[k].map(x=>x/v);for(let i=k+1;i<M.length;i++){let q=M[i][j];M[i]=M[i].map((x,t)=>x-q*M[k][t])}k++}return k}
const mat=()=>Array.from({length:3},()=>Array(3).fill(0));
function gramCols(sym){let cols=[];for(let re=0;re<2;re++)for(let i=0;i<3;i++)for(let j=sym?i:0;j<3;j++){let M=mat();M[i][j]=1;if(sym)M[j][i]=1;let Q=M.map((r,i)=>r.map((v,j)=>v+(re?-1:1)*M[j][i]));cols.push([...Q.flat().map(v=>re?0:v),...Q.flat().map(v=>re?v:0)])}return cols}
const rT=rank(gramCols(false)),rS=rank(gramCols(true));ck(rT===9&&rS===6,"Hessian ranks");
const brst=[1,2,3,4].map(s=>({phase_scale:s,det_ratio:String(BigInt(s)**20n),naive_density_ratio:s**-20,corrected_density_ratio:1}));
return {golay:{regions:N,correctable:clean,hist,labels,unions,octadPatterns:pat,LeechProjection:[...shell]},linked:{bond2,tri3,bond4,wedge4,square4,cubic2:3*bond2,cubic4:3*bond4+15*wedge4+3*square4,cycles},gravity:{tests:gravity.length,examples:gravity.slice(0,5)},scalar:{T_real:18,T_hessian_rank:rT,S_real:12,S_hessian_rank:rS,restricted_flat:15,continuous_family_gauge_orbit:9,restricted_moduli:6},brst};
}
console.log(JSON.stringify(verify(),null,2));
