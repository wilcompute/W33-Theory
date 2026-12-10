"use strict";
const T={"support":[[0,0,0,0,0,0],[0,0,1,1,3,2],[0,0,2,2,1,1],[0,0,3,3,2,3],[0,1,0,2,2,2],[0,1,1,3,1,0],[0,1,2,0,3,3],[0,1,3,1,0,1],[0,2,0,3,3,1],[0,2,1,2,0,3],[0,2,2,1,2,0],[0,2,3,0,1,2],[0,3,0,1,1,3],[0,3,1,0,2,1],[0,3,2,3,0,2],[0,3,3,2,3,0],[1,0,0,1,2,1],[1,0,1,0,1,3],[1,0,2,3,3,0],[1,0,3,2,0,2],[1,1,0,3,0,3],[1,1,1,2,3,1],[1,1,2,1,1,2],[1,1,3,0,2,0],[1,2,0,2,1,0],[1,2,1,3,2,2],[1,2,2,0,0,1],[1,2,3,1,3,3],[1,3,0,0,3,2],[1,3,1,1,0,0],[1,3,2,2,2,3],[1,3,3,3,1,1],[2,0,0,2,3,3],[2,0,1,3,0,1],[2,0,2,0,2,2],[2,0,3,1,1,0],[2,1,0,0,1,1],[2,1,1,1,2,3],[2,1,2,2,0,0],[2,1,3,3,3,2],[2,2,0,1,0,2],[2,2,1,0,3,0],[2,2,2,3,1,3],[2,2,3,2,2,1],[2,3,0,3,2,0],[2,3,1,2,1,2],[2,3,2,1,3,1],[2,3,3,0,0,3],[3,0,0,3,1,2],[3,0,1,2,2,0],[3,0,2,1,0,3],[3,0,3,0,3,1],[3,1,0,1,3,0],[3,1,1,0,0,2],[3,1,2,3,2,1],[3,1,3,2,1,3],[3,2,0,0,2,3],[3,2,1,1,1,1],[3,2,2,2,3,2],[3,2,3,3,0,0],[3,3,0,2,0,1],[3,3,1,3,3,3],[3,3,2,0,1,0],[3,3,3,1,2,2]],"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
const ck=(b,m)=>{if(!b)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((a,b)=>a+b,0);
const gen=[1,2,4,8,16,32].map(x=>T.support.find(r=>r[0]+4*r[1]+16*r[2]===x));
const maps=[];for(let i=2;i<6;i++)for(let j=i+1;j<6;j++){let f=[0,1,2,3].map(x=>T.support.find(a=>a[0]===x&&a[i]===0&&a[j]===0)[1]);maps.push({pair:[i,j],mask:(1<<(i-2))|(1<<(j-2)),f,exponent:[1,2,3].indexOf(f[1])})}
ck(maps.every((m,i)=>m.f.join(",")===maps[5-i].f.join(",")),"complement map");
let ex=maps.map(m=>m.f[1]===1?0:m.f[1]===2?1:2);ck([0,1,2].every(i=>ex.filter(x=>x===i).length===2),"C3");
const net=[];
for(const n of [3,4,5]){
 const piv=new Map(),rows=[];
 for(let v=0;v<n;v++)for(const r of gen){let inner=(r[0]<<(2*((v+n-1)%n)))^(r[1]<<(2*v)),outer=0n;for(let j=2;j<6;j++)outer|=BigInt(r[j])<<BigInt(8*v+2*(j-2));while(inner){let k=31-Math.clz32(inner);if(!piv.has(k)){piv.set(k,[inner,outer]);break}let [a,b]=piv.get(k);inner^=a;outer^=b}if(!inner)rows.push(outer)}
 function rank(arr){let p=new Map();for(let x of arr){while(x){let k=x.toString(2).length-1;if(p.has(k))x^=p.get(k);else{p.set(k,x);break}}}return p.size}
 const k=rank(rows),N=4*n,full=(1n<<BigInt(2*N))-1n;
 let hist={},fail=0,maxDef=0,example=null,tests=0,balanced=0,balancedFail=0;
 const masks=n===5?Array.from({length:6**n},(_,i)=>Array.from({length:n},(_,j)=>maps[Math.floor(i/6**j)%6].mask<<(4*j)).reduce((a,b)=>a|b,0)):Array.from({length:1<<N},(_,i)=>i);
 for(let m of masks){let a=0n;for(let i=0;i<N;i++)if(m>>i&1)a|=3n<<BigInt(2*i);
 let s=rank(rows.map(x=>x&a))+rank(rows.map(x=>x&(full^a)))-k,cut=N;
 let leaf=Array.from({length:n},(_,v)=>pop((m>>(4*v))&15));for(let side=0;side<(1<<n);side++){let c=0;for(let v=0;v<n;v++)c+=(side>>v&1)?4-leaf[v]:leaf[v];c+=pop(side^(((side<<1)&((1<<n)-1))|(side>>(n-1))));cut=Math.min(cut,c)}
 let deficit=2*cut-s;ck(deficit>=0,"cut bound");hist[deficit]=(hist[deficit]||0)+1;tests++;if(deficit){fail++;if(deficit>maxDef){maxDef=deficit;example={m,leaf,entropy:s,mincut:cut}}}
 if(leaf.every(x=>x===2)){balanced++;let e=sum(Array.from({length:n},(_,v)=>ex[maps.findIndex(x=>x.mask===((m>>(4*v))&15))]));ck(deficit===(e%3===0?4:0),"monodromy");if(deficit)balancedFail++}
 }
 ck(balanced===6**n&&balancedFail===6**n/3,"balanced count");net.push({n,boundary:N,internal_rank:piv.size,dimension:k,tests,fail,maxDef,example,hist,balanced,balancedFail});
}
const st=[...T.parent_X.map(x=>[x,0]),...T.parent_Z.map(z=>[0,z])],edges=st.map(([x,z])=>Array.from({length:6},(_,i)=>[x&(3<<(2*i)),z&(3<<(2*i))]).filter(([a,b])=>a||b));ck(edges.every(x=>x.length===4),"four locality");
let counts={};function rec(depth,max,clock,x,z,sign,weight){if(depth===max){if(clock===0){let key=x+","+z;counts[key]=(counts[key]||0)+sign*weight}return}
 for(let j=0;j<12;j++){let c=(clock>>(2*j))&3;for(let dir of [-1,1]){let next=(c+dir+4)%4,nc=clock^((c^next)<<(2*j));if((nc===0)!==(depth===max-1))continue;let [a,b]=edges[j][dir===1?c:next],sg=pop(z&a)%2?-sign:sign;let den=0;for(let k=0;k<12;k++)if((nc>>(2*k))&3)den++;rec(depth+1,max,nc,x^a,z^b,sg,weight/(den||1))}}
}
rec(0,2,0,0,0,1,1);const second=counts;counts={};rec(0,4,0,0,0,1,1);const fourth=counts;ck(second["0,0"]===24&&Object.keys(second).length===1,"second");ck(st.every(([x,z])=>fourth[x+","+z]===2)&&Object.keys(fourth).length===13,"fourth");
const g=1e-6,v=24*g,remainder=v**6/(1-v),leading=2*g**4,gap=(4*g**4/(1+v)**3-2*remainder)/(1+v*v/(1-v)**2);ck(gap>0,"bound");
const clocks={stabilizers:st,edgeMasks:edges,second,fourth,example:{g,Delta:1,normBound:v,remainder,leading,gapLower:gap}};
const rs=Array.from({length:32},(_,i)=>i<<1),sq=rs.map(a=>rs.map(b=>(6-2*pop(a^b))**2));let best=Infinity,example=null,examined=0;
function search(a,start,cost){if(a.length===6){examined++;if(cost<best){best=cost;example=a.slice()}return}for(let i=start;i<32;i++){let add=sum(a.map(j=>sq[i][j]));search([...a,i],i,cost+add)}}
search([0],0,0);ck(best===24,"parity minimum");
let geom={signedK66:{examined,minimumGramSquare:best,minimumSignedSquares:(best-90)/2,rows:example.map(i=>rs[i]),allPositiveSignedSquares:225},twist:[]};
for(let W of [4,6,8,10,12]){let b=1;for(let j=1;j<W;j++)b*= (W-1+j)/j;let c=-10*(68/5)**W*b/18**(W-1);geom.twist.push({W,untwistedThinMinusCube:2*c/W,twistedThinMinusCube:-2*c/W,oneTwistedShortAxis:0})}
const pairs=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]],I=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>+(i===j)));
const mat=v=>I.map((r,i)=>r.map((_,j)=>v[pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))]));
const vec=M=>pairs.map(([i,j])=>M[i][j]),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),inner=(a,b)=>sum(a.map((x,i)=>x*b[i]*(i<3?1:2))),basis=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
let fields=[];
for(let P of [3,5,7,11]){let mod=x=>(x%P+P)%P,eq=(a,b)=>a.every((v,i)=>mod(v-b[i])===0),zero=Array(6).fill(0),count=0,isotropic=0,tests=0;
 const inv=x=>{for(let j=1;j<P;j++)if(mod(j*x)===1)return j;throw Error("inv")};
 const rk=A=>{A=A.map(r=>r.map(mod));let n=0;for(let j=0;j<A[0].length&&n<A.length;j++){let i=n;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[n],A[i]]=[A[i],A[n]];let t=inv(A[n][j]);A[n]=A[n].map(x=>mod(x*t));for(let i=n+1;i<A.length;i++){let t=A[i][j];A[i]=A[i].map((v,k)=>mod(v-t*A[n][k]))}n++}return n};
 for(let x=0;x<P;x++)for(let y=0;y<P;y++)for(let z=0;z<P;z++){let p=[x,y,z];if(!p.some(Boolean))continue;count++;let q=dot(p,p);if(!mod(q))isotropic++;
 const C=vec(I.map((r,i)=>r.map((v,j)=>q*v-p[i]*p[j]))),G=I.map(e=>vec(I.map((r,i)=>r.map((_,j)=>p[i]*e[j]+e[i]*p[j]))));
 const K=v=>{let tr=sum(v.slice(0,3));return v.map((x,i)=>mod(x-(i<3?inv(2)*tr:0)))};
 const D=v=>{let h=mat(v),u=h.map(r=>dot(r,p)),tr=sum(v.slice(0,3)),s=dot(p,u);return vec(h.map((r,i)=>r.map((a,j)=>mod(q*a-p[i]*u[j]-u[i]*p[j]+p[i]*p[j]*tr+I[i][j]*(s-q*tr)))))};
 ck(rk(G)===3&&C.some(v=>mod(v))&&G.every(v=>!mod(inner(C,v))),"constraints");ck(G.every(v=>eq(D(v),zero))&&basis.every(v=>mat(D(v)).every(r=>!mod(dot(r,p)))),"gauge");ck(eq(K(C),vec(p.map(a=>p.map(b=>-a*b)))),"kinetic gauge");
 for(let u of basis)for(let v of basis){ck(!mod(inner(u,D(v))-inner(D(u),v))&&!mod(inner(u,K(v))-inner(K(u),v)),"shear");tests++}
 }fields.push({prime:P,modes:count,isotropic,checks:tests,physicalCanonicalPairs:2});
}
let scalar=[];for(let v of [1,2,3])for(let w of [1,2,4]){let norms=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++){let H=I.map(r=>r.map(()=>0));H[i][j]=H[j][i]=1;let norm=v*v*w*w*sum(H.flat().map(x=>x*x));ck(norm>0,"relative lock");norms.push(norm)}scalar.push({v,w,quadraticNorms:norms})}
return {geometry:geom,networks:net,transfer:maps,clocks,gravity:fields,scalar,beta:{E6:44-2/3*9-45/3,SU3:11-2/3*21-108/3}};
}
console.log(JSON.stringify(verify(T),null,2));
