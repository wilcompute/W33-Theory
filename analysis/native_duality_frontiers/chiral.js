function chiral(){
 const ok=(x,s)=>{if(!x)throw Error(s)},hyp=[];
 function minSing(M,L){if(M===0)return 0;let v=Array(L).fill(1/Math.sqrt(L)),scale=Math.abs(M)**L; // scaled inverse K^-1 lower triangular, entries M^(L-1-(i-j))
 let K=Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>i>=j?M**(L-1-i+j):0)),mul=(v,tr)=>v.map((_,i)=>v.reduce((s,x,j)=>s+x*(tr?K[j][i]:K[i][j]),0));
 let n=0;for(let it=0;it<100;it++){let w=mul(mul(v,false),true);n=Math.hypot(...w);v=w.map(x=>x/n)}return scale/Math.sqrt(n)}
 let slabs=[];for(let M of [.25,.5,.8])for(let L of [4,8,12,16,32]){let n=Math.sqrt((1-M*M)/(1-M**(2*L))),s=minSing(M,L),res=n*M**L;ok(s<=res+1e-12,"variational");slabs.push({M,L,minimumSingular:s,bound:res,asymptotic:(1-M*M)*M**L})}
 let scans=[];for(let [N,a] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){let loc=[],zeros=[],maxResidual=0;for(let k=0;k<N;k++){let p=a.map(t=>2*Math.PI*((t*k)%N)/N),d=p.reduce((s,x)=>s+1-Math.cos(x),0),E=Math.hypot(...p.map(Math.sin));if(d<1-1e-12){let L=64,M=d,n=Math.sqrt((1-M*M)/(1-M**(2*L))),f=Array.from({length:L},(_,i)=>n*M**i),res=Math.hypot(...f.map((x,i)=>M*x-(f[i+1]||0)));maxResidual=Math.max(maxResidual,res);loc.push({k,M,E});if(E<1e-12)zeros.push(k)}}ok(zeros.length===1&&zeros[0]===0,"one boundary node");scans.push({N,localized:loc.length,zeros,maxResidual,nearest:loc.filter(x=>x.k).sort((a,b)=>a.E-b.E).slice(0,3)})}
 const weights=[[1,0],[-1,1],[0,-1]],reps=[[1,-1,0],[-1,0,1],[0,1,-1]],W=[];for(let rep of reps){let L=rep.map(s=>s?weights.map(w=>w.map(x=>s*x)):[[0,0]]);for(let a of L[0])for(let b of L[1])for(let c of L[2])W.push([...a,...b,...c])}
 let linear=W[0].map((_,i)=>W.reduce((s,w)=>s+w[i],0)),cubic=0;for(let i=0;i<6;i++)for(let j=0;j<6;j++)for(let k=0;k<6;k++){ok(W.reduce((s,w)=>s+w[i]*w[j]*w[k],0)===0,"Cartan anomaly");cubic++}
 const blocks=[["Q",6,1],["D",3,-2],["uC",3,-4],["dC",3,2],["DC",3,2],["Lplus",2,3],["Lminus1",2,-3],["Lminus2",2,-3],["eC",1,6],["N1",1,0],["N2",1,0]];let y1=blocks.reduce((s,[_,n,y])=>s+n*y,0),y3=blocks.reduce((s,[_,n,y])=>s+n*y**3,0);ok(y1===0&&y3===0&&blocks.reduce((s,x)=>s+x[1],0)===27,"hypercharge");
 return {slabs,scans,bulkDegreeConvention:[-9,-7,-5,-3,-1,1].map(m=>({m,degree:[1,4,6,4,1].reduce((s,c,j)=>s+(m+2*j<0?(-1)**j*c:0),0)})),anomalies:{weights:W.length,linear,cubicTests:cubic,hyperchargeTimes6:blocks,linearHypercharge:y1,cubicHypercharge:y3,SU2Doublets:6}};
}
console.log(JSON.stringify(chiral(),null,2));
