"use strict";
function verify(){
 const ck=(b,m)=>{if(!b)throw Error(m)},sum=a=>a.reduce((x,y)=>x+y,0),out={};
 let dp=new Map([[0,1]]);const steps=Array.from({length:5},(_,i)=>33**i);
 for(let b=0;b<32;b++){const w=sum(steps.map((s,i)=>s*((b>>i&1)?1:-1)));const next=new Map(dp);for(const [k,v] of dp)next.set(k+w,(next.get(k+w)||0)+v);dp=next}
 const rows=[];for(let [k,c] of dp){let x=[];for(let i=0;i<5;i++){let v=((k+16)%33+33)%33-16;x.push(v);k=(k-v)/33}if(x[4]<0||x.some((v,i)=>i&&x[i-1]<v))continue;let b=sum(x.map((v,i)=>v*v+2*[9,7,5,3,1][i]*v)),y=x.slice(1).concat(x[4]%2),d=sum(y.map((v,i)=>v*v+2*[8,6,4,2,0][i]*v));rows.push({x,c,b,d,E:(d-b)/4})}
 rows.sort((a,b)=>a.E-b.E);ck(rows[0].b===544&&rows[0].c===1&&rows[1].E===-121.5,"Casimir");ck(dp.size===140673&&sum([...dp.values()])===2**32,"weights");
 out.exchange={weights:dp.size,dominant:rows.length,ground:-136,first:-127,other_irrep_lower:rows[1].E,top_bounds:rows.slice(0,5),vector_matrix_element_squared:13.6,bond_ground_second_order:-18496/180,first_order_band_min_slope:-81.6,linear_band_zero_estimate:9/81.6};
 const pop=x=>{let c=0;while(x){x&=x-1;c++}return c},code=[],g=(1<<11)|(1<<9)|(1<<7)|(1<<6)|(1<<5)|(1<<1)|1;
 for(let m=0;m<4096;m++){let x=0;for(let j=0;j<12;j++)if(m>>j&1)x^=g<<j;code.push(x|(pop(x)%2<<23))}
 const oct=code.filter(x=>pop(x)===8);ck(oct.length===759,"octads");
 const comb=(a,k)=>{if(!k)return [0];let r=[];for(let i=0;i<=a.length-k;i++)for(const s of comb(a.slice(i+1),k-1))r.push(s|(1<<a[i]));return r};
 const contained=new Set();for(const o of oct)for(const s of comb(Array.from({length:24},(_,i)=>i).filter(i=>o>>i&1),6))contained.add(s);
 const six=comb(Array.from({length:24},(_,i)=>i),6);ck(contained.size===21252&&six.length===134596,"sixsets");
 out.golay={sixsets:{total:six.length,contained:contained.size,not_contained:six.length-contained.size},codes:[]};
 for(const S of [...Array.from({length:5},(_,i)=>(1<<(i+1))-1),[...contained][0],six.find(s=>!contained.has(s))]){
 let t=pop(S),C=code.filter(x=>!(x&S)),cos=new Map();for(const c of code){let l=c&S,w=pop(c&~S);if(!cos.has(l)||w<cos.get(l))cos.set(l,w)}
 let d=Math.min(...[...cos].filter(([k])=>k).map(([k,v])=>v)),min=code.filter(x=>(x&S)&&pop(x&~S)===d);ck(C.length===2**(12-t)&&cos.size===2**t,"CSS");out.golay.codes.push({mask:S,t,n:24-t,k:t,d,minimum_representatives:min.length,minimum_logical_labels:new Set(min.map(x=>x&S)).size});}
 const S=15,blocks=oct.filter(o=>(o&S)===S).map(o=>o^S);ck(blocks.length===5&&blocks.reduce((a,b)=>a|b,0)===(2**24-1)^S&&blocks.every((a,i)=>blocks.every((b,j)=>i===j||!(a&b))),"sextet");
 out.golay.tetrad={erased:S,complement_blocks:blocks,same_label:S,octad_intersection_counts:Array.from({length:5},(_,j)=>oct.filter(o=>pop(o&S)===j).length)};
 const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),zero=(n,m)=>Array.from({length:n},()=>Array(m).fill(0)),tr=A=>sum(A.map((r,i)=>r[i])),T=A=>A[0].map((_,j)=>A.map(r=>r[j])),M=(A,B)=>A.map(r=>T(B).map(c=>sum(r.map((v,i)=>v*c[i])))),add=(A,B,s=1)=>A.map((r,i)=>r.map((x,j)=>x+s*B[i][j])),scale=(A,s)=>A.map(r=>r.map(x=>x*s)),eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>Math.abs(v-B[i][j])<1e-8)),dot=(A,B)=>sum(A.map((r,i)=>sum(r.map((v,j)=>v*B[i][j]))));
 const I=eye(3),basis=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++){let a=zero(3,3);a[i][j]=a[j][i]=1;basis.push(a)}
 let modes=0,checks=0;
 for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++){
 let p=[x,y,z],p2=sum(p.map(x=>x*x));if(!p2)continue;modes++;
 let J=[[0,-z,y],[z,0,-x],[-y,x,0]],C=add(scale(I,p2),p.map(a=>p.map(b=>a*b)),-1);
 let R=h=>M(M(J,h),T(J)),B=h=>scale(add(M(J,h),M(h,J),-1),.5),P=scale(C,1/p2),TT=h=>{let a=M(M(P,h),P);return add(a,scale(P,tr(a)/2),-1)};
 ck(eq(B(C),zero(3,3)),"scalar gauge");for(let i=0;i<3;i++)ck(eq(R(p.map((a,j)=>p.map((b,k)=>a*(k===i)+b*(j===i)))),zero(3,3)),"vector gauge");
 for(const h of basis){let a=TT(h);ck(eq(R(a),scale(a,-p2)),"TT R");ck(eq(B(B(a)),scale(a,-p2)),"B²");ck(eq(R(B(a)),B(R(a))),"commute");checks+=3}
 for(const h of basis)for(const k of basis){ck(Math.abs(dot(R(h),B(k))-dot(R(TT(h)),B(TT(k))))<1e-7,"local bracket");checks++}
 }
 out.curvature={modes,checks,curvature_only_H_exponent:3,ADM_exponent:1,physical_modes:2,bracket_polynomial_degree:3};
 const mod=(a,n)=>((a%n)+n)%n,an=(n,q)=>{let s=sum(q),c=sum(q.map(v=>v**3));return {n,linear:s,cubic:c,linear_residue:mod(2*s,n),cubic_residue:mod((n*n+3*n+2)*c,6*n)}};
 const full=[...Array(48).fill(1),...Array(30).fill(-2),...Array(3).fill(4)];
 out.anomaly={U1:{linear:sum(full),cubic:sum(full.map(x=>x**3))},actualZ9:an(9,full),actualZ9light:an(9,full.slice(0,48)),pullbackZ9:an(9,Array(48).fill(3)),residualZ4:an(4,full.slice(0,48)),cyclic_extensions:[]};
 for(let m=1;m<=18;m++){let a=an(3*m,Array(48).fill(m));ck((a.cubic_residue===0&&a.linear_residue===0)===(m%3===0),"extension");out.anomaly.cyclic_extensions.push({m,pass:a.cubic_residue===0&&a.linear_residue===0})}
 ck(out.anomaly.U1.linear===0&&out.anomaly.U1.cubic===0,"U1");out.anomaly.mass={ten_charge:-2,scalar_charge:4,singlet_charge:4,singlet_operator_conjugate_scalar_count:2,unbroken_U1_subgroup_order:4,center_broken:true};
 const K=eye(4);for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)K.push(eye(4)[i].map((x,k)=>x+eye(4)[j][k]));
 const pairs=[];for(let i=0;i<4;i++)for(let j=i;j<4;j++)pairs.push([i,j]);
 function det(A){A=A.map(r=>r.map(BigInt));let s=1n,prev=1n,n=A.length;for(let k=0;k<n-1;k++){let i=k;while(i<n&&A[i][k]===0n)i++;if(i===n)return 0n;if(i!==k){[A[k],A[i]]=[A[i],A[k]];s=-s}let p=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let z=A[i][j]*p-A[i][k]*A[k][j];ck(z%prev===0n,"Bareiss");A[i][j]=z/prev}for(let i=k+1;i<n;i++)A[i][k]=0n;prev=p}return s*A[n-1][n-1]}
 const rhs=pairs.map(([i,j])=>BigInt(sum(K.map(k=>k[i]*k[j])))*10000n);let pos=0,solves=0;
 for(let trial=0;trial<20;trial++){let L=K.map((r,i)=>r.map((v,j)=>100*v+((trial*11+i*7+j*3)%5-2))),A=pairs.map(([i,j])=>L.map(k=>k[i]*k[j])),D=det(A);ck(D!==0n,"response");let nums=Array.from({length:10},(_,c)=>det(A.map((r,i)=>r.map((v,j)=>j===c?rhs[i]:v))));ck(nums.every(n=>n*D>0n),"positive");pos++;for(let i=0;i<10;i++){ck(A[i].reduce((s,x,j)=>s+BigInt(x)*nums[j],0n)===rhs[i]*D,"inverse");solves++}}
 out.metric_quotient={phase_channels:10,exact_finite_jet_tests:pos,distinct_phase_jets:5,component_checks:solves,amplitude_squared_positive:true,radial_derivative_omitted:true};
 return out;
}
console.log(JSON.stringify(verify(),null,2));
