function localTensor(){
const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let out=[];for(let [p,L] of [[3,2],[3,3],[3,4],[3,5],[5,2],[5,3],[5,4],[5,5]]){let V=L**3,mod=x=>(x%p+p)%p,idx=(x,y,z)=>((x+L)%L)+L*((y+L)%L)+L*L*((z+L)%L),sh=(i,d,k)=>{let a=[i%L,Math.floor(i/L)%L,Math.floor(i/L**2)];a[d]+=k;return idx(...a)},D=(a,d)=>a.map((x,i)=>mod(a[sh(i,d,1)]-x)),add=(a,b,k=1)=>a.map((x,i)=>mod(x+k*b[i])),zero=()=>R(V).map(()=>0),basis=i=>R(V).map(j=>+(j===i)),pairs=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]],lap=a=>[0,1,2].reduce((s,d)=>add(s,D(D(a,d),d)),zero()),C=h=>pairs.reduce((s,[i,j],a)=>add(s,i===j?add(D(D(h[a],i),i),lap(h[a]),-1):D(D(h[a],i),j),i===j?1:2),zero()),G=xi=>pairs.map(([i,j])=>add(D(xi[j],i),D(xi[i],j)));
let ccols=R(6*V).map(k=>C(R(6).map(a=>a===Math.floor(k/V)?basis(k%V):zero()))),gcols=R(3*V).map(k=>G(R(3).map(a=>a===Math.floor(k/V)?basis(k%V):zero())).flat()),rank=(cols,n)=>{let piv=new Map();for(let v of cols){let a=Uint8Array.from(v);for(let i=0;i<n;i++)if(a[i]){let b=piv.get(i);if(!b){let z=R(p).find(x=>mod(x*a[i])===1);for(let j=i;j<n;j++)a[j]=mod(a[j]*z);piv.set(i,a);break}let z=a[i];for(let j=i;j<n;j++)a[j]=mod(a[j]-z*b[j])}}return piv.size};let cg=0;for(let g of gcols)cg+=C(R(6).map(a=>g.slice(a*V,(a+1)*V))).filter(Boolean).length;assert(cg===0);
let rc=rank(ccols,V),rg=rank(gcols,6*V);
// finite-difference polynomial TT shift from 2 P A P - P tr(P A), P=lap I-DD^T; trace zero.
let P=(a,i,j)=>add(i===j?lap(a):zero(),D(D(a,i),j),-1),tt=[];
for(let [a,b] of pairs){let f=basis(0),h=pairs.map(([i,j])=>{let z=P(P(f,i,a),b,j);if(a!==b)z=add(z,P(P(f,i,b),a,j));let tr=P(f,a,b);if(a!==b)tr=add(tr,tr);return add(add(z,z),P(tr,i,j),-1)});assert(C(h).every(x=>!x));let tr=add(add(h[0],h[1]),h[2]);assert(tr.every(x=>!x));tt.push(h.flat().filter(Boolean).length)}
// Gauge shift combined (h,phi)->(h+Gxi,phi+xi), H=h-Gphi invariant; matter X translations commute with constraints.
out.push({p,L,V,rankC:rc,rankG:rg,k:6*V-rc-rg,expected:2*V+4,cg,ttSupport:tt,withMatterK:9*V-rc-3*V})}
return out}
console.log(JSON.stringify(localTensor(),null,2));
