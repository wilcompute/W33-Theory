console.log(JSON.stringify((()=>{
function polynomial(roots){let c=[1n];for(const x of roots){let d=Array(c.length+1).fill(0n);for(let j=0;j<c.length;j++){d[j]-=x*c[j];d[j+1]+=c[j];}c=d;}return c;}
function exactSpectrum(n, base, operators, roots){
 const dim=3**n,pow=Array.from({length:n},(_,i)=>3**i);
 const rows=Array.from({length:dim},(_,w)=>{const x=new Map([[w,BigInt(base)]]);
  const d=i=>Math.floor(w/pow[i])%3;
  for(const [i,j,c] of operators){const dw=d(j)-d(i),v=w+dw*(pow[i]-pow[j]);x.set(v,(x.get(v)||0n)+BigInt(c));}return [...x].filter(y=>y[1]!==0n);
 });
 const r=roots.map(BigInt),P=polynomial(r),D=r.length,tr=Array(D+1).fill(0n);
 const add=(M,v,a)=>M.set(v,(M.get(v)||0n)+a);
 for(let i=0;i<dim;i++){
  let v=new Map([[i,1n]]),ann=new Map();
  for(let j=0;j<=D;j++){
   tr[j]+=v.get(i)||0n;
   for(const [k,a] of v)add(ann,k,P[j]*a);
   if(j<D){const w=new Map();for(const [k,a] of v)if(a)for(const [l,b] of rows[k])add(w,l,a*b);v=w;}
  }
  if([...ann.values()].some(x=>x))throw Error('root set not sufficient');
 }
 const m=r.map((l)=>{const q=polynomial(r.filter(x=>x!==l)),d=r.filter(x=>x!==l).reduce((a,x)=>a*(l-x),1n),t=q.reduce((a,x,i)=>a+x*tr[i],0n);if(t%d)throw Error('nonintegral multiplicity');return [Number(l),Number(t/d)];}).filter(x=>x[1]);
 if(m.reduce((a,x)=>a+x[1],0)!==dim)throw Error('dimensions');
 return m;
}
const mk=(a,b)=>a.flatMap(i=>b.map(j=>[i,j,1]));
const selector=exactSpectrum(4,4,[[0,1,-1],[2,3,-1],...mk([0,1],[2,3])],[0,2,6,8]);
const H=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)H.push([i,j,2]);H.push([2,3,-3],[4,5,-3],...mk([2,3],[4,5]).map(([i,j])=>[i,j,3]));
const hs=Array.from(new Set([0,6,12,16,24,36].flatMap(x=>[0,6,18,24].map(y=>x+y)))).filter(x=>x<=54).sort((x,y)=>x-y);
const full=exactSpectrum(6,18,H,hs);
return {selectorEnergies:selector.map(([x,d])=>[x/2,d]),onsiteEnergiesTimesSix:full};


})(),null,2));
