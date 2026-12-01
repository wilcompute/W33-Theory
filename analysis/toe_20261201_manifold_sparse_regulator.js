function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),bits=x=>{let n=0;while(x){x&=x-1;n++}return n},ok=(x,m)=>{if(!x)throw Error(m)},choose=(n,k)=>{let r=1;for(let j=1;j<=k;j++)r=r*(n-j+1)/j;return r};
const n=6,N=63,faces=I(N).map(i=>i+1),sub=(a,b)=>(a&b)===a;
function closure(fac){let s=new Set;for(let f of fac)for(let g=f;g;g=(g-1)&f)s.add(g);return [...s]}
function connected(fs,vertices){if(!vertices.length)return true;let seen=new Set([vertices[0]]),q=[vertices[0]];for(let v of q)for(let w of vertices)if(v!==w&&fs.includes(v|w)&&!seen.has(w)){seen.add(w);q.push(w)}return seen.size===vertices.length}
function rank2(cols){let p=new Map;for(let x of cols){while(x){let i=x.toString(2).length-1;if(p.has(i))x^=p.get(i);else{p.set(i,x);break}}}return p.size}
function betti(fs,d){let f=I(d+1).map(i=>fs.filter(x=>bits(x)===i+1)),r=[0];for(let i=1;i<=d;i++)r.push(rank2(f[i].map(x=>f[i-1].reduce((v,y,j)=>sub(y,x)?v|(1n<<BigInt(j)):v,0n))));r.push(0);return f.map((x,i)=>x.length-r[i]-r[i+1])}
function sphere(fs,d){if(d===0)return fs.length===2&&fs.every(x=>bits(x)===1);let vertices=fs.filter(x=>bits(x)===1),fac=fs.filter(x=>!fs.some(y=>x!==y&&sub(x,y)));if(!fac.every(x=>bits(x)===d+1)||!connected(fs,vertices))return false;if(!betti(fs,d).every((v,i)=>v===(i===0||i===d?1:0)))return false;return vertices.every(v=>sphere(fs.filter(x=>!(x&v)&&fs.includes(x|v)),d-1))}
let census={};for(let d=1;d<=4;d++){let fac=faces.filter(x=>bits(x)===d+1),ridge=faces.filter(x=>bits(x)===d),inc=fac.map(f=>ridge.map((g,i)=>sub(g,f)?i:-1).filter(i=>i>=0)),out={pure:0,local_manifold:0,homology:{},orientable:0};for(let m=1;m<2**fac.length;m++){let deg=new Uint8Array(ridge.length),v=0,pass=true,a=[];for(let i=0;i<fac.length;i++)if(m&(1<<i)){v|=fac[i];a.push(fac[i]);for(let j of inc[i])if(++deg[j]>2){pass=false;break}if(!pass)break}if(!pass||v!==N||deg.some(x=>x===1))continue;let fs=closure(a),verts=fs.filter(x=>bits(x)===1);if(!connected(fs,verts))continue;out.pure++;let h=betti(fs,d).join(",");out.homology[h]=(out.homology[h]||0)+1;let local=verts.every(v=>sphere(fs.filter(x=>!(x&v)&&fs.includes(x|v)),d-1));if(local)out.local_manifold++;
// signed top orientation across ridges
let sgn=new Map,orient=true;for(let f of a)if(!sgn.has(f)){sgn.set(f,1);let q=[f];for(let f of q)for(let j=0;j<n;j++)if(f&(1<<j)){let r=f^(1<<j),g=a.find(x=>x!==f&&sub(r,x)),k=I(n).find(k=>(g^r)===(1<<k)),s=-sgn.get(f)*(-1)**(bits(f&((1<<j)-1))+bits(g&((1<<k)-1)));if(!sgn.has(g)){sgn.set(g,s);q.push(g)}else if(sgn.get(g)!==s)orient=false}}if(orient)out.orientable++}
census[d]=out}
const mixed=closure([3,6,5,25,41,49,56]),link=mixed.filter(x=>!(x&1)&&mixed.includes(x|1));ok(!connected(link,link.filter(x=>bits(x)===1)),"mixed singular");
let tori=[];for(let d=1;d<=6;d++){let rates=sum(I(d-1).map(i=>choose(d,i+1)/(2*(d-i-1))))+1/(2*d),count=2**d-1;let heat=[];for(let L of [16,32,64,128])for(let t of [1,4,16,64]){let p=0,dp=0;for(let k=0;k<L;k++){let l=4*Math.sin(Math.PI*k/L)**2,w=Math.exp(-l*t);p+=w/L;dp-=l*w/L}heat.push({L,t,return_probability:p**d,spectral_dimension:-2*d*t*dp/p})}tori.push({d,nonvertex_cells_per_vertex:count,shift_per_vertex:-rates,shift_per_vertex_fixed_total_squared_rate:-rates/count,heat})}
return {census,mixed_vertex_link:{faces:link,connected:false},tori}
}
console.log(JSON.stringify(run(),null,2));
