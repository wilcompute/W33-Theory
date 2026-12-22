const A=require('node:assert/strict'),q=x=>(x%3+3)%3,R=[0,1,2],B=[0,1,2,3,4],N=9;
// Register indices u,w,p,q,branch. Each encoded operation is columnwise.
const gates=[['s',2,0,-1],['s',3,0,-1],['s',0,1,1],['s',1,0,-1],['s',0,1,1],['n',0],['s',2,0,1],['s',3,0,1],['n',4],['x',4]];
const each=R.flatMap(u=>R.flatMap(w=>R.flatMap(p=>R.flatMap(r=>R.map(b=>[u,w,p,r,b])))));
for(const input of each){const a=input.slice();for(const[g,i,j,s]of gates){if(g==='s')a[j]=q(a[j]+s*a[i]);if(g==='n')a[i]=q(-a[i]);if(g==='x')a[i]=q(a[i]+1);}
const[u,w,p,r,b]=input;A.equal(String(a),String([q(w+p+r),q(u-p-r),p,r,q(1-b)]));}
const propagation=(p,start)=>{for(const[g,i,j,s]of gates.slice(start)){if(g==='s'){p[j][0]=q(p[j][0]+s*p[i][0]);p[i][1]=q(p[i][1]-s*p[j][1]);}if(g==='n')p[i]=p[i].map(x=>q(-x));}return p;};
let cases=0, sameColumnPairs=0;
const E=[];
for(let k=0;k<gates.length;k++){const[g,i,j]=gates[k],F=[];for(let n=1;n<(g==='s'?81:9);n++){const p=B.map(()=>[0,0]);p[i]=[n%3,Math.floor(n/3)%3];if(g==='s')p[j]=[Math.floor(n/9)%3,Math.floor(n/27)%3];F.push(propagation(p,k+1));cases+=N;}E.push(F);}
for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)for(const a of E[i])for(const b of E[j]){
 const support=B.map(k=>a[k].some((x,l)=>q(x+b[k][l])!==0)?1:0);
 A.ok(support.every(w=>w<=1));sameColumnPairs+=N;
}
const code=(j,a)=>[a,q(a+j),q(a+2*j)];
const out=[];for(const a of R)for(const b of R)for(const c of R)for(const d of R)for(const j of R){
 const y=code(j,a).flatMap((k,i)=>code(k,[b,c,d][i]));out.push(y);
 const phase=(v)=>q(v.reduce((s,z,i)=>s+z*y[i],0));
 A.equal(phase([1,2,0,2,1,0,0,0,0]),j);
}
const e1=[1,2,0,0,0,0,0,0,0],e2=[0,0,0,1,2,0,0,0,0];
const X=[[1,1,1,0,0,0,0,0,0],[0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,1,1,1],[0,1,2,0,1,2,0,1,2]];
const syn=e=>X.map(x=>q(x.reduce((s,b,i)=>s+b*e[i],0)));
A.equal(String(syn(e1)),String(syn(e2)));A.equal(String(syn(e1)),'0,0,0,2');
for(let j=0;j<out.length;j++)A.equal(q(out[j].reduce((s,v,i)=>s+v*(e1[i]-e2[i]),0)),j%3);
console.log(JSON.stringify({basis:each.length,encodedSingleLocationCases:cases,sameColumnPairs,aliasSyndrome:syn(e1)}));