function run(){
const I=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),add=(a,b,k=1)=>a.map((x,i)=>mod(x+k*b[i])),wt=a=>a.filter(x=>x).length,zero=n=>I(n).map(()=>0),key=a=>a.join(""),sum=a=>a.reduce((s,v)=>s+v,0),ok=(x,m)=>{if(!x)throw Error(m)};
const W=I(32).map(j=>I(5).map(k=>1-2*((j>>(4-k))&1))).filter(w=>wt(w.map(x=>+(x<0)))%2===0&&w.some(x=>x<0)),c=W.map(w=>mod(-w[4])),GX=I(4).map(i=>W.map((w,j)=>mod((1-w[i])/2*c[j]))),a=zero(15);a[0]=1;a[13]=2;a[14]=1;let r=add(c,a,-1);
function nullsp(M){let A=M.map(r=>r.slice()),n=A[0].length,piv=[],i=0;for(let j=0;j<n&&i<A.length;j++){let k=A.findIndex((r,k)=>k>=i&&r[j]);if(k<0)continue;[A[i],A[k]]=[A[k],A[i]];A[i]=A[i].map(x=>mod(x*A[i][j]));for(let k=0;k<A.length;k++)if(k!==i)A[k]=add(A[k],A[i],-A[k][j]);piv.push(j);i++}return I(n).filter(j=>!piv.includes(j)).map(j=>I(n).map(k=>k===j?1:piv.includes(k)?mod(-A[piv.indexOf(k)][j]):0))}
function span(M){let S=[zero(M[0].length)];for(let r of M)S=S.flatMap(x=>[x,add(x,r),add(x,r,2)]);return S}
function perms(A){return A.length?A.flatMap((x,i)=>perms(A.filter((_,j)=>i!==j)).map(z=>[x,...z])):[[]]}
const p3=perms([0,1,2]),p5=perms([0,1,2,3,4]);
function calc(name,SA,cc,only=null){
const n=cc.length,SB=nullsp([...SA,cc]),syA=x=>SA.map(r=>dot(r,x)),syB=x=>SB.map(r=>dot(r,x));
const unit=I(n).map(i=>I(n).map(j=>+(i===j))),sx=unit.map(e=>wt(syB(e))),sz=unit.map(e=>wt(syA(e)));ok(sx.every(x=>x)&&sz.every(x=>x),"zero syndrome");
let deg2=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let s of [1,2])if(!wt(syB(add(unit[i],unit[j],s))))deg2.push([i,j,s]);
ok(deg2.length===0,"extra two-step stabilizers "+name+JSON.stringify(deg2));
let reps=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let x of [1,2])for(let y of [1,2])for(let z of [1,2]){let v=zero(n);v[i]=x;v[j]=y;v[k]=z;if(wt(syA(v))===0&&dot(cc,v)===1)reps.push(v)}
if(only)reps=reps.filter(v=>v.every((x,i)=>!x||only.includes(i)));
let cols=only||I(n),M2=4*sum(cols.map(i=>1/sx[i])),M2R=4*sum(cols.map(i=>1/sx[i]**2)),rows=[];
for(let v of reps){
let supp=I(n).filter(i=>v[i]),hs=supp.map(i=>({i,s:v[i],type:0})),C=0,D=0;
for(let p of p3){let e=2*sz[supp[p[0]]],f=2*sz[supp[p[2]]];C+=1/(e*f);D+=1/(e*f)*(1/e+1/f)}
let irr=0,count=0,phaseHist={};
for(let side of [1,-1])for(let i of cols){
let seq=[...hs,{i,s:1,type:side},{i,s:2,type:side}];
for(let p of p5){let u=0,c=zero(n),den=1,phase=0,valid=true;
for(let k=0;k<5;k++){let t=seq[p[k]];if(t.type===0){if(t.i===i)phase=mod(phase+t.s*u*side);c[t.i]=mod(c[t.i]+t.s)}else u=mod(u+t.s);
if(k<4){let E=(u?sx[i]:0)+2*wt(syA(c));if(!E){valid=false;break}den*=E}}
if(valid){irr+=(phase===0?1:-.5)/den;count++;phaseHist[phase]=(phaseHist[phase]||0)+1}
}}
let folded=M2*D+M2R*C;rows.push({support:supp,values:supp.map(i=>v[i]),C,D,irreducible:irr,folded,mixed:irr-folded,count,phaseHist})}
return {name,n,SA,SB,sx,sz,logicalHops:reps.length,CJ:sum(rows.map(r=>r.C)),mixed:sum(rows.map(r=>r.mixed)),rows}
}
let balanced=[...GX,r],parts=[[1,3,6,7,10,12,13,14],[2,4,5,8,9,11]],local=GX.map(x=>[...x,0]);for(let p=0;p<2;p++)local.push([...I(15).map(i=>parts[p].includes(i)?r[i]:0),p+1]);
let R=[calc("balanced",balanced,c),calc("local8+6",local,[...c,0])];ok(R[0].logicalHops===16&&R[1].logicalHops===4,"rep census");ok(Math.abs(R[0].CJ-491/120)<1e-10&&Math.abs(R[1].CJ-53/80)<1e-10,"class coefficient");
return {results:R,scope:"All minimal hopping representatives and every onsite inverse loop on either endpoint, total fifth-order g²h³ coefficient via irreducible paths minus folded normalization terms; no zero-weight or weight-two onsite syndrome loops except inverse same site (verified). Equal penalties, all site drives, fixed link eigenvalue; full dynamical microscopic link electric omitted. Floating evaluation of rational path sums, no exact rational arithmetic."}
}
console.log(JSON.stringify(run(),null,2));
