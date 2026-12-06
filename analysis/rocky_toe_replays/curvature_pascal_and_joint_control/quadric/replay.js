const pp=[], idx=new Map;
for(let n=1;n<81;n++){const v=Array.from({length:4},(_,i)=>Math.floor(n/3**i)%3);if(v.find(x=>x)!==1)continue; idx.set(n,pp.length);pp.push(v);}
const norm=v=>{let a=v.find(x=>x);return idx.get(v.reduce((s,x,i)=>s+((a*x)%3)*3**i,0));};
const bits=Array.from({length:130},(_,i)=>1n<<BigInt(i));
const lm=new Map;
for(let i=0;i<40;i++)for(let j=0;j<i;j++){let p=new Set([i,j,...[1,2].map(a=>norm(pp[i].map((x,k)=>(x+a*pp[j][k])%3)))]);const b=[...p].reduce((s,k)=>s|bits[k],0n);lm.set(b,[...p]);}
const lines=[...lm.keys()], vl=[...lm.values()];
const skew=[], inter=[];for(let i=0;i<130;i++){let s=0n,t=0n;for(let j=0;j<130;j++)if((lines[i]&lines[j])===0n)s|=bits[j];else if(i!==j)t|=bits[j];skew.push(s);inter.push(t);}
const extract=b=>{const r=[];while(b){const x=b&-b;r.push(bits.indexOf(x));b^=x;}return r;};
const quad=new Set;
for(let i=0;i<130;i++)for(let j=0;j<i;j++)if(skew[i]&bits[j])for(let k=0;k<j;k++)if(skew[i]&skew[j]&bits[k]){let rr=inter[i]&inter[j]&inter[k];let s=(1n<<130n)-1n;for(const l of extract(rr))s&=inter[l];quad.add(rr|s);}
const qs=[...quad];
const rowA=pp.map((_,i)=>lines.reduce((a,l,j)=>l&bits[i]?a|bits[j]:a,0n));
const rowP=pp.map(w=>vl.reduce((a,p,j)=>p.every(i=>w.reduce((r,x,k)=>r+x*pp[i][k],0)%3===0)?a|bits[j]:a,0n));
const eliminate=xs=>{const p=new Map;for(let x of xs)while(x){let k=x&-x;if(p.has(k))x^=p.get(k);else{p.set(k,x);break;}}return p;}
const rad=eliminate([...rowA.slice(1).map(x=>x^rowA[0]),...rowP.slice(1).map(x=>x^rowP[0])]);
const red=x=>{for(let i=0;i<130;i++)if(x&bits[i])x^=rad.get(bits[i])||0n;return x;};
const labels=qs.map(red);
const filter=(b)=>{b^=b>>128n;b^=b>>64n;b^=b>>32n;b^=b>>16n;b^=b>>8n;b^=b>>4n;b^=b>>2n;b^=b>>1n;return Number(b&1n);};
const found=new Uint8Array(qs.length);const queue=[0];found[0]=1;
let triangle=null, d=0;
while(d<queue.length){const i=queue[d++];for(let j=1;j<qs.length;j++)if(!found[j]&&filter(qs[i]&qs[j])){found[j]=1;queue.push(j);}}
const nb=qs.map((q,i)=>filter(q&qs[0])?i:-1).filter(i=>i>=0);
for(let i of nb){const j=nb.find(j=>filter(qs[i]&qs[j]));if(j!==undefined){triangle=[qs[0],qs[i],qs[j]].map(extract);break;}}
const coeff=new Map;let inconsistent=null;
for(let i=0;i<labels.length;i++){let v=labels[i],c=1, witness=new Set([i]);while(v){const b=v&-v;if(!coeff.has(b)){coeff.set(b,[v,c,witness]);break;}const [w,d,h]=coeff.get(b);v^=w;c^=d;for(let j of h)if(witness.has(j))witness.delete(j);else witness.add(j);}
if(!v&&c&&!inconsistent)inconsistent=[...witness].map(i=>extract(qs[i]));}

const assert = (ok, why) => { if (!ok) throw new Error(why); };
const rows=[...rowA,...rowP];
assert(lines.length===130 && qs.length===10530, 'size');
assert(eliminate(rows).size===40 && rad.size===38, 'incidence ranks');
assert(rows.every((r,i)=>rows.every((s,j)=>filter(r&s)===Number((i<40)===(j<40)))), 'incidence Gram');
assert(qs.every(q=>extract(q).length===8 && rows.every(r=>!filter(q&r))), 'quadric supports');
assert(coeff.size===52 && new Set(labels).size===10530 && !labels.includes(0n), 'logical labels');
assert(queue.length===10530 && triangle!==null, 'connected and non-bipartite');
assert(inconsistent?.length===27, 'odd linear dependency');
console.log(JSON.stringify({lines:lines.length,quadrics:qs.length,rankRad:rad.size,rankLabels:coeff.size,distinct:new Set(labels).size,connected:queue.length,triangle,oddDependencyLength:inconsistent.length}));

const m=qs.length;
const raw = i => i<m ? qs[i] : qs[i-m]<<130n;
const center = i => i<m ? labels[i] : labels[i-m]<<130n;
const pair = (a,b) => filter((a>>130n)&b)^filter((b>>130n)&a);
const B = [], e = new Map();
function insert(i) {
  let x=center(i), c=1n<<BigInt(B.length);
  while(x) {
    const k=x&-x;
    if (e.has(k)) {
      const [v,d]=e.get(k);
      x^=v;c^=d;
    } else {
      e.set(k,[x,c]); B.push(i); return true;
    }
  }
  return false;
}
assert(insert(0),'claw center');
for (const i of nb) { insert(i+m); if(B.length===4) break; }
assert(B.length===4 && B.slice(1).every(i=>pair(raw(0),raw(i))===1),'claw');
const selected=new Set(B);
for(let h=0;h<B.length;h++){
  const s=raw(B[h]);
  for(let i=0;i<2*m && B.length<104;i++) {
    if(!selected.has(i) && pair(s,raw(i)) && insert(i)) selected.add(i);
  }
}
assert(B.length===104,'connected basis');
function qValue(i) {
  let x=center(i), combo=0n;
  while(x) { const [w,d]=e.get(x&-x);x^=w;combo^=d; }
  let u=0n,q=0;
  for(let j=0;j<104;j++) if(combo&(1n<<BigInt(j))){
    const w=raw(B[j]);q^=1^pair(u,w);u^=w;
  }
  return q;
}
let breaker=-1;
for(let i=0;i<2*m;i++)if(qValue(i)===0){breaker=i;break;}
assert(breaker>=0&&!selected.has(breaker),'refinement breaker');
const record=i=>[i<m?'X':'Z',extract(qs[i%m])];
console.log(JSON.stringify({basisSize:B.length,minAxes:B.length+1,claw:B.slice(0,4).map(record),breaker:record(breaker),allAxes:[...B,breaker].map(record)}));

