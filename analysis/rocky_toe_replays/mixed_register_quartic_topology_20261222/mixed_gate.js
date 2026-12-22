console.log(JSON.stringify((()=>{
const mod=(a,q)=>(a%q+q)%q;
let local=0,errors=0;
for(let a=0;a<8;a++)for(let b=0;b<64;b++){
 const p=[a&1,a>>1&1,a>>2],l=[b&3,b>>2&3,b>>4];
 const hol=(v,q)=>mod(v[0]+v[1]-v[2],q);
 const G=(v,j,q)=>v.map((x,i)=>mod(x+([[0,1],[1,2],[0,2]][i][1]===j)-([[0,1],[1,2],[0,2]][i][0]===j),q));
 const parity=(x,y)=>hol(x,2)*(hol(y,4)%2);
 const base=parity(p,l);
 for(let j=0;j<3;j++){
  if(parity(G(p,j,2),l)!==base||parity(p,G(l,j,4))!==base)throw Error('gauge');
  const p2=p.map((x,i)=>x^+(i===j)),l2=l.map((x,i)=>mod(x+ +(i===j),4));
  if((parity(p2,l)^base)!==hol(l,4)%2||(parity(p,l2)^base)!==hol(p,2))throw Error('single-fault propagation');
  local+=2;errors+=2;
 }
}
let bus=0;
for(let u=0;u<4;u++)for(let y=0;y<3;y++){
 let p=u%2,z=mod((-1)**p*y,3); if((p^(u%2))!==0 || z!==mod(u%2===0?y:-y,3))throw Error('clean bus');bus++;
}
const state=Array.from({length:12},(_,i)=>i),U=i=>i%4,y=i=>Math.floor(i/4),A=i=>4*mod(y(i)+1,3)+U(i),B=i=>4*mod(-y(i),3)+mod(U(i)+1,4);
const pow=(f,n,i)=>{while(n--)i=f(i);return i};
let normal=new Set();
for(let a=0;a<3;a++)for(let b=0;b<4;b++)normal.add(state.map(i=>pow(A,a,pow(B,b,i))).join());
if(normal.size!==12)throw Error('group');
for(const i of state)if(pow(A,3,i)!==i||pow(B,4,i)!==i||B(A(pow(B,3,i)))!==pow(A,2,i))throw Error('semidirect');
return {localGaugeChecks:local,localHookChecks:errors,bus,normal:normal.size};
})(),null,2));
