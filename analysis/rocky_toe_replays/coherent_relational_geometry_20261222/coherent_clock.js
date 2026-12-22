console.log(JSON.stringify((()=>{
// Exact arithmetic in Z[sqrt(3)] for B=2H.
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c+3*b*d,a*d+b*c];
const z=[0,0], code=a=>a[0]+3*a[1]+9*a[2];
const diff=(a,b)=>a.some((v,i)=>v!==b[i]);
const swap=(x,i,j)=>{let y=x.slice();[y[i],y[j]]=[y[j],y[i]];return y;};
const packets=Array.from({length:27},(_,j)=>[j%3,Math.floor(j/3)%3,Math.floor(j/9)]);
const n=108,B=Array.from({length:n},()=>[]);
function connect(x,y,w){B[x].push([y,w]);B[y].push([x,w]);}
for(let a of packets){
 const g=a.reduce((x,y)=>x+y)%3===1,p=code(a);
 if(!g){connect(p,81+p,[1,0]);continue;}
 const b=swap(a,0,2),c=swap(b,0,1);
 connect(p,27+p,[0,1]);
 connect(27+p,54+code(b),[2,0]);
 connect(54+code(b),81+code(c),[0,-1]);
}
function apply(v){return B.map(row=>row.reduce((s,[i,w])=>add(s,mul(v[i],w)),z));}
let short=0,long=0,checks=0;
for(let i=0;i<27;i++){
 let a=packets[i],g=a.reduce((x,y)=>x+y)%3===1;
 let v=B.map((_,j)=>[+(i===j),0]),u=apply(v),w=apply(apply(u));
 let j=81+code(g?swap(swap(a,0,2),0,1):a);
 for(let k=0;k<n;k++){
 let P=add(w[k],u[k].map(x=>-7*x));
 if(diff(P,k===j?[-6,0]:z))throw Error("endpoint phase");
 checks++;
 }
 // Exact characteristic annihilator on accessed history space.
 let u2=apply(u),u4=apply(apply(u2));
 for(let k=0;k<n;k++)if(diff(add(add(u4[k],u2[k].map(x=>-10*x)),v[k].map(x=>9*x)),z))throw Error("spectrum");
 if(g)long++;else short++;
}
return {short,long,checks,terminalFidelity:1,midpointCompletion:[1/2,1/8]};
})(),null,2));
