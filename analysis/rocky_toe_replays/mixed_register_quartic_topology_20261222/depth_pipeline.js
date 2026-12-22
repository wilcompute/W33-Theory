console.log(JSON.stringify((()=>{
// Integer ray audit for independent coherent event trace versus ordered causal trace.
const A=x=>x^(x&1?2:0), B0=x=>x^4, B1=x=>x^(x&2?4:0);
let checks=0,switchesOrder=0;
for(let x=0;x<8;x++){
 const ab=B0(A(x)),ba=A(B0(x));
 if(ab!==ba)throw Error('independent square');
 // H ... H on order route. Twice normalized numerator is sum/difference.
 const rails=Array.from({length:2},()=>Array(8).fill(0));
 rails[0][ab]++;rails[0][ba]++;rails[1][ab]++;rails[1][ba]--;
 for(let b=0;b<2;b++)for(let y=0;y<8;y++){
  if(rails[b][y]!==2*+(b===0&&y===ab))throw Error('uncompute rail');
  checks++;
 }
 if(B1(A(x))!==A(B1(x)))switchesOrder++;
}
function sharp(L,d){
 let m=Math.ceil(L/d),u=Array(L).fill(0);
 for(let j=0;j<m;j++)u[j*d]=Math.sqrt(2/(m+1))*Math.sin(Math.PI*(j+1)/(m+1));
 let dot=u.reduce((s,x,i)=>s+x*(u[i+d]??0),0),want=Math.cos(Math.PI/(m+1));
 if(Math.abs(dot-want)>1e-14)throw Error('window bound');
 return dot;
}
let windows=0;for(let L=1;L<=80;L++)for(let d=1;d<=L+1;d++){sharp(L,d);windows++;}
return {checks,switchesOrder,windows,overlapExample:sharp(12,3)};
})(),null,2));
