"use strict";
function run(T,V,F,EW,X){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),mm=(X,Y)=>mat(X.length,Y[0].length,(i,j)=>dot(X[i],Y.map(r=>r[j]))),tr=x=>x[0].map((_,i)=>x.map(r=>r[i]));
let G=a(27,()=>mat(27,27,()=>0));for(let [i,j,k,s] of T.terms){G[i][j][k]=G[i][k][j]=s;G[j][i][k]=G[j][k][i]=s;G[k][i][j]=G[k][j][i]=s}
let h=EW.Higgs.neutral_projection,d=EW.Higgs.down_partner,sign=G[0][h][d],L=mat(27,27,(i,j)=>(G[h][i][j]+sign*G[d][i][j])/Math.sqrt(2)),M=V.mass_matrix;
function eig(X){let n=X.length,B=X.map(r=>r.slice()),U=mat(n,n,(i,j)=>+(i===j));for(let k=0;k<100*n*n;k++){let p=0,q=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(B[i][j])>Math.abs(B[p][q])){p=i;q=j}let z=B[p][q];if(Math.abs(z)<1e-12)break;let t=.5*Math.atan2(2*z,B[q][q]-B[p][p]),c=Math.cos(t),s=Math.sin(t),x=B[p][p],y=B[q][q];for(let j=0;j<n;j++){let x=U[j][p],y=U[j][q];U[j][p]=c*x-s*y;U[j][q]=s*x+c*y;if(j!==p&&j!==q){let x=B[j][p],y=B[j][q];B[j][p]=B[p][j]=c*x-s*y;B[j][q]=B[q][j]=s*x+c*y}}B[p][p]=c*c*x-2*c*s*z+s*s*y;B[q][q]=s*s*x+2*c*s*z+c*c*y;B[p][q]=B[q][p]=0}return {l:B.map((r,i)=>Math.abs(r[i])<1e-12?0:r[i]),U}}
function analyze(ids){
let m=ids.map(i=>ids.map(j=>M[i][j])),l=ids.map(i=>ids.map(j=>L[i][j])),e=eig(m),N=mm(mm(tr(e.U),l),e.U),fp=x=>x===0?0:4*x**3*(Math.log(x*x)-1),fpp=x=>x===0?0:4*x*x*(3*Math.log(x*x)-1),fun=x=>x===0?0:x**4*(Math.log(x*x)-1.5),coef=0,scaleCoef=0;
for(let i=0;i<ids.length;i++)for(let j=0;j<ids.length;j++){let x=e.l[i],y=e.l[j],d=Math.abs(x-y)<1e-9?fpp(x):(fp(x)-fp(y))/(x-y);coef+=.5*d*N[i][j]**2;scaleCoef+=.5*4*(x*x+x*y+y*y)*N[i][j]**2}
let base=sum(e.l.map(fun)),check=[];for(let t of [.01,.005,.002]){let f1=sum(eig(m.map((r,i)=>r.map((v,j)=>v+t*l[i][j]))).l.map(fun)),f2=sum(eig(m.map((r,i)=>r.map((v,j)=>v-t*l[i][j]))).l.map(fun));check.push((f1+f2-2*base)/(2*t*t))}
A(Math.abs(check.at(-1)-coef)<.01,"CW derivative");return {eigenvalues:e.l.sort((a,b)=>a-b),trace_quadratic:coef,log_mu_coefficient:scaleCoef,finite_difference:check,delta_mH2_over_y4f2:-coef/(32*Math.PI**2)}
}
let neutral=a(27,i=>i).filter(i=>!F.fields[i].Q&&["S","nc","Hu","Hd","L"].includes(F.fields[i].name)),all=analyze(a(27,i=>i)),nu=analyze(neutral);
let v=174,mnu=.05e-9,mh=125.1,mu2=mh**2/2,scales=[1e6,1e7,1e10,4.865392967225499e13,1e16].map(f=>{let y=2*f*mnu/v**2;return {f,y,heavy_sterile:y*f,fermion_threshold_abs_over_EW_mu2:Math.abs(all.delta_mH2_over_y4f2)*y**4*f*f/mu2,neutral_threshold_abs_over_EW_mu2:Math.abs(nu.delta_mH2_over_y4f2)*y**4*f*f/mu2}});
let yRatio=2*mnu/v**2,fEW=(mu2/(Math.abs(nu.delta_mH2_over_y4f2)*yRatio**4))**(1/6);
let Moption=(8*Math.PI**2*mu2*v*v/mnu)**(1/3),Yoption=Math.sqrt(mnu*Moption)/v;
let active=[0,4,...V.A5,...V.B5],indices=[0,1,2].map(k=>sum(active.map(i=>k===0?3/5*(F.fields[i].Y/6)**2:k===1?(F.fields[i].w[3]/2)**2:(F.fields[i].w[0]/2)**2)));A(indices.every(x=>Math.abs(x-1)<1e-12),"diagonal embedding");
let stationary=[{multiplicities:[1,4],ratio:13/20},{multiplicities:[2,3],ratio:7/30},{multiplicities:[3,1,1],ratio:1/2},{multiplicities:[2,2,1],ratio:1/4}];for(let [k,l] of [[1,4],[2,3]]){let R=(k*l**4+l*k**4)/(k*l*l+l*k*k)**2;A(Math.abs(R-stationary[k-1].ratio)<1e-12,"quartic")}
return {status:"PASS",full:all,neutral:nu,scales,neutral_equal_y_abs_threshold_target:{f:fEW,y:yRatio*fEW,sterile:yRatio*fEW*fEW,sign:Math.sign(nu.delta_mH2_over_y4f2)},single_sterile_neutrino_option_magnitude_estimate:{M:Moption,Y:Yoption,assumed_coefficient:"Y²M²/(8π²)"},diagonal_SM_embedding_indices:indices,adjoint_stationary_ratios:stationary}
}
console.log(JSON.stringify(run(...["toe_20261129_native_E6_cubic_tensor","toe_20261130_stable_native_SM_effective_vacuum","toe_20261129_native_E6_mass_derivation","toe_20261130_parent_EW_unification","toe_20261130_composite_351_and_scalar_characters"].map(p=>require("../data/"+p+".json"))),null,2));
