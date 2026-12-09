function antiunitaries(data){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],scale=(a,x)=>a.map(v=>v*x),root=k=>[Math.cos(2*Math.PI*mod(k)/3),Math.sin(2*Math.PI*mod(k)/3)],abs=a=>Math.hypot(...a),diff=(a,b)=>abs(add(a,scale(b,-1))),xy=i=>[i%3,Math.floor(i/3)],index=x=>mod(x[0])+3*mod(x[1]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),vec=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3));
 const W=(v,u)=>{let out=Array.from({length:9},()=>[0,0]);for(let j=0;j<9;j++){let x=xy(j),q=v.slice(0,2),z=v.slice(2),phase=root(dot(z,x)+2*dot(z,q));out[index(x.map((x,i)=>x+q[i]))]=mul(phase,u[j]);}return out;};
 const basis=j=>Array.from({length:9},(_,i)=>[Number(i===j),0]),apply=(U,x)=>Array.from({length:9},(_,i)=>U.reduce((s,u,j)=>add(s,mul(u[i],x[j])),[0,0])),norm=u=>Math.sqrt(u.reduce((s,x)=>s+abs(x)**2,0)),inner=(u,v)=>u.reduce((s,x,i)=>add(s,mul(conj(x),v[i])),[0,0]);
 let rows=[];
 for(let {columns:C} of data.rows){
 let X=C.slice(0,2),Z=C.slice(2).map(c=>c.map(x=>mod(-x))),transform=v=>Array.from({length:4},(_,i)=>mod(C.reduce((s,c,j)=>s+c[i]*v[j],0)));
 let vacuum;for(let j=0;j<9;j++){let u=Array.from({length:9},()=>[0,0]);for(let a=0;a<3;a++)for(let b=0;b<3;b++){let v=Z[0].map((x,i)=>mod(a*x+b*Z[1][i])),w=W(v,basis(j));u=u.map((x,i)=>add(x,scale(w[i],1/9)));}let n=norm(u);if(n>1e-8){vacuum=u.map(x=>scale(x,1/n));break;}}ck(vacuum,"vacuum");
 let U=Array.from({length:9},(_,j)=>{let [a,b]=xy(j);return W(X[0].map((x,i)=>mod(a*x+b*X[1][i])),vacuum);});
 let orth=0,weyl=0,square=0;for(let i=0;i<9;i++)for(let j=0;j<9;j++)orth=Math.max(orth,diff(inner(U[i],U[j]),[Number(i===j),0]));
 for(let v of vec)for(let j=0;j<9;j++){let l=apply(U,W(v,basis(j)).map(conj)),r=W(transform(v),U[j]);for(let i=0;i<9;i++)weyl=Math.max(weyl,diff(l[i],r[i]));}
 for(let j=0;j<9;j++){let a=apply(U,U[j].map(conj)),b=basis(index(xy(j).map(x=>-x)));for(let i=0;i<9;i++)square=Math.max(square,diff(a[i],b[i]));}
 ck(Math.max(orth,weyl,square)<1e-12,"antiunitary");rows.push({orth,weyl,square});
 }
 return {antiunitaries:rows.length,weylBasisChecks:rows.length*81*9,maxOrthogonalityResidual:Math.max(...rows.map(x=>x.orth)),maxWeylResidual:Math.max(...rows.map(x=>x.weyl)),maxParitySquareResidual:Math.max(...rows.map(x=>x.square)),parityEigenmultiplicities:{plus:5,minus:4},rows};
}
const data=require('./reflection_intertwiners_results.json');console.log(JSON.stringify(antiunitaries(data),null,2));
