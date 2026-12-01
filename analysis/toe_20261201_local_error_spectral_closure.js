function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},comb=(a,k)=>k===0?[[]]:a.flatMap((v,i)=>comb(a.slice(i+1),k-1).map(w=>[v,...w])),p=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],sg=[1,-1,-1,1,1,-1],N=729,pow=I(6).map(i=>3**i),states=I(N).map(s=>I(6).map(i=>Math.floor(s/pow[i])%3)),id=x=>dot(x,pow);
let S=comb(I(6),3).filter(a=>a.includes(0)).map(a=>{let b=I(6).filter(i=>!a.includes(i)),v=I(N).map(()=>0);for(let i=0;i<6;i++)for(let j=0;j<6;j++){let x=I(6).map(()=>0);a.forEach((k,t)=>x[k]=p[i][t]);b.forEach((k,t)=>x[k]=p[j][t]);v[id(x)]=sg[i]*sg[j]}return v});
function op(v,k,a,b){let w=I(N).map(()=>0);for(let s=0;s<N;s++)if(states[s][k]===b)w[s+(a-b)*pow[k]]+=v[s];return w}
function orth(v,Q){v=v.slice();for(let pass=0;pass<2;pass++)for(let q of Q){let a=dot(v,q);for(let i=0;i<N;i++)v[i]-=a*q[i]}let n=Math.sqrt(dot(v,v));if(n<1e-8)return null;return v.map(x=>x/n)}
function basis(vs){let Q=[];for(let v of vs){let q=orth(v,Q);if(q)Q.push(q)}return Q}
let Q0=basis(S),allErrors=[];for(let v of Q0)for(let k=0;k<6;k++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)allErrors.push(op(v,k,a,b));let Q=basis(allErrors),one=basis(Q0.flatMap(v=>I(3).flatMap(a=>I(3).map(b=>op(v,0,a,b)))));let highest=basis(Q0.flatMap(v=>I(6).map(k=>op(v,k,0,2))));ok(Q0.length===5&&one.length===45&&Q.length===5+8*highest.length,"representation ranks");
const swaps=I(5).map(k=>states.map((x,s)=>s+(x[k+1]-x[k])*pow[k]+(x[k]-x[k+1])*pow[k+1])),weights=[1,.7,1.3,.8,1.1];
function H(v){return I(N).map(s=>sum(swaps.map((a,k)=>weights[k]*v[a[s]])))}
function projectionResidual(v,B){let a=B.map(q=>dot(v,q)),w=v.map((x,i)=>x-sum(a.map((y,j)=>y*B[j][i])));return Math.sqrt(dot(w,w))}
let fullResidual=Math.max(...Q.map(v=>projectionResidual(H(v),Q))),localResidual=Math.max(...one.map(v=>projectionResidual(H(v),one)));ok(fullResidual<1e-10,"full error space invariant");
let seed=basis(Q0.map(v=>op(v,0,0,2))),K=seed.slice(),depth=[K.length];for(let d=0;d<12;d++){let a=basis([...K,...K.map(H)]);depth.push(a.length);if(a.length===K.length)break;K=a}ok(K.length===highest.length,"Krylov closure");
let mat=K.map(v=>K.map(w=>dot(v,H(w)))),seed0=seed[0],f=seed0.slice(),g=K.map(v=>dot(v,seed0)),moments=[];for(let k=0;k<12;k++){let a=dot(seed0,f),b=g[0];moments.push({k,full:a,compressed:b,error:Math.abs(a-b)});f=H(f);g=mat.map(r=>dot(r,g))}ok(moments.every(x=>x.error<1e-7*Math.max(1,Math.abs(x.full))),"moments");
let ward=0;for(let q of Q)for(let a=0;a<3;a++)for(let b=0;b<3;b++){let v=I(N).map(()=>0);for(let k=0;k<6;k++){let w=op(q,k,a,b);for(let i=0;i<N;i++)v[i]+=w[i]}ward=Math.max(ward,projectionResidual(v,Q))}ok(ward<1e-10,"Ward closure");
return {physical_dimension:N,logical_singlet:Q0.length,one_site_error_span:one.length,all_single_site_error_span:Q.length,adjoint_multiplicity:highest.length,full_error_H_residual:fullResidual,one_site_H_leakage:localResidual,global_generator_closure:ward,highest_weight_krylov_dimensions:depth,moments,compressed_matrix:mat}
}
console.log(JSON.stringify(run(),null,2));
