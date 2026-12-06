function interacting(){
 const N=40,D=4*N,axes=[1,4,13],theta=.05,st=Math.sin(theta),ct=Math.cos(theta),mod=x=>(x%N+N)%N,ok=(x,s)=>{if(!x)throw Error(s)};
 const zero=()=>[new Float64Array(D),new Float64Array(D)],beta=(v,sgn)=>{let w=zero();for(let i=0;i<D;i++){let j=i^2;w[0][i]=ct*v[0][i]-sgn*st*v[1][j];w[1][i]=ct*v[1][i]+sgn*st*v[0][j]}return w};
 // C_j=-i alpha_j beta, alpha=tau_z tensor Pauli. Monomial action input channel q -> target r, complex coefficient.
 function C(j,q){let t=q>>1,s=q&1,r=2*(1-t)+(j===2?s:1-s),sign=t?1:-1;if(j===0)return [r,0,-sign];if(j===1)return [r,sign*(s?-1:1),0];return [r,0,-sign*(s?-1:1)]}
 function shift(v,j,dir){let w=zero();for(let i=0;i<D;i++){let x=i>>2,q=i&3,[r,a,b]=C(j,q),y=4*mod(x+dir*axes[j]),z=4*x,vr=v[0][i]/2,vi=v[1][i]/2,cr=a*vr-b*vi,ci=a*vi+b*vr;w[0][y+q]+=vr;w[1][y+q]+=vi;w[0][z+q]+=vr;w[1][z+q]+=vi;w[0][y+r]+=cr;w[1][y+r]+=ci;w[0][z+r]-=cr;w[1][z+r]-=ci}return w}
 function update(v){for(let j=2;j>=0;j--){v=shift(v,j,-1);v=beta(v,1);v=shift(v,j,1);v=beta(v,-1)}return v}
 let cols=[];for(let i=0;i<D;i++){let v=zero();v[0][i]=1;let w=update(v),col=[];for(let j=0;j<D;j++)if(w[0][j]!==0||w[1][j]!==0)col.push([j,w[0][j],w[1][j]]);cols.push(col)}
 let unit=0;for(let i=0;i<D;i++)for(let j=0;j<D;j++){let x=0,y=0,M=new Map(cols[j].map(([k,a,b])=>[k,[a,b]]));for(let [k,a,b] of cols[i]){let z=M.get(k);if(z){x+=a*z[0]+b*z[1];y+=a*z[1]-b*z[0]}}unit=Math.max(unit,Math.hypot(x-+(i===j),y))}
 ok(unit<1e-12,"unitary");
 const NN=D*D,Z=()=>[new Float64Array(NN),new Float64Array(NN)];
 function propagate(A){let B=Z(),C=Z();for(let i=0;i<D;i++)for(let j=0;j<D;j++){let x=A[0][i*D+j],y=A[1][i*D+j];if(x||y)for(let [k,a,b] of cols[i]){let r=k*D+j;B[0][r]+=a*x-b*y;B[1][r]+=a*y+b*x}}for(let i=0;i<D;i++)for(let j=0;j<D;j++){let x=B[0][i*D+j],y=B[1][i*D+j];if(x||y)for(let [k,a,b] of cols[j]){let r=i*D+k;C[0][r]+=a*x-b*y;C[1][r]+=a*y+b*x}}return C}
 function obs(A){let n=0,anti=0,dbl=0,purity=0;for(let i=0;i<D;i++)for(let j=0;j<D;j++){let r=i*D+j,x=A[0][r],y=A[1][r],w=x*x+y*y;n+=w;if(i>>2===j>>2)dbl+=w;anti=Math.max(anti,Math.hypot(x+A[0][j*D+i],y+A[1][j*D+i]));let a=0,b=0;for(let k=0;k<D;k++){let l=i*D+k,m=j*D+k;a+=A[0][l]*A[0][m]+A[1][l]*A[1][m];b+=A[1][l]*A[0][m]-A[0][l]*A[1][m]}purity+=a*a+b*b}return {norm:n,antisymmetry:anti,doubleOccupation:dbl,purity}}
 let runs=[];for(let chi of [0,1,Math.PI]){let A=Z(),i=0,j=5;A[0][i*D+j]=1/Math.sqrt(2);A[0][j*D+i]=-1/Math.sqrt(2);let rows=[];for(let t=1;t<=6;t++){A=propagate(A);for(let i=0;i<D;i++)for(let j=0;j<D;j++)if((i>>2)===(j>>2)){let r=i*D+j,x=A[0][r],y=A[1][r];A[0][r]=Math.cos(chi)*x-Math.sin(chi)*y;A[1][r]=Math.sin(chi)*x+Math.cos(chi)*y}if([1,3,6].includes(t)){let v=obs(A);ok(Math.abs(v.norm-1)<1e-12&&v.antisymmetry<1e-12,"Fock");rows.push({t,...v})}}runs.push({chi,rows})}
 ok(Math.abs(runs[0].rows.at(-1).purity-.5)<1e-12&&runs[2].rows.at(-1).purity<.49999,"interaction");return {N,D,theta,unitarity:unit,runs};
}
console.log(JSON.stringify(interacting(),null,2));
