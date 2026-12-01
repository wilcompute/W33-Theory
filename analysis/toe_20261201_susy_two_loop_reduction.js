const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),ok=(v,m)=>{if(!v)throw Error(m)},D=[27,27,27,27,27,27,27,78,1,1,1],Cas=[...I(7).map(()=>26/3),12,0,0,0],names=["M0","M1","M2","H0","Hb0","H1","Hb1","A","S0","S1","T"],start=D.map((_,i)=>sum(D.slice(0,i))),n=sum(D),which=I(n).map(i=>D.findIndex((_,j)=>i<start[j]+D[j])),x=[1042/645,521/270,23/43,41/54,45/41],Ys=I(n).map(()=>[]),seen=new Set();
function triple(a,b,c,k){let p=[a,b,c].sort((a,b)=>a-b),key=p.join(",");ok(!seen.has(key),"duplicate");seen.add(key);for(let i of new Set(p)){let q=p.slice();q.splice(q.indexOf(i),1);Ys[i].push([q[0],q[1],k]);if(q[0]!==q[1])Ys[i].push([q[1],q[0],k])}}
for(let m=0;m<3;m++)for(let {t} of C.triples)for(let h of t){let [a,b]=t.filter(v=>v!==h);triple(start[m]+a,start[m]+b,start[m<2?3:5]+h,m<2?0:1)}
for(let a=0;a<2;a++)for(let j=0;j<27;j++)triple(start[3+2*a]+j,start[4+2*a]+j,start[8+a],2+a);
for(let j=0;j<78;j++)triple(start[7]+j,start[7]+j,start[10],4);
let P=Ys.map(a=>sum(a.map(([j,k,t])=>x[t]))/2),p=D.map((_,j)=>P[start[j]]);ok(P.every((v,i)=>Math.abs(v-p[which[i]])<1e-10),"uniform");
let S=33,b0=3,CA=12,dimG=78;let gam1=P.map((v,i)=>v-2*Cas[which[i]]),gam2=Ys.map((a,i)=>{let c=Cas[which[i]];return sum(a.map(([j,k,t])=>x[t]*(-P[k]+2*Cas[which[j]]-c)))+2*c*(S+2*c-3*CA)});
let g1=D.map((_,j)=>gam1[start[j]]),g2=D.map((_,j)=>gam2[start[j]]);ok(gam2.every((v,i)=>Math.abs(v-g2[which[i]])<1e-9),"uniform 2loop");
let terms=[[0,0,3],[2,2,5],[3,4,8],[5,6,9],[7,7,10]],F1=terms.map(t=>sum(t.map(i=>g1[i]))),F2=terms.map(t=>sum(t.map(i=>g2[i])));ok(F1.every(v=>Math.abs(v+b0)<1e-10),"one-loop ratio");
let B2=-6*CA*CA+2*CA*S+4*sum(D.map((d,i)=>d*Cas[i]**2/dimG))-2*sum(D.map((d,i)=>d*Cas[i]*p[i]/dimG));
let A=[[30,0,1,0,0],[0,25,0,1,0],[10,0,29,0,0],[0,5,0,29,0],[0,0,0,0,41]];
let M=A.map((r,i)=>[...r.map((v,j)=>v*x[i]+b0*+(i===j)),x[i]*(B2-F2[i])]);for(let i=0;i<5;i++){let z=M[i][i];M[i]=M[i].map(v=>v/z);for(let j=0;j<5;j++)if(j!==i){let a=M[j][i];M[j]=M[j].map((v,k)=>v-a*M[i][k])}}let slope=M.map(r=>r[5]);let residual=slope.map((v,i)=>b0*v+x[i]*(sum(A[i].map((a,j)=>a*slope[j]))+F2[i]-B2));
return {fields:n,monomials:seen.size,fieldNames:names,oneLoopGamma:g1,twoLoopGamma:g2,gaugeB2:B2,x0:x,x1:slope,residual,rows:[0,.0001,.001,.005,.01,.02].map(u=>({u,ratios:x.map((v,i)=>v+u*slope[i]),gaugeBracket:-b0+u*B2})),scope:"DRbar two-loop formal reduction using general N=1 Martin-Vaughn formulas with diagonal anomalous dimensions (symmetry-restricted superpotential). x=y²/g²=x0+x1 g²/(16pi²). Sparse signed cubic contraction reduces quartic Yukawa to diagonal P. Not all-order proof, no isolated vacuum."}}
console.log(JSON.stringify(run(C),null,2));
