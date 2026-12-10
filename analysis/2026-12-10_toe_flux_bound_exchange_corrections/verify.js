"use strict";
function verify(){
 const ck=(x,m)=>{if(!x)throw Error(m)},sum=a=>a.reduce((s,x)=>s+x,0);
 function eig(A){A=A.map(r=>r.slice());let n=A.length;for(let it=0;it<100*n*n;it++){let v=0,r=0,s=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>v){v=Math.abs(A[i][j]);r=i;s=j}if(v<1e-12)break;let theta=.5*Math.atan2(2*A[r][s],A[s][s]-A[r][r]),c=Math.cos(theta),sn=Math.sin(theta),ar=A[r][r],as=A[s][s],b=A[r][s];for(let k=0;k<n;k++)if(k!==r&&k!==s){let x=A[k][r],y=A[k][s];A[k][r]=A[r][k]=c*x-sn*y;A[k][s]=A[s][k]=sn*x+c*y}A[r][r]=c*c*ar-2*c*sn*b+sn*sn*as;A[s][s]=sn*sn*ar+2*c*sn*b+c*c*as;A[r][s]=A[s][r]=0}return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const graph=[];for(let x=0;x<8;x++)for(let i=0;i<3;i++)if(!(x>>i&1))graph.push([x,x^(1<<i)]);
 function nuclear(m){let L=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>i===j?3:0));graph.forEach(([u,v],i)=>L[u][v]=L[v][u]=(m>>i&1)?1:-1);return sum(eig(L).map(x=>Math.sqrt(Math.max(0,x))))}
 const S0=nuclear(0),byCount={},Nf=96;let max={J:0},maxGain=0;
 for(let m=1;m<4096;m++){let b=pop(m),gain=nuclear(m)-S0;ck(gain>=-1e-6&&gain<=2*b+1e-6,"incidence bound");let J=Nf*gain/(4*b);if(J>max.J)max={J,mask:m,b,gain};byCount[b]=Math.max(byCount[b]||0,J);maxGain=Math.max(gain,maxGain)}
 // spin-one fixed total deficit 2 on six sites
 const states=[];for(let i=0;i<6;i++)for(let j=i;j<6;j++){let a=Array(6).fill(0);a[i]++;a[j]++;states.push(a)}
 const d=states.length,key=a=>a.join(""),loc=new Map(states.map((a,i)=>[key(a),i])),zero=()=>Array.from({length:d},()=>Array(d).fill(0));
 const H=zero();for(let c=0;c<d;c++){let a=states[c];H[c][c]=12; // S_A²+S_B²-12 = (6+6-12)+2 pair dot; correction below
 H[c][c]=0;
 for(let block=0;block<2;block++)for(let i=3*block;i<3*block+3;i++)for(let j=i+1;j<3*block+3;j++){H[c][c]+=2*(1-a[i])*(1-a[j]);for(let [u,v] of [[i,j],[j,i]])if(a[u]>0&&a[v]<2){let b=a.slice();b[u]--;b[v]++;H[loc.get(key(b))][c]+=2}}}
 const v=[[1/Math.sqrt(2),1/Math.sqrt(6)],[-1/Math.sqrt(2),1/Math.sqrt(6)],[0,-2/Math.sqrt(6)]];
 const B=Array.from({length:d},(_,r)=>Array.from({length:4},(_,k)=>{let a=states[r],i=a.slice(0,3).indexOf(1),j=a.slice(3).indexOf(1);return i<0||j<0?0:v[i][k>>1]*v[j][k&1]}));
 const trans=A=>A[0].map((_,i)=>A.map(r=>r[i])),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>sum(r.map((x,k)=>x*B[k][j])))),add=(A,B,k=1)=>A.map((r,i)=>r.map((x,j)=>x+k*B[i][j]));
 const P=mul(B,trans(B)),Bt=trans(B);ck(Math.max(...mul(H,B).flat().map(Math.abs))<1e-12,"code");
 const hs=eig(H);ck(hs.slice(0,4).every(x=>Math.abs(x)<1e-10)&&Math.abs(hs[4]-2)<1e-10,"gap");
 function inverse(A){let n=A.length,M=A.map((r,i)=>[...r,...Array.from({length:n},(_,j)=>+(i===j))]);for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(M[j][i])>Math.abs(M[k][i]))k=j;[M[i],M[k]]=[M[k],M[i]];let z=M[i][i];ck(Math.abs(z)>1e-9,"inverse");M[i]=M[i].map(x=>x/z);for(let j=0;j<n;j++)if(j!==i){let z=M[j][i];M[j]=M[j].map((x,k)=>x-z*M[i][k])}}return M.map(r=>r.slice(n))}
 const R=add(inverse(add(H,P)),P,-1);
 const w={X:[Math.sqrt(3)/2,-Math.sqrt(3)/2,0],Z:[.5,.5,-1]},pauli={I:[[1,0],[0,1]],X:[[0,1],[1,0]],Z:[[1,0],[0,-1]]};
 let ex=[];for(let A of ["X","Z"])for(let C of ["X","Z"]){
 let V=zero();for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let c=0;c<d;c++){let a=states[c].slice();[a[i],a[j+3]]=[a[j+3],a[i]];V[loc.get(key(a))][c]+=2*w[A][i]*w[C][j]}
 let VB=mul(V,B),eff=mul(Bt,VB),W=mul(trans(VB),mul(R,VB)).map(r=>r.map(x=>-x)),leak=add(VB,mul(B,eff),-1),leakNorm=Math.sqrt(Math.max(...eig(mul(trans(leak),leak))));
 let coeff={};for(let [a,Pa] of Object.entries(pauli))for(let [b,Pb] of Object.entries(pauli)){let val=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)val+=W[i][j]*Pa[i>>1][j>>1]*Pb[i&1][j&1]/4;if(Math.abs(val)>1e-10)coeff[a+b]=val}
 let reconstructed=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>sum(Object.entries(coeff).map(([k,v])=>v*pauli[k[0]][i>>1][j>>1]*pauli[k[1]][i&1][j&1]))));let residual=Math.max(...add(W,reconstructed,-1).flat().map(Math.abs));
 // YY real matrix can appear; extract directly using real antisymmetric Y/i
 const yy=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>-[[0,-1],[1,0]][i>>1][j>>1]*[[0,-1],[1,0]][i&1][j&1]));let yycoef=sum(W.map((r,i)=>sum(r.map((x,j)=>x*yy[i][j]))))/4;if(Math.abs(yycoef)>1e-10)coeff.YY=yycoef;ck(Math.max(...add(W,add(reconstructed,yy,yycoef),-1).flat().map(Math.abs))<1e-9,"decomp");
 let tests=[];for(let g of [.1,.05,.02,.01]){let trueE=eig(add(H,V,g)).slice(0,4),approx=eig(add(eff,W,g).map(r=>r.map(x=>g*x)));let err=Math.max(...trueE.map((x,i)=>Math.abs(x-approx[i])));tests.push({g,error:err,errorOverG3:err/g**3})}
 ex.push({A,C,leakNorm,secondOrder:coeff,tests})
 }
 return {higgs:{graph,configs:4096,S0,maxThreshold:max,universalSufficientJ:48,byCount,maxGain},exchange:{dimension:d,unperturbedSpectrum:hs,operators:ex}}
}
console.log(JSON.stringify(verify(),null,2));
