function geometry(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)},comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),bits=x=>{let n=0;while(x){x&=x-1;n++}return n};
const T=comb(I(6),3),E=comb(I(6),2),te=T.map(t=>E.map((e,i)=>e.every(v=>t.includes(v))?i:-1).filter(i=>i>=0));
function energy(m){let c=Array(15).fill(0),n=bits(m);for(let i=0;i<20;i++)if(m&(1<<i))for(const j of te[i])c[j]++;return (n-8)**2+c.filter(x=>x!==0&&x!==2).length}
let hist={},valid=[];for(const s of comb(I(20),8)){let m=sum(s.map(i=>1<<i));if(energy(m))continue;let deg=I(6).map(v=>new Set(s.filter(i=>T[i].includes(v)).flatMap(i=>T[i]).filter(x=>x!==v)).size);let d=0;for(let i=0;i<20;i++)for(let j=i+1;j<20;j++)d+=4/(16*energy(m^(1<<i)^(1<<j)));let E4=25/4-d,k=deg.every(x=>x===4)?"oct":"other";(hist[k]??=[]).push(E4);valid.push({m,k})}
let diagonal=Object.fromEntries(Object.entries(hist).map(([k,v])=>[k,{count:v.length,min:Math.min(...v),max:Math.max(...v),relative:v[0]}]));ok(Object.values(diagonal).every(v=>v.max-v.min<1e-10),"orbit diagonal");
let diff=diagonal.other.min-diagonal.oct.min,gamma=5/16,h=diff-4*gamma,prob=.5*(1+h/Math.sqrt(h*h+48*gamma*gamma));
// Enumerate all downward-closed complexes on five labels, including empty vertex sets; nonempty faces in ascending cardinality.
const faces=I(31).map(i=>i+1).sort((a,b)=>bits(a)-bits(b)||a-b),complexes=[];function rec(i,s){if(i===faces.length){complexes.push(s);return}let f=faces[i];rec(i+1,s);let allowed=true;for(let j=0;j<5;j++)if(f&(1<<j)){let q=f^(1<<j);if(q&&!(s&(1n<<BigInt(q))))allowed=false}if(allowed)rec(i+1,s|(1n<<BigInt(f)))}rec(0,0n);ok(complexes.length===7580,"Dedekind");
let census={},good=[];for(let s of complexes){const has=f=>!!(s&(1n<<BigInt(f)));if(!I(5).every(i=>has(1<<i)))continue;let fs=faces.filter(has),max=fs.filter(f=>!fs.some(g=>g!==f&&(g&f)===f));let dims=[...new Set(max.map(f=>bits(f)-1))].sort();let connected=new Set([0]),q=[0];for(const v of q)for(let j=0;j<5;j++)if(j!==v&&has((1<<v)|(1<<j))&&!connected.has(j)){connected.add(j);q.push(j)}if(connected.size!==5)continue;
let closed=max.every(f=>bits(f)>=2&&I(5).filter(i=>f&(1<<i)).every(i=>{let g=f^(1<<i);return max.filter(h=>bits(h)===bits(f)&&(h&g)===g).length===2}));let k=dims.join(",");(census[k]??={connected:0,closed:0});census[k].connected++;if(closed){census[k].closed++;good.push({s,dim:k,facets:max.length,chi:sum(fs.map(f=>(-1)**(bits(f)-1)))})}}
let transitions={};for(let i=0;i<good.length;i++)for(let j=i+1;j<good.length;j++){let a=good[i],b=good[j];if(a.dim===b.dim)continue;let x=a.s^b.s,n=0;while(x){x&=x-1n;n++}let k=[a.dim,b.dim].sort().join("|");if(!transitions[k]||transitions[k].min>n)transitions[k]={min:n,count:1};else if(transitions[k].min===n)transitions[k].count++}
let types={};for(const a of good){let k=a.dim+";chi="+a.chi+";facets="+a.facets;types[k]=(types[k]||0)+1}
return {fourth_order:{diagonal,difference:diff,flip:gamma,oct_probability_without_supplied_regularizer:prob},dimension:{complexes:complexes.length,census,closed_types:types,transition_minimum:transitions}}
}
console.log(JSON.stringify(geometry(),null,2));
