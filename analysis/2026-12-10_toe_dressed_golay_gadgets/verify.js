"use strict";
const T={"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
const ck=(a,m)=>{if(!a)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
let terms=[...T.parent_X.map(x=>Array.from({length:12},(_,i)=>x>>i&1?{i,p:"X"}:null).filter(Boolean)),...T.parent_Z.map(x=>Array.from({length:12},(_,i)=>x>>i&1?{i,p:"Z"}:null).filter(Boolean))],weights=terms.map(x=>x.length),layers=[],next=12;
while(terms.some(t=>t.length>=4)){let n=0,newT=[];for(let t of terms){if(t.length<4){newT.push(t);continue}let k=Math.floor(t.length/2),a={i:next++,p:"X"};newT.push([...t.slice(0,k),a],[...t.slice(k),a]);n++}layers.push({gadgets:n,weights:newT.map(t=>t.length)});terms=newT}
let three=terms.filter(t=>t.length===3).length,logical=next+three;
let rows=[...T.parent_X.map(x=>BigInt(x)),...T.parent_Z.map(z=>BigInt(z)<<12n)],piv=new Map();for(let x of rows)while(x){let k=x.toString(2).length;if(piv.has(k))x^=piv.get(k);else{piv.set(k,x);break}}
ck(piv.size===12&&T.parent_X.every(x=>T.parent_Z.every(z=>pop(x&z)%2===0)),"Golay");
function eig(A){A=A.map(r=>r.slice());let n=A.length;for(let it=0;it<100*n*n;it++){let v=0,r=0,s=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>v){v=Math.abs(A[i][j]);r=i;s=j}if(v<1e-10)break;let theta=.5*Math.atan2(2*A[r][s],A[s][s]-A[r][r]),c=Math.cos(theta),sn=Math.sin(theta),ar=A[r][r],as=A[s][s],b=A[r][s];for(let k=0;k<n;k++)if(k!==r&&k!==s){let x=A[k][r],y=A[k][s];A[k][r]=A[r][k]=c*x-sn*y;A[k][s]=A[s][k]=sn*x+c*y}A[r][r]=c*c*ar-2*c*sn*b+sn*sn*as;A[s][s]=sn*sn*ar+2*c*sn*b+c*c*as;A[r][s]=A[s][r]=0}return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
function build(n){return Array.from({length:1<<n},()=>Array(1<<n).fill(0))}
function add(A,x,z,c,condition=()=>true){for(let i=0;i<A.length;i++)if(condition(i))A[i^x][i]+=c*(pop(i&z)%2?-1:1)}
let target=build(3);add(target,7,0,-1);add(target,4,3,-1);add(target,4,0,-1);let targetE=eig(target),tests=[];
for(let D of [64,512,4096,32768,262144]){
 let A=build(5),t=D**(2/3)/Math.sqrt(2),u=-(D**(2/3));
 add(A,4,0,-1);
 for(let j=0;j<2;j++){
 let anc=1<<(3+j),cond=i=>!!(i&anc);add(A,0,0,D,cond);let x=j===0?1:0,z=j===0?0:1,xx=j===0?2:0,zz=j===0?0:2;
 add(A,x^anc,z,t);add(A,xx^anc,zz,t);add(A,4,0,u,cond);
 add(A,0,0,2*t*t/D);add(A,x^xx,z^zz,2*t*t/D);add(A,4,0,-2*t*t*u/D**2);
 }
 let vals=eig(A),err=Math.max(...targetE.map((x,i)=>Math.abs(vals[i]-x)));
 tests.push({Delta:D,lowSpectrum:vals.slice(0,8),maxError:err,scaledError:err*Math.cbrt(D),gap:vals[1]-vals[0],highBand:vals[8]})
}
return {golay:{weights,rank:piv.size,subdivisionLayers:layers,threeBodyGadgets:three,ancillaQubits:logical-12,logicalRegisters:logical,spinOneCarriers:3*logical,targetGap:2},test:{targetE,tests}};
}
console.log(JSON.stringify(verify(T),null,2));
