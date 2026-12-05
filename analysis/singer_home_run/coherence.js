function coherence(){
 const labels=[0,1],fuse=(a,b)=>a&&b?[0,1]:[a||b],allowed=(a,b,c)=>fuse(a,b).includes(c);
 const C=(a,b=0)=>[a,b],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],scale=([a,b],s)=>[a*s,b*s],sub=([a,b],[c,d])=>[a-c,b-d],norm=([a,b])=>Math.hypot(a,b);
 const phase=t=>[Math.cos(t),Math.sin(t)];
 function run(x,theta){
  let y=Math.sqrt(1-x*x);
  function F(a,b,c,t,e,i){
   if(!(allowed(a,b,e)&&allowed(e,c,t)&&allowed(b,c,i)&&allowed(a,i,t)))return 0;
   if(a===1&&b===1&&c===1&&t===1)return [[x,y],[y,-x]][e][i];
   return 1;
  }
  // Use the Fibonacci R_tau phase as reference for off-Fibonacci test.
  function R(a,b,t){if(!allowed(a,b,t))return [0,0];if(!a||!b)return [1,0];return phase(3*Math.PI/5+(t===0?theta:0))}
  let pentagon=[],hexagon=[];
  for(let a of labels)for(let b of labels)for(let c of labels)for(let d of labels)for(let t of labels)
   for(let e of fuse(a,b))for(let f of fuse(e,c))if(allowed(f,d,t))
    for(let g of fuse(c,d))for(let h of fuse(b,g))if(allowed(a,h,t)){
     let long=labels.reduce((s,i)=>s+F(a,b,c,f,e,i)*F(a,i,d,t,f,h)*F(b,c,d,h,i,g),0),short=F(e,c,d,t,f,g)*F(a,b,g,t,e,h);
     pentagon.push({labels:[a,b,c,d,t,e,f,g,h],residual:long-short});
    }
  for(let a of labels)for(let b of labels)for(let c of labels)for(let t of labels){
   let right=fuse(b,c).filter(i=>allowed(a,i,t)),left=fuse(a,b).filter(e=>allowed(e,c,t));
   for(let i of right)for(let j of right){
    let value=[0,0];for(let e of labels)for(let f of labels)value=add(value,scale(mul(R(a,b,e),R(a,c,f)),F(a,b,c,t,e,i)*F(b,a,c,t,e,f)*F(b,c,a,t,j,f)));
    hexagon.push({orientation:1,labels:[a,b,c,t,i,j],residual:norm(sub(value,i===j?R(a,i,t):[0,0]))})
   }
   for(let i of left)for(let j of left){
    let value=[0,0];for(let e of labels)for(let f of labels)value=add(value,scale(mul(R(b,c,e),R(a,c,f)),F(a,b,c,t,i,e)*F(a,c,b,t,f,e)*F(c,a,b,t,f,j)));
    hexagon.push({orientation:2,labels:[a,b,c,t,i,j],residual:norm(sub(value,i===j?R(i,c,t):[0,0]))})
   }
  }
  return {x,theta,pentagonEntries:pentagon.length,pentagonMax:Math.max(...pentagon.map(p=>Math.abs(p.residual))),pentagonLoss:pentagon.reduce((s,p)=>s+p.residual**2,0),hexagonEntries:hexagon.length,hexagonMax:Math.max(...hexagon.map(p=>p.residual)),pentagonWitnesses:pentagon.filter(p=>Math.abs(p.residual)>1e-8).slice(0,8)}
 }
 const x=(Math.sqrt(5)-1)/2,fib=run(x,3*Math.PI/5),w33=run(Math.sqrt(3/8),Math.acos(-1/3));if(fib.pentagonMax>1e-12||fib.hexagonMax>1e-12)throw Error(JSON.stringify(fib));
 const scan=Array.from({length:101},(_,i)=>{let x=i/100,r=run(x,3*Math.PI/5);return [x,r.pentagonLoss]});
 // Exact forcing scalar entry with total vacuum and all external labels tau.
 // Check its numerical polynomial against x^2+x-1 over the scan.
 const test=[];for(let x of [.1,.3,.5,.7,.9]){let r=run(x,0);let found=r.pentagonWitnesses.filter(p=>Math.abs(Math.abs(p.residual)-Math.abs(x*x+x-1))<1e-12);test.push({x,matchingWitnesses:found})}
 return {fib,w33,scan,test};
}
console.log(JSON.stringify(coherence(),null,2));
