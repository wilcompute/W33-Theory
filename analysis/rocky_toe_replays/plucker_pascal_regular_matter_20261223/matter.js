'use strict';
const p=101,b=[0,1,2,3,4,0],c=[0,1,4],mod=x=>(x%p+p)%p;
function inv(x){let k=1;for(let i=0;i<p-2;i++)k=mod(k*x);return k}
function mon(n){let A=[];for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++)for(let l=0;l<=n-i-j-k;l++){let m=n-i-j-k-l;if(m<5)A.push([i,j,k,l,m])}return A}
function rep(n,r){let out=[];function f(a,i){if(a.length===r){out.push(a);return}for(let j=i;j<n;j++)f([...a,j],j)}f([],0);return out}
const wt=a=>a.reduce((s,x,i)=>s+x*i,0),add=(a,b)=>a.map((x,i)=>x+b[i]),unit=i=>Array.from({length:5},(_,j)=>+(i===j)),key=(a,t)=>a.join(',')+';'+t.join(','),space=(r,d)=>rep(3,r).flatMap(t=>mon(d).filter(a=>mod5(wt(a)+t.reduce((s,j)=>s+c[j],0))===0).map(a=>[a,t])),mod5=x=>(x%5+5)%5;
let C=space(1,2),T=space(3,6);const idx=(S)=>new Map(S.map(([a,t],i)=>[key(a,t),i])),ic=idx(C),it=idx(T);
function red(a){if(a[4]<5)return [[a,1]];return [0,1,2,3].flatMap(i=>{let z=a.slice();z[4]-=5;z[i]+=5;return red(z).map(([a,s])=>[a,-s])})}
class Basis{constructor(n){this.n=n;this.D=new Array(n)};add(v){for(let i=0;i<this.n;i++)if(v[i]){let a=v[i],w=this.D[i];if(!w){let z=inv(a);for(let j=i;j<this.n;j++)v[j]=mod(v[j]*z);this.D[i]=v;return true}for(let j=i;j<this.n;j++)v[j]=mod(v[j]-a*w[j]);}return false}rem(v){for(let i=0;i<this.n;i++)if(v[i]&&this.D[i]){let a=v[i],w=this.D[i];for(let j=i;j<this.n;j++)v[j]=mod(v[j]-a*w[j]);}return v}rank(){return this.D.filter(Boolean).length}}
function rank(M){let d=new Basis(M[0].length);for(let a of M)d.add(Int32Array.from(a));return d.rank()}
function calc(l){const co=[[7,2,6,8,9,7],[1,3,2,l,6,6],[8,9,5,5,5,4]],A=new Basis(9),rows=[];
for(let i=0;i<6;i++){let a=unit(mod5(-b[i])),v=new Int32Array(9);for(let j=0;j<3;j++)v[ic.get(key(add(a,unit(mod5(b[i]-c[j]))),[j]))]=co[j][i];rows.push(Array.from(v));A.add(v)}
let Q=[];for(let i=0;i<9;i++){let v=new Int32Array(9);v[i]=1;if(A.add(v))Q.push(i)}
let D=new Basis(T.length);for(let t of rep(3,2))for(let i=0;i<6;i++)for(let a of mon(5)){if(mod5(wt(a)+b[i]+t.reduce((s,j)=>s+c[j],0)))continue;let v=new Int32Array(T.length);for(let j=0;j<3;j++)for(let [m,s] of red(add(a,unit(mod5(b[i]-c[j]))))){let k=it.get(key(m,[...t,j].sort()));v[k]=mod(v[k]+s*co[j][i])}D.add(v)}
let free=Array.from({length:T.length},(_,i)=>i).find(i=>!D.D[i]);if(D.rank()!=409||Q.length!=3)throw Error('rank '+l+' '+D.rank());
function y(i,j,k){let a=add(add(C[i][0],C[j][0]),C[k][0]),t=[C[i][1][0],C[j][1][0],C[k][1][0]].sort(),v=new Int32Array(T.length);for(let [m,s] of red(a)){let u=it.get(key(m,t));v[u]=mod(v[u]+s)}return D.rem(v)[free]}
let M=C.map((_,k)=>Q.map(i=>Q.map(j=>y(i,j,k))));return {lambda:l,Q,rankC:rank(rows),free,tensorRank:D.rank(),M,massRanks:M.map(rank)};
}
function certificate(){
const frac=(a,b)=>mod(a*inv(mod(b))),U=frac(-7,11),k=frac(175,44),X=P=>frac(88*P-84,315),Y=P=>frac(396*P-175,168),L=P=>mod(6*X(P)-frac(14,11)),Q=P=>mod(X(P)*Y(P)),Xp=frac(88,315),Yp=frac(396,168),Qp=P=>mod(Xp*Y(P)+X(P)*Yp),Lp=mod(6*Xp),P0=0,Pa=mod((frac(14,11)+frac(504,315))*inv(Lp)),Pc=frac(11375,17424);
let R=[0,226453500,-479008992,202397184].map(mod),D=[4501875,-14903350,10672200].map(mod),ev=(F,x)=>F.reduceRight((s,a)=>mod(s*x+a),0),der=F=>F.slice(1).map((a,i)=>mod(a*(i+1))),dP=P=>mod(ev(D,P)*inv(ev(der(R),P)));
const aa=mod(U*k*X(P0)**2*Y(P0)*inv(mod(L(P0)*dP(P0)))),bb=mod(U*k*X(Pa)**2*Y(Pa)*inv(mod(Pa*Lp*dP(Pa))));
const u0=mod(Q(P0)*inv(aa)),v0=0,u1=mod(Q(Pa)*inv(bb)),v1=mod(Pa*inv(bb)),hc=mod((Pc*Qp(Pc)-Q(Pc))*dP(Pc)),h0=mod(Pc*u0-Q(Pc)*v0),h1=mod(Pc*u1-Q(Pc)*v1),det=mod((u0-u1)*Pc-(v0-v1)*Q(Pc));
let a=calc(0),H=a.M[0].map((row,i)=>row.map((v,j)=>mod(Pc*v-Q(Pc)*a.M[1][i][j]))),rankH=rank(H);
if([aa,bb,h0,h1,hc,det,mod(h0-h1)].includes(0)||rankH!==1||a.massRanks[3]!==3)throw Error(JSON.stringify({aa,bb,h0,h1,hc,det,rankH}));
return {p,P0,Pa,Pc,Qc:Q(Pc),aa,bb,u0,v0,u1,v1,h0,h1,hc,det,rankH,H,rankQ3:a.massRanks[3]};}
console.log(JSON.stringify({cubicSamples:[0,1,8].map(calc),certificate:certificate()},null,2));