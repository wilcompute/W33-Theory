// Count all symplectic/similitude bases and those preserving the two
// differently weighted character planes of the explicit H243 embedding.
const mod=x=>(x%3+3)%3;
const V=Array.from({length:81},(_,j)=>Array.from({length:4},(_,i)=>Math.floor(j/3**i)%3));
const omega=(v,w)=>mod(v[0]*w[1]-v[1]*w[0]+v[2]*w[3]-v[3]*w[2]);
const plane=v=>v[0]||v[1]?(v[2]||v[3]?2:0):1;
const nz=V.slice(1);
const result=[];
for(const mu of [1,2]){
 let total=0,preserved=0;
 for(const a of nz)for(const b of nz)if(omega(a,b)===mu){
  const perp=nz.filter(v=>!omega(a,v)&&!omega(b,v));
  for(const c of perp)for(const d of perp)if(omega(c,d)===mu){
   total++;
   if(plane(a)===0&&plane(b)===0&&plane(c)===1&&plane(d)===1)preserved++;
  }
 }
 if(total!==51840||preserved!==576)throw Error('normalizer count');
 result.push({multiplier:mu,total,preserved,index:total/preserved});
}
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
