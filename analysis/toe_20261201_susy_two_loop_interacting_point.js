const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),ok=(v,m)=>{if(!v)throw Error(m)},D=[27,27,27,27,27,27,27,78,1,1,1],Cas=[...I(7).map(()=>26/3),12,0,0,0],names=["M0","M1","M2","H0","Hb0","H1","Hb1","A","S0","S1","T"],start=D.map((_,i)=>sum(D.slice(0,i))),n=sum(D),which=I(n).map(i=>D.findIndex((_,j)=>i<start[j]+D[j])),x=[1042/645,521/270,23/43,41/54,45/41],Ys=I(n).map(()=>[]),seen=new Set();
function triple(a,b,c,k){let p=[a,b,c].sort((a,b)=>a-b),key=p.join(",");ok(!seen.has(key),"duplicate");seen.add(key);for(let i of new Set(p)){let q=p.slice();q.splice(q.indexOf(i),1);Ys[i].push([q[0],q[1],k]);if(q[0]!==q[1])Ys[i].push([q[1],q[0],k])}}
for(let m=0;m<3;m++)for(let {t} of C.triples)for(let h of t){let [a,b]=t.filter(v=>v!==h);triple(start[m]+a,start[m]+b,start[m<2?3:5]+h,m<2?0:1)}
for(let a=0;a<2;a++)for(let j=0;j<27;j++)triple(start[3+2*a]+j,start[4+2*a]+j,start[8+a],2+a);
for(let j=0;j<78;j++)triple(start[7]+j,start[7]+j,start[10],4);
function calc(x){let P=Ys.map(a=>sum(a.map(([j,k,t])=>x[t]))/2),p=D.map((_,j)=>P[start[j]]);ok(P.every((v,i)=>Math.abs(v-p[which[i]])<1e-10),"uniform");
let S=33,b0=3,CA=12,dimG=78;let gam1=P.map((v,i)=>v-2*Cas[which[i]]),gam2=Ys.map((a,i)=>{let c=Cas[which[i]];return sum(a.map(([j,k,t])=>x[t]*(-P[k]+2*Cas[which[j]]-c)))+2*c*(S+2*c-3*CA)});
let g1=D.map((_,j)=>gam1[start[j]]),g2=D.map((_,j)=>gam2[start[j]]);ok(gam2.every((v,i)=>Math.abs(v-g2[which[i]])<1e-9),"uniform 2loop");
let terms=[[0,0,3],[2,2,5],[3,4,8],[5,6,9],[7,7,10]],F1=terms.map(t=>sum(t.map(i=>g1[i]))),F2=terms.map(t=>sum(t.map(i=>g2[i])));
let B2=-6*CA*CA+2*CA*S+4*sum(D.map((d,i)=>d*Cas[i]**2/dimG))-2*sum(D.map((d,i)=>d*Cas[i]*p[i]/dimG));
return {F1,F2,B2,g1,g2}}
function residual(z){let [u,...x]=z,a=calc(x);return [-3+u*a.B2,...a.F1.map((v,i)=>v+u*a.F2[i])]}
function jac(f,z){let h=1e-6;return f(z).map((_,i)=>z.map((v,j)=>{let p=z.slice(),m=z.slice();p[j]+=h;m[j]-=h;return (f(p)[i]-f(m)[i])/(2*h)}))}
function solve(A,b){let M=A.map((r,i)=>[...r,b[i]]);for(let i=0;i<M.length;i++){let j=i;for(let k=i+1;k<M.length;k++)if(Math.abs(M[k][i])>Math.abs(M[j][i]))j=k;[M[i],M[j]]=[M[j],M[i]];let v=M[i][i];M[i]=M[i].map(x=>x/v);for(let k=0;k<M.length;k++)if(k!==i){let a=M[k][i];M[k]=M[k].map((v,l)=>v-a*M[i][l])}}return M.map(r=>r.at(-1))}
let z=[.0045,...x],err=Infinity;for(let i=0;i<25;i++){let r=residual(z);err=Math.max(...r.map(Math.abs));if(err<1e-10)break;let d=solve(jac(residual,z),r);let f=1;while(f>1e-8){let a=z.map((v,j)=>v-f*d[j]);if(a.every(v=>v>0)&&Math.max(...residual(a).map(Math.abs))<err){z=a;break}f/=2}if(f<=1e-8)break}
ok(err<1e-8,"fixed point "+err);let [u,...ratios]=z,a=calc(ratios);
function beta(z){let [u,...x]=z,a=calc(x),b=-3+u*a.B2;return [2*u*u*b,...x.map((v,i)=>2*u*v*(a.F1[i]+u*a.F2[i]-b))]}
return {u,gSquared:u*16*Math.PI*Math.PI,ratios,residual:residual(z),gaugeB2:a.B2,gamma:a.g1.map((v,i)=>u*v+u*u*a.g2[i]),stabilityMatrix:jac(beta,z),scope:"Numerical simultaneous zero of truncated two-loop DRbar gauge and superpotential beta functions on restricted positive coupling ansatz. Not a proof of interacting SCFT, higher loops may shift or destroy root, relevant mass parameters set to zero."}}

console.log(JSON.stringify(run(C),null,2));
