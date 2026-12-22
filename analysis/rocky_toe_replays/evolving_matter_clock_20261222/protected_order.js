console.log(JSON.stringify((()=>{
const mod=a=>(a%3+3)%3;
const encode=(j,l)=>l===0?[[j]]:[0,1,2].flatMap(a=>encode(a,l-1).flatMap(u=>encode(mod(a+j),l-1).flatMap(v=>encode(mod(a+2*j),l-1).map(w=>u.concat(v,w)))));
const dot=(x,y)=>mod(x.reduce((a,v,i)=>a+v*y[i],0));
let checks=0;
for(let l=1;l<=2;l++){
 const C=[0,1,2].map(j=>encode(j,l)),N=3**l,z=l===1?[0,2,1]:[0,2,1].flatMap(x=>[0,2,1].map(y=>mod(x*y)));
 for(let c=0;c<3;c++)for(let y=0;y<3;y++)for(let u of C[c])for(let v of C[y]){
  const w=u.map((x,i)=>mod(x+v[i]));
  if(!C[mod(c+y)].some(b=>b.every((x,i)=>x===w[i])))throw Error('SUM');
  for(let s=0;s<3;s++)if(mod(s*(dot(z,w)-dot(z,v)))!==mod(s*c))throw Error('charge');
  checks++;
 }
 for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let v of C[k]){
  const coeff=[0,0,0];for(const u of C[j])coeff[dot(u,v)]++;
  const exp=mod((-1)**l*j*k);
  if(coeff.some((a,i)=>a!==(i===exp?C[j].length:0)))throw Error('Fourier sign');
 }
}
const gates=[];
for(let i of [4,5,7,8])gates.push(['b',i]);
for(let i=0;i<9;i++)gates.push(['+',i]);
for(let i of [4,5,7,8])gates.push(['b',i]);
for(let i=0;i<9;i++)gates.push(['-',i]);
for(let i=0;i<9;i++)gates.push(['f',i]);
let faults=0;
for(let t=0;t<gates.length;t++){
 const [g,i]=gates[t],pair=g==='+'||g==='-';
 for(let p=1;p<(pair?81:9);p++){
  let [x,z,y,w]=[p%3,Math.floor(p/3)%3,Math.floor(p/9)%3,Math.floor(p/27)%3];
  const E=Array.from({length:9},()=>[0,0,0,0]);
  E[i]=pair?[x,z,y,w]:g==='b'?[0,0,x,z]:[x,z,0,0];
  for(let j=t+1;j<gates.length;j++){
   const [h,k]=gates[j], [a,b,c,d]=E[k];
   if(h==='+'||h==='-'){let s=h==='+'?1:-1;E[k]=[a,mod(b-s*d),mod(c+s*a),d]}
   if(h==='f')E[k]=[b,mod(-a),c,d];
  }
  if(E.some((q,j)=>i!==j&&q.some(Boolean)))throw Error('spread');
  faults++;
 }
}
if(faults!==1576)throw Error('fault count');
return {checks,faults,gateCount:gates.length};

})(),null,2));
