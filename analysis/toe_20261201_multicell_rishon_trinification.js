function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),key=a=>a.join(","),ok=(v,m)=>{if(!v)throw Error(m)};
const V=6,E=[[0,1],[1,2],[3,4],[4,5],[0,3],[1,4],[2,5]],faces=[[0,5,2,4],[1,6,3,5]],dirs=[[1,1,-1,-1],[1,1,-1,-1]];
function model(R,M){
let S=[];function rec(x){if(x.length===E.length){let m=I(V).map(v=>3-sum(E.map(([a,b],i)=>v===a?x[i]:v===b?R[i]-x[i]:0)));if(m.every(y=>y===0||y===1)&&sum(m)===M)S.push({x,m});return}for(let i=0;i<=R[x.length];i++)rec([...x,i])}rec([]);let N=S.length,idx=new Map(S.map((s,i)=>[key(s.x),i])),zero=()=>I(N).map(()=>I(N).map(()=>0)),P=faces.map(zero),B=zero(),el=S.map(s=>sum(s.x.map((x,i)=>(x===0||x===3?0:4/3)+(R[i]-x===0||R[i]-x===3?0:4/3))));
function occ(s,e,v){return E[e][0]===v?s.x[e]:R[e]-s.x[e]}
for(let i=0;i<N;i++){let s=S[i];for(let f=0;f<2;f++){let y=s.x.slice();faces[f].forEach((e,k)=>y[e]+=dirs[f][k]);let j=idx.get(key(y));if(j===undefined)continue;let amp=1;for(let v=0;v<V;v++){let a=faces[f].filter(e=>E[e].includes(v));if(!a.length)continue;let vals=a.map(e=>occ(S[j],e,v)-occ(s,e,v));ok(vals[0]+vals[1]===0,"plaquette Gauss");let q=vals[0]>0?0:1,r=1-q;amp*=Math.sqrt(occ(s,a[r],v)*(occ(s,a[q],v)+1))}P[f][i][j]=P[f][j][i]=amp}
for(let e=0;e<E.length;e++){let [v,w]=E[e];if(s.m[v]!==1||s.m[w]!==0)continue;let y=s.x.slice();y[e]++;let j=idx.get(key(y));if(j!==undefined)B[i][j]=B[j][i]=Math.sqrt((s.x[e]+1)*(R[e]-s.x[e]))}}
let comm=Math.sqrt(sum(I(N).flatMap(i=>I(N).map(j=>sum(I(N).map(k=>P[0][i][k]*P[1][k][j]-P[1][i][k]*P[0][k][j]))**2))));
let rows=[];for(let u of [.1,1,4])for(let J of [.1,1]){let H=P[0].map((r,i)=>r.map((v,j)=>(i===j?u*el[i]:0)-v-P[1][i][j]-J*B[i][j]/12)),shift=Math.max(...H.map((r,i)=>r[i]+sum(r.map((x,j)=>i===j?0:Math.abs(x)))))+1,x=I(N).map(()=>1/Math.sqrt(N)),e=0,res=0;for(let k=0;k<50000;k++){let y=H.map(r=>dot(r,x));e=dot(x,y);res=Math.sqrt(sum(y.map((v,i)=>(v-e*x[i])**2)));if(res<1e-10)break;y=y.map((v,i)=>shift*x[i]-v);let n=Math.sqrt(dot(y,y));x=y.map(v=>v/n)}ok(res<1e-8,"ground "+res);let expectation=A=>dot(x,A.map(r=>dot(r,x)));rows.push({u,J,E:e,res,plaquette:P.map(expectation),hopping:expectation(B),connected_plaquette:dot(P[0].map(r=>dot(r,x)),P[1].map(r=>dot(r,x)))-expectation(P[0])*expectation(P[1]),matter:I(V).map(v=>sum(S.map((s,i)=>s.m[v]*x[i]**2)))})}
return {R,M,N,commutator_frobenius:comm,rows}
}
const pure=model([3,3,3,3,2,2,2],0),matter=model([3,3,3,2,2,2,2],1);
const triples=[],perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],sign=[1,-1,-1,1,1,-1],id=(s,i,j)=>9*s+3*i+j;
for(let s=0;s<3;s++)for(let k=0;k<6;k++)triples.push({t:I(3).map(i=>id(s,i,perm[k][i])),c:sign[k]});for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)triples.push({t:[id(0,i,j),id(1,j,k),id(2,k,i)],c:-1});
let checks=0;for(let f=0;f<3;f++){let diag=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++){let z=new Map;for(let {t,c} of triples)for(let i=0;i<3;i++){let v=t[i],s=Math.floor(v/9),r=Math.floor(v%9/3),q=v%3,w=-1,sg=0;if(s===f&&r===b){w=id(s,a,q);sg=1}if((s+1)%3===f&&q===a){w=id(s,r,b);sg=-1}if(w>=0){let u=t.slice();u[i]=w;let k=key(u.sort((a,b)=>a-b));z.set(k,(z.get(k)||0)+c*sg)}}if(a!==b){ok([...z.values()].every(v=>v===0),"offdiag Ward");checks++}else diag.push(z)}for(let a=0;a<2;a++){ok([...new Set([...diag[a].keys(),...diag[a+1].keys()])].every(k=>(diag[a].get(k)||0)===(diag[a+1].get(k)||0)),"Cartan Ward");checks++}}
return {pure,matter,three_factor_cubic:{monomials:triples.length,generator_checks:checks,scope:"commuting scalar polynomial; not Weyl fermion lattice"}}
}
console.log(JSON.stringify(run(),null,2));
