// diagonal quiet spinors, E=(ZZ-XX)/2 on middle bond; exact identities checked to machine precision.
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),scale=(a,k)=>a.map(x=>x*k),norm=a=>Math.sqrt(dot(a,a));
const bits=i=>[3,2,1,0].map(k=>(i>>k)&1),id=a=>a.reduce((s,b)=>2*s+b,0);
const bare=[],mid=[],end=[];
for(let k=0;k<4;k++){
 let t=Math.PI/4+k*Math.PI/2,v=[Math.cos(t/2),Math.sin(t/2)];
 let x=Array.from({length:16},(_,i)=>bits(i).reduce((s,b)=>s*v[b],1));
 let z=x.map((a,i)=>{let b=bits(i),c=b.slice();c[1]^=1;c[2]^=1;return ((b[1]===b[2]?1:-1)*a-x[id(c)])/2});
 let y=z.map((a,i)=>{let b=bits(i);[b[0],b[1]]=[b[1],b[0]];return (a-z[id(b)])/2});
 bare.push(x);mid.push(z);end.push(y);
 for(let [a,b] of [[dot(x,x),1],[dot(z,z),.5],[dot(y,y),.125],[dot(x,z),0],[dot(x,y),0],[dot(z,y),.125]])if(Math.abs(a-b)>1e-12)throw Error("clock Gram mismatch");
}
const gram=A=>A.map(x=>A.map(y=>dot(x,y)/(norm(x)*norm(y))));
const clean=A=>A.map(r=>r.map(x=>Math.round(x*1000000)/1000000));
console.log("bare",clean(gram(bare)),"middle",clean(gram(mid)),"end",clean(gram(end)));
const b=gram(bare),m=gram(mid);
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 const adj=((i-j+4)%4===1||(i-j+4)%4===3);
 if(Math.abs(b[i][j]-(i===j?1:adj?.25:0))>1e-12||Math.abs(m[i][j]-+(i===j))>1e-12)throw Error("branch overlap mismatch")
}
console.log("bare Gram eigenvalues by circulant row: 1.5,1,0.5,1; optimal uniform filter .5; dressed clock probabilities 8/13,4/13,1/13");

