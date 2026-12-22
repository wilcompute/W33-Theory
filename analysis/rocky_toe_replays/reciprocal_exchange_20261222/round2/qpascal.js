console.log(JSON.stringify((()=>{
const mod=(a,p)=>(a%p+p)%p;
function inv(w){let b=0,s=0;for(const x of w){if(x)s+=0,b++;else s+=b;}return s}
let words=0,basisChecks=0,orbits=0,tables=[];
for(const p of [2,3,5,7])for(let N=p;N<=15;N+=p){
 let count=0;
 for(let mask=0;mask<(1<<N);mask++){
  let w=Array.from({length:N},(_,i)=>(mask>>i)&1);let k=w.reduce((a,b)=>a+b,0),a=inv(w);
  let rot=w.slice(1).concat(w[0]),b=inv(rot);
  if(mod(b-a-k,p)!==0)throw Error('cyclic inversion');words++;
  let v=w.slice(),L=0,canonical=true;
  do{let key=v.reduce((x,z,i)=>x+(z<<i),0);if(key<mask){canonical=false;break}L++;v=v.slice(1).concat(v[0]);}while(v.some((z,i)=>z!==w[i]));
  if(!canonical)continue;
  if(k*L%p)throw Error('closure');orbits++;
  for(let s=0;s<p;s++)for(let j=0;j<p;j++){
   let image=[],u=w.slice();
   for(let r=0;r<L;r++){
    let x=j,phase=0;
    for(let i=N-1;i>=0;i--)if(u[i])phase+=s*x;else x=mod(x+1,p);
    if(r===0)image=[x,phase];
    if(x!==image[0]||mod(phase-image[1]-s*k*r,p))throw Error('word action');
    basisChecks++;u=u.slice(1).concat(u[0]);
   }
  }
  count++;
 }
 tables.push({p,N,orbits:count});
}
return {words,basisChecks,orbits,tables};
})(),null,2));
