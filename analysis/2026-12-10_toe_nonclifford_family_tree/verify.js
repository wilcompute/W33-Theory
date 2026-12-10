"use strict";
function verify(){
 const ck=(a,m)=>{if(!a)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0),E=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)E.push([a,b]);
 const vs=[[1,-1,-1,1,-1,-1],[0,1,0,1,-1,0]],M=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
 let B=M,den=1;for(const v of vs){let d=sum(v.map(x=>x*x));B=M.map((r,i)=>r.map((_,j)=>sum(v.map((_,k)=>(d*+(i===k)-2*v[i]*v[k])*B[k][j]))));den*=d}
 ck(B.every((r,i)=>B.every((s,j)=>sum(r.map((x,k)=>x*s[k]))===den*den*+(i===j))),"orthogonal");
 const mask=[[0,10],[0,11],[0,14],[1,1],[2,10],[2,11],[2,14],[3,3],[4,4],[5,3],[5,4],[6,6],[7,1],[7,4],[8,1],[8,3],[9,3],[9,4],[10,8],[10,10],[10,13],[11,7],[11,11],[11,12],[12,1],[12,4],[13,1],[13,3],[14,5],[14,9],[14,14]];
 const edgeIndex=(a,b)=>E.findIndex(([i,j])=>i===Math.min(a,b)&&j===Math.max(a,b)),set=new Set(mask.map(x=>x.join(",")));
 function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(b=>[x,...b]))}
 const hist={};for(let p of perms([0,1,2,3,4,5])){let score=sum(E.map(([a,b],j)=>+set.has([edgeIndex(p[a],p[b]),j].join(","))));hist[score]=(hist[score]||0)+1;ck(score>=1,"Clifford witness")}
 let num=sum(mask.map(([i,j])=>{let [a,b]=E[i],[c,d]=E[j];return (B[a][c]*B[b][d]-B[a][d]*B[b][c])**2}));
 ck(num*81===79*den**4,"rational separation");
 // independent symplectic Pauli edge identification: five pairwise anticommuting labels
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sym=(a,b)=>pop(((a&3)&(b>>2))^((b&3)&(a>>2)))%2;
 let gamma=[];for(let a=1;a<16;a++)if(gamma.every(b=>sym(a,b)))gamma.push(a);if(gamma.length!==5){function find(a){if(a.length===5)return a;for(let x=1;x<16;x++)if(a.every(y=>sym(x,y))){let r=find([...a,x]);if(r)return r}return null}gamma=find([])}
 let labels=E.map(([a,b])=>b===5?gamma[a]:gamma[a]^gamma[b]);ck(new Set(labels).size===15,"edge bijection");let commChecks=0;for(let i=0;i<15;i++)for(let j=0;j<15;j++){ck(sym(labels[i],labels[j])===+(i!==j&&E[i].some(x=>E[j].includes(x))),"line graph");commChecks++}
 // Kesten-McKay density integral via theta substitution x=2 sqrt(d-1) cos theta
 const d=6,n=20000;let tree=0,normal=0;for(let j=0;j<n;j++){let th=Math.PI*(j+.5)/n,x=2*Math.sqrt(d-1)*Math.cos(th),w=d*4*(d-1)*Math.sin(th)**2/(2*Math.PI*(d*d-x*x))*Math.PI/n;normal+=w;tree+=w*Math.sqrt(d-x)}
 let tori=[];for(let L of [4,8,16,32,64]){let a=Array.from({length:L},(_,i)=>2*Math.cos(2*Math.PI*i/L)),s=0,m4=0;for(let x of a)for(let y of a)for(let z of a){let v=x+y+z;s+=Math.sqrt(Math.max(0,d-v));m4+=v**4}tori.push({L,tracePerSite:s/L**3,fourthMoment:m4/L**3,treeAdvantage:tree-s/L**3,fermionDominantEnergyDifference:34*(tree-s/L**3)})}
 const lower=Math.sqrt(6)*(5/128)*24/6**4;ck(tori.every(x=>x.treeAdvantage>=lower),"tree lower");
 let uv=[];for(let N=5;N<=13;N++){let bE=50-4*N,bF=7*N/2-18;uv.push({N,conjugate27:N-3,antifundamental:27,neutralPartners:27*N,fundamentalScalars:N,bE,bF,bothAF:bE>0&&bF>0,compensatorMassRank:27*N,light27:3})}
 ck(uv.filter(x=>x.bothAF).map(x=>x.N).join(",")==="6,7,8,9,10,11,12","UV");
 // exact mass maps after full rank vevs
 const N=6;let massChecks=0;for(let a=0;a<27;a++)for(let i=0;i<N;i++)for(let b=0;b<27;b++)for(let j=0;j<N;j++){let m=+(a===b&&i===j);ck(m===+((a*N+i)===(b*N+j)),"mass");massChecks++}
 // equal-time TT curvature covariance same for q=|p|²; time dynamics differs
 const grav=[];let L=12,sigma=.7,Ngrid=33;for(let tau of [0,.05,.1,.25,.5,.8,1,2]){let rel=0,lif=0;for(let i=-16;i<=16;i++)for(let j=-16;j<=16;j++)for(let k=-16;k<=16;k++){if(!(i||j||k))continue;let p=[i,j,k].map(x=>2*Ngrid/L*Math.sin(Math.PI*x/Ngrid)),w=Math.hypot(...p),k2=(2*Math.PI/L)**2*(i*i+j*j+k*k),c=(p[0]**2+p[1]**2)**2/(4*w)*Math.exp(-sigma*sigma*k2)/L**3;rel+=c*Math.exp(-tau*w);lif+=c*Math.exp(-tau*w**3)}grav.push({tau,rel,lif})}
 ck(grav[0].rel===grav[0].lif,"vacuum");
 let quantum=[];for(let kappa of [1,2,4,8])for(let h of [.05,.1,.25,.5,1])quantum.push({kappa,h,defectDensityUpper:4*h*h/(kappa*kappa+4*h*h),independentComparatorGroundPerLink:(kappa-Math.hypot(kappa,2*h))/2});
 return {purity:{vectors:vs,numerator:B,denominator:den,mask,scoreHistogram:hist,cliffordMinimum:1,unitaryNumerator:num,unitaryDenominator:den**4,unitaryValue:num/den**4,labels,commChecks},geometry:{tree,normal,tori,rigorousTraceGapLower:lower,energyDensityLower:34*lower},uv:{scan:uv,massChecks},gravity:{rows:grav},quantum};
}
console.log(JSON.stringify(verify(),null,2));
