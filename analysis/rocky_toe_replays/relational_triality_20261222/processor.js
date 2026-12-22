const A=require('node:assert/strict'),q=x=>(x%3+3)%3;
const tensor=(a,b)=>a.flatMap(x=>b.map(y=>q(x*y)));
const code=(l)=>{if(!l)return {X:[],Z:[],LX:[1],LZ:[1]};const c=code(l-1),n=c.LX.length,out={X:[],Z:[],LX:tensor([0,1,2],c.LX),LZ:tensor([2,1,0],c.LZ)};for(const k of ['X','Z']){for(let b=0;b<3;b++)for(const r of c[k])out[k].push([...Array(b*n).fill(0),...r,...Array((2-b)*n).fill(0)]);out[k].push(tensor([1,1,1],c['L'+k]));}return out;};
const C=code(3),N=27;
const dot=(a,b)=>q(a.reduce((s,x,i)=>s+x*b[i],0));
for(const x of C.X)for(const z of C.Z)A.equal(dot(x,z),0);
for(const x of C.X)A.equal(dot(x,C.LZ),0);
for(const z of C.Z)A.equal(dot(z,C.LX),0);
A.equal(dot(C.LX,C.LZ),1);
const encode=a=>a.reduce((s,t,i)=>s|(t<<(2*i)),0);
const pack=(i,j)=>[encode([...C.Z,C.LZ].map(r=>q(i*r[j]))),encode([...C.X,C.LX].map(r=>q(i*r[j])))];
const vals=Array.from({length:N},(_,k)=>Array.from({length:8},(_,w)=>{const j=w+1;return [pack(j%3,k)[0],pack(Math.floor(j/3),k)[1]];}));
const low=0x05555555,sMask=(1<<26)-1;
const sum=(a,b)=>{const x=a&low,y=b&low,u=(a>>>1)&low,v=(b>>>1)&low;const xx=((~(u|v)&(x^y))|(u&v))&low,uu=((~(x|y)&(u^v))|(x&y))&low;return xx|(uu<<1);};
for(let a=0;a<27;a++)for(let b=0;b<27;b++){const d=n=>[n%3,Math.floor(n/3)%3,Math.floor(n/9)];A.equal(sum(encode(d(a)),encode(d(b))),encode(d(a).map((x,i)=>q(x+d(b)[i]))));}
const map=new Map(), count=[0,0,0,0], aliases=[0,0,0,0];
const test=(a,b,w)=>{const s=(a&sMask)*67108864+(b&sMask),l=(a>>>26)*3+(b>>>26);if(map.has(s)){A.equal(map.get(s),l);aliases[w]++;}else map.set(s,l);count[w]++;};
test(0,0,0);
for(let i=0;i<N;i++)for(const[a,b]of vals[i])test(a,b,1);
for(let i=0;i<N;i++)for(const[a,b]of vals[i])for(let j=i+1;j<N;j++)for(const[x,y]of vals[j])test(sum(a,x),sum(b,y),2);
for(let i=0;i<N;i++)for(const[a,b]of vals[i])for(let j=i+1;j<N;j++)for(const[x,y]of vals[j]){
 const p=sum(a,x),r=sum(b,y);for(let k=j+1;k<N;k++)for(const[u,v]of vals[k])test(sum(p,u),sum(r,v),3);
}
A.equal(String(count),'1,216,22464,1497600');
const l2=code(2), embed=v=>[...v,...Array(18).fill(0)], x=embed([1,2,0,0,0,0,0,0,0]),y=embed([0,0,0,1,2,0,0,0,0]);
A.equal(String(l2.X.map(r=>dot(r,x))),String(l2.X.map(r=>dot(r,y))));
const s1=C.X.map(r=>dot(r,x)),s2=C.X.map(r=>dot(r,y));A.ok(String(s1)!==String(s2));
const dist=C.LZ.filter(x=>x!==0).length;A.equal(dist,8);
console.log(JSON.stringify({count,aliases,unique:map.size,receiptSyndromeA:s1,receiptSyndromeB:s2,macroSingle:27*584,macroCrossColumnPairs:351*584**2,macroCrossColumnTriples:2925*584**3}));
