const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},key=x=>x.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]));
function inv(a){let n=a.length,b=a.map((r,i)=>[...r,...I(n).map(j=>+(i===j))]);for(let i=0;i<n;i++){let k=b.findIndex((r,j)=>j>=i&&Math.abs(r[i])>1e-10);ok(k>=0,"inv");[b[i],b[k]]=[b[k],b[i]];let d=b[i][i];b[i]=b[i].map(x=>x/d);for(let j=0;j<n;j++)if(j!==i){let d=b[j][i];b[j]=b[j].map((x,k)=>x-d*b[i][k])}}return b.map(r=>r.slice(n))}
function eig(a){a=a.map(r=>r.slice());let n=a.length;for(let l=0;l<100*n*n;l++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>m){m=Math.abs(a[i][j]);p=i;q=j}if(m<1e-11)return a.map((r,i)=>r[i]).sort((a,b)=>a-b);let t=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(t),s=Math.sin(t),u=a[p][p],v=a[q][q],w=a[p][q];a[p][p]=c*c*u+s*s*v-2*c*s*w;a[q][q]=s*s*u+c*c*v+2*c*s*w;a[p][q]=a[q][p]=0;for(let k=0;k<n;k++)if(k!==p&&k!==q){u=a[k][p];v=a[k][q];a[k][p]=a[p][k]=c*u-s*v;a[k][q]=a[q][k]=s*u+c*v}}throw Error("eig")}
let W=C.weights,S=C.simple_roots,B=inv(I(8).map(i=>S.map(r=>r[i]))),cart=S.map(a=>S.map(b=>dot(a,b)/4)),idx=new Map(W.map((w,i)=>[key(w),i]));
function eps(a,b){let x=B.map(r=>Math.round(dot(r,a))),y=B.map(r=>Math.round(dot(r,b))),z=0;for(let i=0;i<8;i++){z+=x[i]*y[i];for(let j=0;j<i;j++)z+=x[i]*y[j]*cart[i][j]}return z%2===0?1:-1}
const roots=new Map;for(let a of W)for(let b of W){let r=sub(a,b);if(dot(r,r)===8)roots.set(key(r),r)}ok(roots.size===72,"roots");
let G=[],zero=()=>I(27).map(()=>I(27).map(()=>0));for(let r of roots.values())if(r.find(Boolean)>0){let A=zero();for(let j=0;j<27;j++){let i=idx.get(key(add(r,W[j])));if(i!==undefined)A[i][j]=eps(r,W[j])}ok(sum(A.flat().map(x=>x*x))===6,"norm");G.push({re:A.map((row,i)=>row.map((x,j)=>(x+A[j][i])/Math.sqrt(2))),im:zero()},{re:zero(),im:A.map((row,i)=>row.map((x,j)=>(x-A[j][i])/Math.sqrt(2)))})}
for(let j=0;j<6;j++){let d=W.map(w=>j<5?w[j]/2:sum(w.slice(5))/(2*Math.sqrt(3)));ok(Math.abs(dot(d,d)-6)<1e-12,"Cartan norm");G.push({re:zero().map((r,i)=>r.map((x,k)=>i===k?d[i]:0)),im:zero()})}
function hess(x){let H=zero();for(let {t,sign} of C.triples)for(let i=0;i<3;i++){let j=t[(i+1)%3],k=t[(i+2)%3];H[j][k]+=sign*x[t[i]];H[k][j]+=sign*x[t[i]]}return H}
let t=C.triples[0],v1=I(27).map(i=>+(i===t.t[0])),v3=I(27).map(i=>t.t.includes(i)?(i===t.t[0]?t.sign:1)/Math.sqrt(3):0);
function hist(a){let h={};for(let x of a){let k=(Math.abs(x)<1e-9?0:x).toFixed(8);h[k]=(h[k]||0)+1}return h}
function gauge(x){let V=G.map(a=>[...a.re.map(r=>dot(r,x)),...a.im.map(r=>dot(r,x))]); // nonzero spectrum via 54x54 Gram of tangents
let A=I(54).map(i=>I(54).map(j=>sum(V.map(v=>v[i]*v[j])))),e=eig(A).filter(v=>v>1e-8);return [...Array(78-e.length).fill(0),...e]}
let g1=gauge(v1),g3=gauge(v3),f1=eig(hess(v1)).map(x=>x*x),f3=eig(hess(v3)).map(x=>x*x);ok(g1.filter(x=>x>0).length===33&&g3.filter(x=>x>0).length===26,"gauge rank");
let scans=[];for(let b of [1.2,1.5,Math.sqrt(3),1.9,2]){let s1=[...Array(33).fill(0),...Array(10).fill(2-b),...Array(10).fill(2+b)],s3=[...Array(26).fill(0),...Array(26).fill(2*b/Math.sqrt(3)-4/3),Math.sqrt(3)*b];let tree=1/3-b/(3*Math.sqrt(3));
let loops=[];for(let g of [.2,.5,1])for(let y of [.2,.5,1]){function cw(a,c){return sum(a.filter(m=>m>1e-12).map(m=>m*m*(Math.log(m)-c)))/(64*Math.PI**2)}let a=cw(s1,1.5)+3*cw(g1.map(x=>g*g*x),5/6)-2*cw(f1.map(x=>y*y*x),1.5),d=cw(s3,1.5)+3*cw(g3.map(x=>g*g*x),5/6)-2*cw(f3.map(x=>y*y*x),1.5);loops.push({g,y,scalar1:cw(s1,1.5),scalar3:cw(s3,1.5),loop_difference:d-a,total_difference:tree+d-a})}scans.push({b,tree_difference:tree,scalar1:hist(s1),scalar3:hist(s3),loops})}
let D=[];function choose(n,k){let a=1;for(let j=1;j<=k;j++)a=a*(n-j+1)/j;return a}for(let n=4;n<=16;n++){let x=sum(I(n-3).map(i=>choose(n,i+2)/(n-i-2)))+n/(n-1)+1/n;D.push({n,dim:n-2,shift:-x,registers:2**n-n-1,per_register:-x/(2**n-n-1)})}
return {gauge_gram_rank1:hist(g1),gauge_gram_rank3:hist(g3),fermion_hessian_squared_rank1:hist(f1),fermion_hessian_squared_rank3:hist(f3),scans,dimension_cutoff:D}
}
console.log(JSON.stringify(run(C),null,2));
