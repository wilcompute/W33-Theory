"use strict";
const calc=function calc(){
 const m=x=>(x%3+3)%3,zero=(r,c)=>Array.from({length:r},()=>Array(c).fill(0)),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),mul=(A,B)=>A.map(r=>T(B).map(c=>m(r.reduce((s,x,i)=>s+x*c[i],0)))),eye=n=>zero(n,n).map((r,i)=>(r[i]=1,r));
 function rref(A){let b=A.map(r=>r.map(m)),p=[];for(let j=0;j<b[0].length;j++){let i=p.length,k=b.findIndex((r,k)=>k>=i&&r[j]);if(k<0)continue;[b[i],b[k]]=[b[k],b[i]];let a=b[i][j];b[i]=b[i].map(x=>m(x*a));for(let k=0;k<b.length;k++)if(k!==i){let c=b[k][j];b[k]=b[k].map((x,h)=>m(x-c*b[i][h]))}p.push(j)}return [b,p]}
 const rank=A=>rref(A)[1].length;
 function inverse(A){let n=A.length,[B,p]=rref(A.map((r,i)=>r.concat(eye(n)[i])));if(p.length!==n||p.some((x,i)=>x!==i))throw Error("singular");return B.map(r=>r.slice(n))}
 const equal=(A,B)=>JSON.stringify(A)===JSON.stringify(B),assert=(x,msg)=>{if(!x)throw Error(msg)};
 const L=3,v=(x,y)=>((x+L)%L)*L+(y+L)%L,edge=(x,y,a)=>2*v(x,y)+a;let ends=[],faces=[];
 for(let x=0;x<L;x++)for(let y=0;y<L;y++){ends.push([v(x,y),v(x+1,y)],[v(x,y),v(x,y+1)]);let r=Array(18).fill(0);for(const [e,s] of [[edge(x,y,0),1],[edge(x+1,y,1),1],[edge(x,y+1,0),-1],[edge(x,y,1),-1]])r[e]=m(s);faces.push(r)}
 const inc=(ends,n)=>{let A=zero(n,ends.length);ends.forEach(([a,b],j)=>{A[a][j]=m(-1);A[b][j]=1});return A};
 let X=inc(ends,9),Z=faces;
 const stat=(X,Z)=>{assert(mul(X,T(Z)).every(r=>r.every(x=>!x)),"chain");let x=rank(X),z=rank(Z);return {n:X[0].length,rankX:x,rankZ:z,k:X[0].length-x-z}}
 const base=stat(X,Z);assert(base.k===2,"torus");
 // Homological logical X/Z bases by canonical loops and transverse cocycles.
 let LX=zero(2,18),LZ=zero(2,18);
 for(let i=0;i<L;i++){LZ[0][edge(i,0,0)]=1;LZ[1][edge(0,i,1)]=1;LX[0][edge(0,i,0)]=1;LX[1][edge(i,0,1)]=1}
 assert(equal(mul(LX,T(LZ)),eye(2)),"logical pairing");
 assert(mul(X,T(LZ)).every(r=>r.every(x=>!x))&&mul(LX,T(Z)).every(r=>r.every(x=>!x)),"logical cycle");
 let ops=[];
 function transform(X,Z,LX,LZ,C,anc){const n=C.length-1,extend=A=>A.map(r=>r.concat(0));const x=extend(X),z=extend(Z);(anc==="X"?x:z).push(eye(n+1)[n]);const Xi=T(C),Zi=inverse(C);return [mul(x,Xi),mul(z,Zi),mul(extend(LX),Xi),mul(extend(LZ),Zi)]}
 function sameSpan(A,B){return rank(A)===rank(B)&&rank(A.concat(B))===rank(A)}
 // Edge 0 (0,0)->(1,0) subdivided with new vertex 9, ancilla |+>.
 let n=18,C=eye(n+1);C[0][n]=1;C[n][n]=2;
 let [xx,zz,lx,lz]=transform(X,Z,LX,LZ,C,"X");
 let en=ends.map(r=>r.slice());en[0]=[en[0][0],9];en.push([9,ends[0][1]]);
 let xf=inc(en,10),zf=Z.map(r=>r.concat(r[0]));
 assert(sameSpan(xx,xf)&&sameSpan(zz,zf),"subdivide spans");
 assert(equal(mul(lx,T(lz)),eye(2)),"subdivision logical");
 ops.push({move:"edge subdivision",ancilla:"plus",controlled_additions:1,local_inversion:1,stats:stat(xf,zf),logical_pairing:mul(lx,T(lz))});
 // Split original face (0,0) along diagonal u=(0,0) to w=(1,1),
 // path edge0 + new subdividing edge + edge(1,0,1).
 let path=[0,18,edge(1,0,1)];n=19;C=eye(n+1);for(let e of path)C[n][e]=1;
 let [x2,z2,lx2,lz2]=transform(xf,zf,lx,lz,C,"Z");
 en.push([v(0,0),v(1,1)]);let xg=inc(en,10);let zfirst=Array(20).fill(0);for(let e of path)zfirst[e]=1;zfirst[19]=2;
 let old=zf[0].concat(0),zsecond=old.map((x,i)=>m(x-zfirst[i])),zg=[zfirst,zsecond,...zf.slice(1).map(r=>r.concat(0))];
 assert(sameSpan(x2,xg)&&sameSpan(z2,zg),"face split spans");assert(equal(mul(lx2,T(lz2)),eye(2)),"face split pairing");
 assert(mul(xg,T(lz2)).every(r=>r.every(x=>!x))&&mul(lx2,T(zg)).every(r=>r.every(x=>!x)),"logical cycles");
 ops.push({move:"face split",ancilla:"zero",controlled_additions:path.length,stats:stat(xg,zg),logical_pairing:mul(lx2,T(lz2))});
 return {base,ops,logicalX:lx2,logicalZ:lz2,refinedX:xg,refinedZ:zg,scope:"Exact F3 stabilizer row-span equivalence and logical symplectic pairings for local D(Z3) toric code cell moves, not E8 invertible chiral sector or interacting native RG."}
};
console.log(JSON.stringify(calc(),null,2));
