const A=require('node:assert/strict'),q=x=>(x%3+3)%3,R=[0,1,2],f=[0,1,-1];
const P=R.flatMap(x=>R.map(y=>[x,y])).slice(1), S=P.map((_,i)=>i);
const sum=(v)=>[q(v.reduce((s,i)=>s+P[i][0],0)),q(v.reduce((s,i)=>s+P[i][1],0))];
const det=(a,b)=>q(a[0]*b[1]-a[1]*b[0]);
const pop=x=>x.toString(2).replace(/0/g,'').length;
const sets=m=>S.filter(i=>m>>i&1);
let groups,B;
for(let a=1;a<256;a++)if(pop(a)===3)for(let b=1;b<256;b++)if(pop(b)===3&&(a&b)===0){const g=[sets(a),sets(b),sets(255-a-b)],s=g.map(sum);if(det(s[0],s[1])!==0&&!groups){groups=g;B=s;}}
A.ok(groups);
const synd=e=>[q(e.reduce((s,a,i)=>s+a*P[i][0],0)),q(e.reduce((s,a,i)=>s+a*P[i][1],0))];
const ph=e=>q(e.reduce((x,y)=>x+y,0));
for(const j of R)for(const a of R)for(const b of R){
 const word=P.map(([x,y])=>q(j+a*x+b*y));
 A.equal((9+word.reduce((s,x)=>s-f[x],0))%9,(9+f[j])%9);
}
const supp=[];let sharedAccepted=0,sharedWrong=0;
for(const g of R)for(const h of R)for(const k of R){
 const e=S.map(i=>[g,h,k][groups.findIndex(w=>w.includes(i))]),s=synd(e);
 A.equal(s.every(x=>x===0),g===h&&h===k);
 if(s.every(x=>x===0)){sharedAccepted++;if(ph(e))sharedWrong++;A.equal(ph(e),q(8*g));}
}
let AC=0,WR=0,weight=[];
for(let n=0;n<3**8;n++){
 const e=S.map(i=>Math.floor(n/3**i)%3),s=synd(e),p=ph(e),w=e.filter(Boolean).length;
 if(!weight[w])weight[w]=[0,0];
 for(const a of R)for(const b of R)for(const j of R){const word=P.map(([x,y])=>q(j+a*x+b*y));A.equal(q(word.reduce((z,v,i)=>z+v*e[i],0)),q(j*p+a*s[0]+b*s[1]));}
 if(!s[0]&&!s[1]){AC++;weight[w][0]++;if(p){WR++;weight[w][1]++;}}
}
A.equal(AC,729);A.equal(WR,486);
console.log(JSON.stringify({groups:groups.map(g=>g.map(i=>P[i])),B,AC,WR,weight,sharedAccepted,sharedWrong,exactPhaseChecks:3**8*27}));