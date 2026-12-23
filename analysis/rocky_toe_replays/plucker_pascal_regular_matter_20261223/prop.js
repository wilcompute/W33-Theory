
const A=(x,m='assert')=>{if(!x)throw Error(m)},dims=[2,1,1],mod=(x,p)=>(x%p+p)%p;
let cells=Array.from({length:4},()=>[]),ids=Array.from({length:4},()=>new Map()),pop=m=>m.toString(2).split('1').length-1;
const ck=(x,m)=>x.join(',')+';'+m;
for(let m=0;m<8;m++){let k=pop(m);for(let x=0;x<=dims[0]-((m>>0)&1);x++)for(let y=0;y<=dims[1]-((m>>1)&1);y++)for(let z=0;z<=dims[2]-((m>>2)&1);z++){let u=[x,y,z];ids[k].set(ck(u,m),cells[k].length);cells[k].push({u,m})}}
let counts=cells.map(a=>a.length);A(counts.join(',')==='12,20,11,2');
const mat=(n,m)=>Array.from({length:n},()=>Array(m).fill(0));
let B=[null,...[1,2,3].map(k=>{let b=mat(counts[k-1],counts[k]);for(let j=0;j<counts[k];j++){let {u,m}=cells[k][j],r=0;for(let d=0;d<3;d++)if(m>>d&1){let v=u.slice();v[d]++;let sg=(-1)**r++;b[ids[k-1].get(ck(v,m^(1<<d)))][j]+=sg;b[ids[k-1].get(ck(u,m^(1<<d)))][j]-=sg}}return b})];
const tr=b=>b[0].map((_,j)=>b.map(r=>r[j])),mv=(b,v)=>b.map(r=>r.reduce((a,x,i)=>a+x*v[i],0)),dot=(x,y)=>x.reduce((a,v,i)=>a+v*y[i],0),col=(b,j)=>b.map(r=>r[j]),unit=(n,i)=>Array.from({length:n},(_,j)=>+(i===j));
for(let k of [1,2])for(let j=0;j<counts[k+1];j++)A(mv(B[k],col(B[k+1],j)).every(x=>x===0));
let e=ids[1].get(ck([0,0,0],1)),f=ids[2].get(ck([1,0,0],6));A(e!==undefined&&f!==undefined&&B[3][f].filter(x=>x!==0).length===2);
function rank(a,p){let b=a.map(r=>r.map(x=>mod(x,p))),r=0;for(let c=0;c<b[0].length;c++){let i=b.findIndex((x,j)=>j>=r&&x[c]);if(i<0)continue;[b[i],b[r]]=[b[r],b[i]];let z=1;while(mod(z*b[r][c],p)!==1)z++;b[r]=b[r].map(x=>mod(x*z,p));for(let j=r+1;j<b.length;j++)if(b[j][c]){let t=b[j][c];b[j]=b[j].map((x,k)=>mod(x-t*b[r][k],p))}r++}return r}
const [V,E,F,C]=counts,offset=[0,E,E+F,E+F+V],dim=E+F+V+C;
function op(){return {a:Array(dim).fill(0),b:Array(dim).fill(0)}}
function put(v,off,a,c=1){for(let i=0;i<a.length;i++)v[off+i]=a[i]*c}
const cm=(g,h,p)=>mod(g.a.reduce((s,x,i)=>s+(i<E?1:p)*(g.b[i]*h.a[i]-x*h.b[i]),0),p*p);
let records=[];
for(let p of [2,3,5,19]){
 let r=B.slice(1).map(x=>rank(x,p));A(r.join(',')==='11,9,2');A(F-r[1]===r[2]);const gs=[],ks=[],ms=[],eh=[],mh=[],bs=[];
 for(let v=0;v<V;v++){let g=op();put(g.a,0,B[1][v]);g.b[offset[2]+v]=-1;gs.push(g)}
 for(let i=0;i<E;i++){let g=op();g.a[i]=p;put(g.a,offset[1],B[2][i],-1);ks.push(g);let h=op();h.b[i]=-p;put(h.a,offset[2],col(B[1],i));eh.push(h)}
 for(let c=0;c<C;c++){let g=op();put(g.b,offset[1],col(B[3],c));g.b[offset[3]+c]=-1;ms.push(g)}
 for(let j=0;j<F;j++){let h=op();h.a[offset[1]+j]=1;put(h.a,offset[3],B[3][j]);mh.push(h);let b=op();put(b.b,0,col(B[2],j));b.b[offset[1]+j]=1;bs.push(b)}
 let constraints=gs.concat(ks,ms),ops=eh.concat(mh,bs),checks=0;
 for(let g of constraints)for(let h of constraints.concat(ops)){A(cm(g,h,p)===0);checks++}
 for(let g of eh)for(let h of mh){A(cm(g,h,p)===0);checks++}
 let fractional=op();fractional.b[e]=-1;A(cm(ks[e],fractional,p)!==0);
 // Validate dipoles, exact code translations, one-form n cosets and projected charge-label constraint.
 let basisChecks=0;
 for(let a=0;a<p;a++)for(let b=0;b<p;b++){
 let ef=unit(E,e).map(x=>x*p*a),n=unit(F,f).map(x=>x*b),q=mv(B[1],ef).map(x=>mod(x/p,p)),m=mv(tr(B[3]),n).map(x=>mod(x,p));
 A(q.reduce((a,b)=>a+b,0)%p===0&&m.reduce((a,b)=>a+b,0)%p===0);A(m.filter(x=>x).length===(b?2:0));
 for(let da of [-1,0,1])for(let db of [-1,0,1]){let e2=ef.map((x,i)=>mod(x+(i===e?p*da:0),p*p)),n2=n.map((x,i)=>mod(x+(i===f?db:0),p)),q2=q.map((x,i)=>mod(x+da*B[1][i][e],p)),m2=m.map((x,i)=>mod(x+db*B[3][f][i],p));A(mv(B[1],e2).every((x,i)=>mod(x-p*q2[i],p*p)===0));A(mv(tr(B[3]),n2).every((x,i)=>mod(x-m2[i],p)===0));basisChecks++}
 }
 // All gauge-invariant plaquette hops take code out and two plaquette hops return only if exact inverses (p≥3).
 let secondReturns=0,firstLeaving=0;
 const inCode=vec=>vec.every((x,i)=>i===e?mod(x,p)===0:mod(x,p*p)===0);
 for(let j=0;j<F;j++)for(let sj of [-1,1]){let a=col(B[2],j).map(x=>sj*x);A(!inCode(a));firstLeaving++;
 for(let k=0;k<F;k++)for(let sk of [-1,1]){let b=col(B[2],k).map((x,i)=>a[i]+sk*x),yes=inCode(b);if(yes){A(j===k&&sj===-sk);secondReturns++}}}
 records.push({p,ranks:r,gaugeCommutatorChecks:checks,dipoleTransitionChecks:basisChecks,physicalDimensionPower:31,localCodeDimension:p*p,plaquetteFirstLeaving:firstLeaving,plaquetteSecondReturns:secondReturns,fractionalPhasePower:cm(ks[e],fractional,p)})
}
// Explicit p=2 independent exact coset histogram.
let cosetHist={};for(let bits=0;bits<2**F;bits++){let n=Array.from({length:F},(_,i)=>(bits>>i)&1),m=mv(tr(B[3]),n).map(x=>mod(x,2)),k=m.join(',');cosetHist[k]=(cosetHist[k]||0)+1}A(Object.keys(cosetHist).length===4&&Object.values(cosetHist).every(x=>x===512));
// Strong-coupling cut energy exact integer minimization over arbitrary split into distinct links.
// p19 etc with >=p links: dynamic program finite sum at fixed signed flux p, nonnegative flux suffices for constructive min.
let stringRows=[];for(let p of [2,3,5,19])for(let Lambda of [0,.5,1]){let f=Array(p+1).fill(Infinity);f[0]=0;for(let j=0;j<p;j++){let q=Array(p+1).fill(Infinity);for(let i=0;i<=p;i++)for(let k=0;k<=p-i;k++)q[i+k]=Math.min(q[i+k],f[i]+k*k/(p*p)+(k>0&&k<p?Lambda:0));f=q}
 let lower=Math.min(1,Lambda+1/p);A(f[p]>=lower-1e-12);if(Lambda>=1-1/p)A(Math.abs(f[p]-1)<1e-12);stringRows.push({p,Lambda,cutEnergyMinimumWithPParallelLinks:f[p],analyticalLower:lower})}
let output={counts,chosenElectric:e,chosenMagnetic:f,records,cosetHist,stringRows,virtualSecondOrderScalarCoefficient:F/8};

let Lambda=100,g=.01,Bnorm=21,eb=.01,exitNorm2=F*g*g/2,vnorm=F*g,den=Lambda-Bnorm-vnorm-eb,schur=exitNorm2/den,scalar=-exitNorm2/(4*Lambda),scalarResidual=exitNorm2*(Bnorm+vnorm+eb)/(4*Lambda*den);A(schur<.00003143/2&&scalarResidual<.00003143/10);
output.perturbation={Lambda,g,Bnorm,eb,exitNorm2,vnorm,schur,scalar,scalarResidual,priorCodeBandGap:19.0569,priorMinimumLevelSpacing:0.000031436};console.log(JSON.stringify(output,null,2));
