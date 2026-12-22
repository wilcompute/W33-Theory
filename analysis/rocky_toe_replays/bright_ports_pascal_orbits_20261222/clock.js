console.log(JSON.stringify((()=>{
// Exact basis dynamics on rings for a translation-invariant packet gas.
const qOf=h=>(h-1)%3+1, dir=h=>Math.floor((h-1)/3)%2, stage=h=>Math.floor((h-1)/6)+1;
const pack=(q,d,k)=>q+3*d+6*(k-1);
function C(x,reverse=false,block=[]){
 let [m,r,l,h]=x;
 if(+(r>0)+ +(l>0)+ +(h>0)!==1)return x.slice();
 let q=h?qOf(h):r||l,d=h?dir(h):+(l>0);
 if(q===m||block[d]===1)return x.slice();
 if(!reverse){
  if(!h)return [m,0,0,pack(q,d,1)];
  if(stage(h)===1)return [q,0,0,pack(m,d,2)];
  return [m,d?0:q,d?q:0,0];
 }
 if(!h)return [m,0,0,pack(q,d,2)];
 if(stage(h)===2)return [q,0,0,pack(m,d,1)];
 return [m,d?0:q,d?q:0,0];
}
const mod=x=>(x%3+3)%3, ch=a=>a?a-1:0;
const Q=x=>mod(ch(x[0])+ch(x[1])+ch(x[2])+ch(x[3]?qOf(x[3]):0));
const gauss=(s,E)=>s.map((x,i)=>mod(E[i]-E[(i+s.length-1)%s.length]-Q(x))).join();
const swapPorts=s=>s.map(([m,r,l,h])=>[m,l,r,h]);
let bonds=0;
function B(s,E,test=false){
 const n=s.length;
 for(let i=0;i<n;i++){
  const j=(i+1)%n,p=s[i][2],q=s[j][1],old=test?gauss(s,E):"";
  E[i]=mod(E[i]-ch(p)+ch(q));s[i][2]=q;s[j][1]=p;
  if(test){bonds++;if(gauss(s,E)!==old)throw Error("bond");}
 }
}
const col=(s,E,rev)=>s.map((x,i)=>C(x,rev,[E[i],E[(i+s.length-1)%s.length]]));
function go(s,E){
 let t=col(s,E,false),F=E.slice();
 if(gauss(t,F)!==gauss(s,E))throw Error("collision");
 t=swapPorts(t);B(t,F,true);return [t,F];
}
function back(s,E){let t=s.map(x=>x.slice()),F=E.slice();B(t,F);t=swapPorts(t);return [col(t,F,true),F];}
let states=0;
for(let n=3;n<=4;n++){
 const s=Array.from({length:n},()=>[1,0,0,0]);
 function carriers(i,k){
  if(i===3*n){
   if(mod(s.reduce((t,x)=>t+Q(x),0)))return;
   for(let a=0;a<3;a++){
    let e=a,E=s.map(x=>e=mod(e+Q(x)));
    if(gauss(s,E)!==Array(n).fill(0).join())throw Error("initial");
    const [y,F]=go(s,E);if(JSON.stringify(back(y,F))!==JSON.stringify([s,E]))throw Error("inverse");
    states++;
   }return;
  }
  const j=Math.floor(i/3),p=i%3+1;
  carriers(i+1,k);if(k>0)for(let q=1;q<=(p<3?3:12);q++){s[j][p]=q;carriers(i+1,k-1);}s[j][p]=0;
 }
 for(let m=0;m<3**n;m++){let t=m;for(let j=0;j<n;j++){s[j][0]=1+t%3;t=Math.floor(t/3);}carriers(0,2);}
}
const s=[[3,2,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]],a=go(s,[0,0,0,0]),b=go(s,[1,1,1,1]);
if(!a[0][0][3]||b[0][1][1]!==2||b[1][0]!==0)throw Error("feedback");
let shifts=0,undetected=[];
for(let n=3;n<=7;n++){let k=0;for(let w=1;w<3**n;w++){
 let a=[],v=w;for(let i=0;i<n;i++){a.push(v%3);v=Math.floor(v/3);}
 if(a.every((x,i)=>x===a[(i+1)%n])){k++;if(a.some(x=>!x))throw Error("weight");}shifts++;
}if(k!==2)throw Error("shift kernel");undetected.push([n,k]);}
return {states,bonds,feedback:[a,b],shifts,undetected};
})(),null,2));
