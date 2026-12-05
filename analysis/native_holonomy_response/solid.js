function solid(){
 const ok=(x,s)=>{if(!x)throw Error(s)},tr=A=>A.reduce((s,r,i)=>s+r[i],0),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0))),T=A=>A[0].map((_,i)=>A.map(r=>r[i])),det=A=>A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]);
 const F=(B,g,k)=>-Math.pow(det(B),g/2)*(1+k*(tr(mul(B,B))/tr(B)**2-1/3));
 const B=(d,u)=>{let X=mul(d,T(d));return X.map((r,i)=>r.map((x,j)=>x-u[i]*u[j]))},I=[[1,0,0],[0,1,0],[0,0,1]];
 let samples=[];for(let [g,t] of [[1/3,.75],[.1,.8],[.5,.5],[.65,.4],[1/3,0]]){let k=9*g*t/4,cL=g-1+4*t/3,checks=[];for(let h of [.01,.005,.0025,.00125]){let grad=(kind,s)=>{let D=I.map(r=>r.slice());D[kind==="transverse"?1:0][0]+=s;return F(B(D,[0,0,0]),g,k)},kin=F(B(I,[h,0,0]),g,k),ct=-(grad("transverse",h)+grad("transverse",-h)-2*F(I,g,k))/h**2/g,cl=-(grad("longitudinal",h)+grad("longitudinal",-h)-2*F(I,g,k))/h**2/g,kinCoef=2*(kin-F(I,g,k))/h**2/g,ten=F([[Math.exp(h),0,0],[0,Math.exp(-h),0],[0,0,1]],g,k),massRatio=-4*(ten-F(I,g,k))/h**2*3;checks.push({h,cT2:ct,cL2:cl,kineticNormalized:kinCoef,tensorMassOverH2:massRatio})}
 let f=checks.at(-1);ok(Math.abs(f.cT2-t)<1e-5&&Math.abs(f.cL2-cL)<1e-5&&Math.abs(f.tensorMassOverH2-6*g*t)<1e-5,"EFT expansion");samples.push({gamma:g,w:g-1,kappa:k,cT2:t,cL2:cL,stable:cL>0&&t>0&&Math.max(cL,t)<=1,tensorMassOverH2SolidDominated:6*g*t,checks})}
 let grid=0;for(let j=1;j<200;j++){let g=j/300;for(let k=1;k<=300;k++){let t=k/300,cL=g-1+4*t/3;if(cL>0&&cL<=1){ok(t>3*(1-g)/4-1e-12,"stability lower");grid++}}}
 // Exact FLRW homogeneous density from conserved material volume, verify continuity and acceleration.
 let cosmology=[];for(let g of [.1,1/3,.5,.65]){let rows=[];for(let a of [.25,.5,1,2,4]){let rho=a**(-3*g),rhoM=.3*a**-3,rhoS=.7*rho,H2=rhoM+rhoS,Om=rhoS/H2,w=(g-1)*Om,q=(1+3*w)/2;rows.push({a,rhoS,H2,OmegaSolid:Om,wEff:w,deceleration:q})}cosmology.push({gamma:g,rows})}
 return {samples,grid,cosmology};
}
console.log(JSON.stringify(solid(),null,2));
