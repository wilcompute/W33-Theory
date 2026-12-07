// node verify.js > results.json
function verify(){
const R=n=>Array.from({length:n},(_,i)=>i),Z=n=>Array(n).fill(0),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),norm=a=>Math.sqrt(dot(a,a)),assert=(v,m)=>{if(!v)throw Error(m||"assert")},mat=n=>R(n).map(()=>Z(n)),eye=n=>R(n).map(i=>R(n).map(j=>+(i===j))),kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>x*y))));
const mod=(x,p=3)=>(x%p+p)%p,flatten=A=>A.flat(),mm=(A,B)=>A.map(r=>R(B[0].length).map(j=>sum(r.map((x,i)=>x*B[i][j]))));
const S=[[0,1,0],[1,0,0],[0,0,0]],X=[[0,0,1],[0,0,0],[1,0,0]],D=[[1,0,0],[0,-1,0],[0,0,0]],F=[[0,0,0],[0,1,0],[0,0,-1]];
function lie(g,p){let n=g[0].length,basis=new Map(),queue=[],root=R(p).find(x=>mod(x*x+1,p)===0);assert(root!==undefined);
let inv=R(p).map(x=>x?R(p).find(y=>x*y%p===1):0);
function insert(v){v=v.map(x=>mod(x,p));for(let i=0;i<v.length;i++)if(v[i]){let b=basis.get(i);if(b){let c=v[i];for(let j=i;j<v.length;j++)v[j]=mod(v[j]-c*b[j],p)}else{let c=inv[v[i]];for(let j=i;j<v.length;j++)v[j]=v[j]*c%p;basis.set(i,v);queue.push(v);return}}}
let gs=g.map(A=>flatten(A).map(x=>mod(root*x,p)));gs.forEach(insert);
for(let k=0;k<queue.length;k++)for(let b of gs){let a=queue[k],c=Z(n*n);for(let i=0;i<n;i++)for(let j=0;j<n;j++){let t=0;for(let l=0;l<n;l++)t+=a[i*n+l]*b[l*n+j]-b[i*n+l]*a[l*n+j];c[i*n+j]=mod(t,p)}insert(c)}
return basis.size}
let I=eye(3),G=[kron(S,I),kron(D,I),kron(F,I),kron(I,S),kron(I,D),kron(I,F),kron(X,X)],ranks=[];
for(let p of [101,109]){let a=lie([S,D,F],p),b=lie([S,D,F,X],p),c=lie(G,p),d=lie([...G,kron(X,I)],p);assert(a===4&&b===8&&c===40&&d===80,`${a},${b},${c},${d}`);ranks.push({p,isolated:a,boundary:b,two_bulk:c,two_boundary:d})}
// W33 two-qutrit Weyl rays, commuting lines, symplectic gates.
let v=R(81).map(x=>R(4).map(i=>Math.floor(x/3**i)%3)).slice(1),canon=x=>{let a=x.find(y=>y);return x.map(y=>mod(y*a)).join("")},points=[...new Set(v.map(canon))].map(x=>x.split("").map(Number)),form=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),lines=new Set(),adj=points.map(a=>points.map(b=>+(a!==b&&form(a,b)===0)));
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(adj[i][j]){let a=points[i],b=points[j];lines.add([canon(a),canon(b),canon(a.map((x,k)=>mod(x+b[k]))),canon(a.map((x,k)=>mod(x-b[k])))].sort().join(","))}
assert(points.length===40&&lines.size===40&&adj.every(r=>sum(r)===12));let pairs=0;for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){assert(dot(adj[i],adj[j])===(adj[i][j]?2:4));pairs++}
let gates=[a=>[mod(-a[2]),a[1],a[0],a[3]],a=>[a[0],mod(-a[3]),a[2],a[1]],a=>[a[0],a[1],mod(a[2]+a[0]),a[3]],a=>[a[0],a[1],a[2],mod(a[3]+a[1])],a=>[a[0],mod(a[1]+a[0]),mod(a[2]-a[3]),a[3]]];
for(let f of gates)for(let a of points)for(let b of points)assert(form(f(a),f(b))===form(a,b));
let ps=points.map(a=>a.join("")),perms=gates.map(f=>points.map(a=>ps.indexOf(canon(f(a))))),group=[R(40)],seen=new Set([group[0].join(",")]);for(let i=0;i<group.length;i++)for(let p of perms){let x=group[i].map(j=>p[j]),s=x.join(",");if(!seen.has(s)){seen.add(s);group.push(x)}}assert(group.length===25920);
// physical qutrit chain parity eigenvectors, root local probe, current, two-chain projection.
function eig(A){let n=A.length;A=A.map(r=>r.slice());let V=eye(n);for(let it=0;it<80;it++){let m=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let v=A[p][q];m=Math.max(m,Math.abs(v));if(Math.abs(v)<2e-14)continue;let th=.5*Math.atan2(2*v,A[q][q]-A[p][p]),c=Math.cos(th),s=Math.sin(th),a=A[p][p],b=A[q][q];for(let i=0;i<n;i++){let u=V[i][p],z=V[i][q];V[i][p]=c*u-s*z;V[i][q]=s*u+c*z;if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[p][i]=A[i][p]=c*x-s*y;A[q][i]=A[i][q]=s*x+c*y}}A[p][p]=c*c*a-2*s*c*v+s*s*b;A[q][q]=s*s*a+2*s*c*v+c*c*b;A[p][q]=A[q][p]=0}if(m<1e-12)break}let ids=R(n).sort((i,j)=>A[i][i]-A[j][j]);return {E:ids.map(i=>A[i][i]),V:ids.map(j=>V.map(r=>r[j]))}}
let matter=[];for(let n=2;n<=6;n++){let L=n-1,N=3**L,base=R(L).map(i=>3**i),a=.08,J=.25,b=1;
function H(p){let A=mat(N);for(let q=0;q<N;q++){let d=base.map(x=>Math.floor(q/x)%3);A[q][q]=n*J+sum(d.map(x=>x===1?4*J:0));for(let j=0;j<L;j++)if(d[j]<2)A[q][q+(1-2*d[j])*base[j]]-=b;for(let j=0;j<n;j++){let sites=[j-1,j].filter(k=>k>=0&&k<L);if(sites.every(k=>d[k]!==1)){let z=q+sum(sites.map(k=>(2-2*d[k])*base[k]));A[q][z]-=a*(j===0?p:1)}}}return A}
let P=H(1),M=H(-1),e=eig(P),o=eig(M),u=e.V[0],v=o.V[0],gap=o.E[0]-e.E[0],s=Math.abs(dot(u,v)),j=Math.abs(dot(u,M.map((r,i)=>dot(r,v)-dot(P[i],v))));assert(Math.abs(j-gap*s)<1e-9);let k=.05*s*s,m=gap/2,crit=m;
matter.push({n,dimension:2*N,gap,root_matrix_element:s,current_matrix_element:j,root_leakage_probability:1-s*s,projected_Ising_K:k,projected_gap:2*Math.abs(k-m),cone_coefficient:2*Math.sqrt(k*m),critical_K:crit,critical_speed:2*m})
}
// Dynamical phase stiffness and induced inertia on the two-triangle Gauss graph.
let response=[];for(let root of [0,2]){let edges=[[0,1],[1,2],[2,0],[1,3],[3,0]],faces=[[1,1,1,0,0],[1,0,0,1,1]],states=[[root,0,0,0,0,0]],idx=new Map([[states[0].join(","),0]]),links=[];function add(s){let k=s.join(",");if(!idx.has(k)){idx.set(k,states.length);states.push(s)}return idx.get(k)}
for(let i=0;i<states.length;i++){let [q,...E]=states[i];for(let e=0;e<edges.length;e++){let [u,v]=edges[e];if(q!==u&&q!==v)continue;let s=q===u?1:-1,F=E.slice();F[e]+=s;if(Math.abs(F[e])>1)continue;let j=add([s===1?v:u,...F]);if(s===1)links.push([i,j,.3,-1])}for(let f=0;f<2;f++)for(let s of [-1,1]){let F=E.map((x,k)=>x+s*faces[f][k]);if(F.some(x=>Math.abs(x)>1))continue;let j=add([q,...F]);if(s===1)links.push([i,j,.2,f])}}
let N=states.length,H=mat(N),B=[mat(N),mat(N)],D=[mat(N),mat(N)];states.forEach(([q,...E],i)=>H[i][i]=dot(E,E));for(let [u,v,t,f] of links){H[u][v]-=t;H[v][u]-=t;if(f>=0){B[f][u][v]-=t;B[f][v][u]+=t;D[f][u][v]+=t;D[f][v][u]+=t}}
let {E,V}=eig(H),g=V[0],mv=(A,v)=>A.map(r=>dot(r,v)),j=B.map(A=>V.slice(1).map(v=>dot(v,mv(A,g)))),delta=E.slice(1).map(x=>x-E[0]),dia=D.map(A=>dot(g,mv(A,g)));
function K(w){return R(2).map(a=>R(2).map(b=>+(a===b)*dia[a]-2*sum(delta.map((d,l)=>d*j[a][l]*j[b][l]/(d*d-w*w)))))}
let M=R(2).map(a=>R(2).map(b=>2*sum(delta.map((d,l)=>j[a][l]*j[b][l]/d**3)))),K0=K(0),w=.001,Kn=K(w),err=Math.max(...M.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-(K0[i][j]-Kn[i][j])/w**2))));assert(err<1e-6);assert(M[0][0]*M[1][1]>=M[0][1]**2);
let poles=[];for(let c of [1,10,100]){let x=K0[0][0],y=K0[1][1],z=K0[0][1],e0=(x+y-Math.hypot(x-y,2*z))/2,e1=(x+y+Math.hypot(x-y,2*z))/2;poles.push({bare_inertia:c,bare_harmonic_frequencies:[Math.sqrt(e0/c),Math.sqrt(e1/c)]})}
response.push({root,dimension:N,ground_gap:delta[0],static:K0,inertia:M,derivative_error:err,poles})}
// Exact Ramsey coherence at each k then incoherent momentum trace; weak-probe long-time limit.
const qm=(a,b)=>[a[0]*b[0]-dot(a.slice(1),b.slice(1)),a[0]*b[1]+b[0]*a[1]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]+b[0]*a[2]+a[3]*b[1]-a[1]*b[3],a[0]*b[3]+b[0]*a[3]+a[1]*b[2]-a[2]*b[1]];
const U=(k,m)=>qm([Math.cos(k),0,0,Math.sin(k)],[Math.cos(m),Math.sin(m),0,0]),pow=(q,n)=>{let w=Math.acos(Math.max(-1,Math.min(1,q[0]))),s=Math.sin(n*w)/Math.sin(w);return [Math.cos(n*w),...q.slice(1).map(x=>s*x)]},adjq=q=>[q[0],...q.slice(1).map(x=>-x)];
let packet=[];for(let sigma of [.02,.08,.16]){let grid=R(2001).map(i=>-.6+i*1.8/2000),weights=grid.map(k=>Math.exp(-.5*((k-.4)/sigma)**2)),s=sum(weights);weights=weights.map(x=>x/s);let m=.2,chi=grid.map(k=>Math.cos(k)*Math.sin(m)/Math.sqrt(1-(Math.cos(k)*Math.cos(m))**2)),mean=dot(weights,chi),variance=dot(weights,chi.map(x=>(x-mean)**2));for(let T of [1,5,10,20]){let re=dot(weights,chi.map(x=>Math.cos(T*x))),im=-dot(weights,chi.map(x=>Math.sin(T*x))),N=2000,d=T/(2*N),ar=0,ai=0;for(let i=0;i<grid.length;i++){let k=grid[i],q=U(k,m),axis=q.slice(1).map(x=>x/Math.sqrt(1-q[0]*q[0])),z=qm(adjq(pow(U(k,m-d),N)),pow(U(k,m+d),N));ar+=weights[i]*z[0];ai-=weights[i]*dot(z.slice(1),axis)}let err=Math.hypot(ar-re,ai-im);assert(err<.001);packet.push({sigma,T,mean,variance,limit_contrast:Math.hypot(re,im),exact_contrast:Math.hypot(ar,ai),error:err})}}
// Finite link family with same E and dimension, gauge commutator exact, midpoint-symbol curvature variable.
let links=[];for(let S of [1,2,4,8,16,22,32,64]){let m=R(2*S+1).map(i=>i-S),f=m.map(x=>Math.sqrt(Math.max(0,1-x*(x+1)/(S*(S+1))))),M=Math.min(2,S-1),err=Math.max(...m.filter(x=>Math.abs(x)<=M).map(x=>Math.abs(f[x+S]-1)));for(let k of [0,.25,1,4]){let amp=m.map(x=>x===S?0:Math.exp(-k*(x+.5)**2/(2*(S+.5)**2)));assert(amp.at(-1)===0);let sym=x=>Math.exp(-k*x*x/(2*(S+.5)**2)),e=.001,curv=-2*(Math.log(sym(e))-Math.log(sym(0)))/e**2,expected=k/(S+.5)**2;assert(Math.abs(curv-expected)<1e-8);links.push({S,dimension:2*S+1,k,standard_low_flux_error:err,midpoint_curvature:expected,harmonic_g_squared:2*Math.sqrt(expected),harmonic_alpha:Math.sqrt(expected)/(2*Math.PI)})}}
// Collective spin-1 block: exact one-magnon Laplacian of nearest neighbor ferromagnetic lock.
let blocks=[];for(let N of [2,4,8,16,32,64,128]){let v=R(N).map(j=>Math.cos(Math.PI*(j+.5)/N)),E=2*(1-Math.cos(Math.PI/N)),Av=v.map((x,j)=>(j?x-v[j-1]:0)+(j+1<N?x-v[j+1]:0));assert(norm(Av.map((x,j)=>x-E*v[j]))<1e-12);blocks.push({N,collective_dimension:2*N+1,one_magnon_gap_upper:E,scaled:N*N*E,all_to_all_normalized_gap:2})}
return {ranks,w33:{points:points.length,lines:lines.size,pairs,symplectic_projective_group:group.length},matter,response,packet,links,blocks}
}
console.log(JSON.stringify(verify(),null,2));
