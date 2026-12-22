console.log(JSON.stringify((()=>{
function geom(q){
 const n=2,d=4,D=q*q,mod=x=>(x%q+q)%q,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const sp=(u,v)=>mod(dot(u.slice(0,2),v.slice(2))-dot(u.slice(2),v.slice(0,2)));
 const rays=[];let half=(q+1)/2;
 for(let p=0;p<d;p++)for(let r=p+1;r<d;r++){let ps=[p,r],B=ps.map(t=>Array.from({length:d},(_,j)=>+(j===t))),free=[];
 for(let i=0;i<2;i++)for(let j=ps[i]+1;j<d;j++)if(!ps.includes(j))free.push([i,j]);
 for(let k=0;k<q**free.length;k++){let x=k;for(let [i,j] of free){B[i][j]=x%q;x=Math.floor(x/q)}if(sp(B[0],B[1]))continue;
 let V=new Int16Array(D).fill(-1),count=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){let w=Array.from({length:d},(_,j)=>mod(a*B[0][j]+b*B[1][j])),u=w[0]+q*w[1],ph=mod(half*(w[0]*w[2]+w[1]*w[3]));if(V[u]!==-1&&V[u]!==ph)throw Error("section");if(V[u]<0)count++;V[u]=ph;}
 rays.push({V,count});}}
 const N=rays.length,sq=new Set(Array.from({length:q-1},(_,i)=>mod((i+1)**2))),nr=Array.from({length:q-1},(_,i)=>i+1).find(a=>!sq.has(a)),P=Array.from({length:N},()=>new Int8Array(N).fill(-1));let adj=P.map(()=>[]),F=P.map(()=>new Int8Array(N).fill(-1));
 for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){
 let H=new Int32Array(q);for(let k=0;k<D;k++)if(rays[i].V[k]>=0&&rays[j].V[k]>=0)H[mod(rays[j].V[k]-rays[i].V[k])]++;
 let diff=H[1]-H[nr],r=0,norm2=0;
 if(diff){if(diff%2||2*H[0]!==H[1]+H[nr]||Array.from(H).slice(1).some((v,k)=>v!==(sq.has(k+1)?H[1]:H[nr])))throw Error("gauss histogram");r=(q%4===3?1:0)+(diff<0?2:0);norm2=q*(diff/2)**2;}
 else{if(Array.from(H).slice(1).some(v=>v!==H[1]))throw Error("real hist");r=H[0]-H[1]>0?0:2;norm2=(H[0]-H[1])**2;}
 F[i][j]=r;F[j][i]=(4-r)%4;if(norm2*q===rays[i].count*rays[j].count){P[i][j]=r;P[j][i]=(4-r)%4;adj[i].push(j);adj[j].push(i);}
 else if(norm2*q*q!==rays[i].count*rays[j].count)throw Error('overlap');
 }

 const stats={};const R=[1,0,-1,0],I=[0,1,0,-1];let samples=0;const ABstats={};let parityOK=true;const gauge=new Int8Array(N).fill(-1);gauge[0]=0;let queue=[0];for(let a of queue)for(let c of adj[a]){const val=(gauge[a]+(q%4===3?1:0)+P[a][c])%2;if(gauge[c]<0){gauge[c]=val;queue.push(c)}else if(gauge[c]!==val)parityOK=false;}if(!parityOK)throw Error('phase parity gauge');
 for(let a=0;a<N;a++)for(let c=0;c<N;c++){
 let counts=[0,0,0,0];for(const b of adj[a])if(P[b][c]>=0)counts[(P[a][b]+P[b][c])%4]++;
 const type=a===c?'diag':P[a][c]>=0?'adj':'opp';const ref=a===c?0:F[a][c];let x=counts[(ref)%4]-counts[(ref+2)%4],y=counts[(ref+1)%4]-counts[(ref+3)%4];let key=type+':'+x+','+y;stats[key]=(stats[key]||0)+1;samples++;
 let ab=[0,0,0,0];for(const t of adj[a])if(t!==c&&P[t][c]<0)ab[(P[a][t]+F[t][c])%4]++;
 let ux=ab[ref]-ab[(ref+2)%4],uy=ab[(ref+1)%4]-ab[(ref+3)%4];if(ux!==(type==="adj"?q*q:0)||uy!==0)throw Error('AB identity');let kk=type+':'+ux+','+uy;ABstats[kk]=(ABstats[kk]||0)+1;
 }
 const dplus=(q*q+1)/2;return {q,N,degree:adj[0].length,stats,ABstats,samples,parityGauge:parityOK,spectrum:{positive:dplus,negative:dplus,zero:N-2*dplus,eigenvalue:(q+1)*Math.sqrt(q)},quarterPeriod:{return:q*q/(q+1)**2,neighborTotal:1/(q+1),oppositeTotal:q/(q+1)**2},halfPeriodReturn:(q-1)**2/(q+1)**2};
}
return [3,5,7,11].map(geom);

})(),null,2));
