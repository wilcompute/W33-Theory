function link(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),Z=n=>Array(n).fill(0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},idx=(a,b)=>1+2*a+b,eps=(a,b)=>a===b?0:a===0?1:-1;
let V=R(5).map(()=>Z(25));V[0][0]=1;for(let a of R(2))for(let b of R(2))for(let c of R(2))V[idx(a,b)][5*idx(a,c)+idx(c,b)]=1/Math.sqrt(2);
let U=R(2).map(a=>R(2).map(b=>R(5).map(i=>R(5).map(j=>((i===idx(a,b)&&j===0?1:0)+(i===0&&j>0?eps(a,(j-1)>>1)*eps(b,(j-1)&1):0))/Math.sqrt(2)))));
let intertwine=0;for(let a of R(2))for(let b of R(2))for(let j of R(5))for(let p of R(25)){let f=sum(R(25).map(q=>V[j][q]*sum(R(2).map(c=>U[a][c][Math.floor(p/5)][Math.floor(q/5)]*U[c][b][p%5][q%5])))),g=sum(R(5).map(i=>V[i][p]*U[a][b][i][j]));intertwine=Math.max(intertwine,Math.abs(f-g))}
assert(intertwine<1e-12);
// physical CG columns for singlet and triplet in 2 spin-one, m=-1,0,+1.
let S=Z(9),Tm=Z(9),T0=Z(9),Tp=Z(9);S[2]=S[6]=1/Math.sqrt(3);S[4]=-1/Math.sqrt(3);Tm[3]=1/Math.sqrt(2);Tm[1]=-1/Math.sqrt(2);T0[6]=1/Math.sqrt(2);T0[2]=-1/Math.sqrt(2);Tp[7]=1/Math.sqrt(2);Tp[5]=-1/Math.sqrt(2);
let T=[Tm,T0,Tp],W0=R(4).map(()=>Z(9));W0[0]=Tp;W0[3]=Tm;W0[1]=T0.map((x,i)=>(x+S[i])/Math.sqrt(2));W0[2]=T0.map((x,i)=>(x-S[i])/Math.sqrt(2));
// dual right spin basis rotate from ordinary tensor convention: |a,b> -> sign(b) |a,1-b>.
let W=[R(81).map(i=>S[Math.floor(i/9)]*S[i%9])];for(let a of R(2))for(let b of R(2))W.push(R(81).map(i=>sum(R(9).map(k=>W0[2*a+1-b][k]*T[Math.floor(k/3)][Math.floor(i/9)]*T[k%3][i%9]))*(b===0?1:-1)));
let iso=0,diag=0;for(let i of R(5))for(let j of R(5)){iso=Math.max(iso,Math.abs(dot(W[i],W[j])-+(i===j)));let z=dot(W[i],W[j].map((x,k)=>x*sum(R(4).map(d=>Math.floor(k/3**d)%3-1)))),pred=i===j&&i>0?((i-1)&1)-((i-1)>>1):0;diag=Math.max(diag,Math.abs(z-pred));}
let raise=0,leak=0;for(let j of R(5)){let v=Z(81);for(let k of R(81))for(let d of R(4))if(Math.floor(k/3**d)%3<2)v[k+3**d]+=Math.sqrt(2)*W[j][k];let expected=Z(81);if(j>0){let a=(j-1)>>1,b=(j-1)&1;if(a===1)for(let k of R(81))expected[k]+=W[idx(0,b)][k];if(b===0)for(let k of R(81))expected[k]-=W[idx(a,1)][k]}raise=Math.max(raise,...v.map((x,k)=>Math.abs(x-expected[k])))}assert(Math.max(iso,diag,raise)<1e-12);
// encoded local transfer: source dangling link A->R, connector A->B, destination dangling link B->R.
// 3-register basis source, connector, destination. T |ab,0,0> -> sum_c |0,ac,cb>/sqrt2.
let B=R(125).map(i=>[Math.floor(i/25),Math.floor(i/5)%5,i%5]),H=B.map(()=>Z(125));for(let a of R(2))for(let b of R(2))for(let c of R(2)){let i=25*idx(a,b),j=5*idx(a,c)+idx(c,b);H[j][i]=H[i][j]=1/Math.sqrt(2)}
let checks=[];for(let v of [0,1,2]){let ends=v===0?[[0,0],[1,0]]:v===1?[[1,1],[2,0]]:[[0,1],[2,1]],z=Z(125),P=B.map(()=>Z(125));for(let i of R(125))for(let [e,end] of ends){let l=B[i][e];if(!l)continue;let bit=end?(l-1)&1:(l-1)>>1;z[i]+=(end?-1:1)*(.5-bit);if((!end&&bit===1)||(end&&bit===0)){let d=(end?1:-2)*[25,5,1][e];P[i+d][i]+=end?-1:1}}
let rz=0,rp=0;for(let i of R(125))for(let j of R(125)){rz=Math.max(rz,Math.abs((z[i]-z[j])*H[i][j]));rp=Math.max(rp,Math.abs(sum(R(125).map(k=>P[i][k]*H[k][j]-H[i][k]*P[k][j]))))}assert(Math.max(rz,rp)<1e-12);checks.push({vertex:v,z:rz,raising:rp})}
return {refinement:{strongIntertwiningResidual:intertwine,gaussSingletRank:5,unconstrainedDimension:25},physicalEncoding:{qutrits:4,dimension:81,logicalDimension:5,isometryResidual:iso,diagonalZResidual:diag,diagonalRaisingResidual:raise},transport:{matrixDimension:125,gaugeChecks:checks}}
}


console.log(JSON.stringify(link(),null,2));
