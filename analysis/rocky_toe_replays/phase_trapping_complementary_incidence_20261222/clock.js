console.log(JSON.stringify((()=>{
// Exact basis dynamics on rings for a translation-invariant packet gas.
const qOf=h=>(h-1)%3+1, dir=h=>Math.floor((h-1)/3)%2, stage=h=>Math.floor((h-1)/6)+1;
const pack=(q,d,k)=>q+3*d+6*(k-1);
function C(x,reverse=false){
 let [m,r,l,h]=x;
 if(+(r>0)+ +(l>0)+ +(h>0)!==1)return x.slice();
 let q=h?qOf(h):r||l,d=h?dir(h):+(l>0);
 if(q===m)return x.slice();
 if(!reverse){
  if(!h)return [m,0,0,pack(q,d,1)];
  if(stage(h)===1)return [q,0,0,pack(m,d,2)];
  return [m,d?0:q,d?q:0,0];
 }
 if(!h)return [m,0,0,pack(q,d,2)];
 if(stage(h)===2)return [q,0,0,pack(m,d,1)];
 return [m,d?0:q,d?q:0,0];
}
function stream(s,reverse=false){
 const n=s.length,e=reverse?-1:1;
 return s.map(([m,r,l,h],i)=>[m,s[(i-e+n)%n][1],s[(i+e+n)%n][2],h]);
}
const go=s=>stream(s.map(x=>C(x))), back=s=>stream(s,true).map(x=>C(x,true));
const signature=s=>{const n=[0,0,0];for(let [m,r,l,h] of s)for(let v of [m,r,l,h?qOf(h):0])if(v)n[v-1]++;return n.join();};
let local=0,states=0;
for(let m=1;m<=3;m++)for(let r=0;r<=3;r++)for(let l=0;l<=3;l++)for(let h=0;h<=12;h++){let x=[m,r,l,h];if(C(C(x),true).join()!==x.join()||signature([x])!==signature([C(x)]))throw Error('local');local++;}
for(let n=3;n<=4;n++){
 const s=Array.from({length:n},()=>[1,0,0,0]);
 function carriers(i,k){
  if(i===3*n){const y=go(s);if(signature(s)!==signature(y)||JSON.stringify(back(y))!==JSON.stringify(s))throw Error('global');states++;return;}
  const j=Math.floor(i/3),p=i%3+1;
  carriers(i+1,k);if(k>0)for(let q=1;q<=(p<3?3:12);q++){s[j][p]=q;carriers(i+1,k-1);}s[j][p]=0;
 }
 for(let m=0;m<3**n;m++){let t=m;for(let j=0;j<n;j++){s[j][0]=1+t%3;t=Math.floor(t/3);}carriers(0,2);}
}
const start=[[2,0,0,pack(1,0,1)],[1,0,0,0],[1,0,0,0],[1,1,0,0]],control=start.map(x=>x.slice());control[3][1]=0;
const c=go(go(control)),y=go(go(start)),z=go(y);
if(c[0][3]!==0||stage(y[0][3])!==2||!y[0][3]||z[0][3]!==0)throw Error('congestion delay');
return {local,states,controlRelease:2,trafficRelease:3};
})(),null,2));
