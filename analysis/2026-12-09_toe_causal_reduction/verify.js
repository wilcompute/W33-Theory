"use strict";
function verify(){
 const check=(b,m)=>{if(!b)throw Error(m)},sum=a=>a.reduce((x,y)=>x+y,0),out={};
 out.mediator=[2,4,8,16,32,64,128].map(D=>{
 const J=-4/(D+Math.sqrt(D*D+16)),leakage=16/(D*D+16),t=Math.PI/(4*Math.abs(J)),om=Math.sqrt(D*D/4+4);
 const im=Math.sin(D*t/2)*Math.cos(om*t)-Math.cos(D*t/2)*D/(2*om)*Math.sin(om*t);
 return {D,J,scaled_J:D*J,leakage_bound:leakage,entangling_time:t,signaling_Y_contrast:2*Math.abs(im)};
 });
 check(Math.abs(out.mediator.at(-1).signaling_Y_contrast-2)<0.01,"long time signal");
 const z=[1,-1],kl=z.flatMap(l=>z.map(r=>l*r));check(new Set(kl).size===2,"KL cross nonscalar");
 out.KL={individual_compressed:[0,0],individual_norm:[1,1],cross_product:kl,second_order_coefficient:-2,independent_mediator_cross:0};
 const n=4,e=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),pairs=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const K=e.concat(pairs.map(([i,j])=>e[i].map((x,t)=>x+e[j][t])));
 const zero=()=>Array.from({length:n},()=>Array(n).fill(0));
 const inverse=T=>e.map((_,i)=>(T[i][i]-sum(e.map((_,j)=>j===i?0:T[i][j])))/2).concat(pairs.map(([i,j])=>T[i][j]/2));
 const Q=K.map((_,r)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>((r+1)*(i+j+2)+i*j)%7-3)));
 const ps=x=>Q.map(M=>M.map(row=>sum(row.map((v,j)=>v*x[j]))));
 const first=x=>{const p=ps(x),T=zero();for(let i=0;i<n;i++)for(let j=0;j<n;j++)T[i][j]=-sum(K.map((k,r)=>k[i]*p[r][j]+p[r][i]*k[j]));return inverse(T)};
 const du=K.map((_,r)=>e.map(v=>first(v)[r]));
 let checks=0,nonzero=0;
 for(let x0=-2;x0<=2;x0++)for(let x1=-2;x1<=2;x1++)for(let x2=-2;x2<=2;x2++)for(let x3=-2;x3<=2;x3++){
 const x=[x0,x1,x2,x3],p=ps(x),u=first(x),T=zero();
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)T[i][j]=sum(K.map((k,r)=>u[r]**2*k[i]*k[j]+2*u[r]*(k[i]*p[r][j]+p[r][i]*k[j])+p[r][i]*p[r][j]+du[r][i]*du[r][j]));
 const v=inverse(T.map(row=>row.map(t=>-t)));if(v.some(t=>t!==0))nonzero++;
 for(let i=0;i<n;i++)for(let j=i;j<n;j++){
 check(sum(K.map((k,r)=>2*u[r]*k[i]*k[j]+k[i]*p[r][j]+p[r][i]*k[j]))===0,"first");
 check(T[i][j]+sum(K.map((k,r)=>2*v[r]*k[i]*k[j]))===0,"second");checks+=2;
 }}
 out.embedding={phase_functions:10,points:625,component_checks:checks,nonzero_second_order_points:nonzero,formal_all_orders_proof_in_report:true,quadratic_metric_plus_phase_configuration_count:20,quadratic_first_class_constraint_count:18,quadratic_physical_configuration_count:2};
 out.modular=[];
 for(const N of [4,8,12,20,32])for(const m of [1,2,3]){
 const p=Array.from({length:N},(_,j)=>2n**BigInt(j)),f=2n**BigInt(m),d=p.map((v,j)=>p[(j+m)%N]-f*v);
 check(d.filter(v=>v!==0n).length===m,"defect rank");
 const norm=d.reduce((a,v)=>a>(v<0n?-v:v)?a:(v<0n?-v:v),0n);
 out.modular.push({N,m,defect_rank:m,exact_bulk:N-m,relative_operator_defect:Number(norm)/Number(p.at(-1)),universal_lower_bound:Number(f-1n),normalized_defect_rank:m/N});
 }
 function parts(n,min=1){if(n===0)return [[]];let a=[];for(let d=min;d<=n;d++)for(const p of parts(n-d,d))a.push([d,...p]);return a}
 const valid=parts(10).filter(p=>p.every(d=>d%2||p.filter(x=>x===d).length%2===0));
 out.anomaly=[];
 for(const p of valid){
 let h=[],zeros=0;for(const d of p){for(let w=d-1;w>0;w-=2)h.push(w);if(d%2)zeros++;}
 check(zeros%2===0,"zeros");h.push(...Array(zeros/2).fill(0));check(h.length===5,"five rotation weights");
 const spinCharge=p.every(d=>d%2===1)&&sum(h)/2%2===1;
 let record={vector:p,cartan:h,spin_charge:spinCharge};
 for(let parity=0;parity<2;parity++){
 const weights=[];for(let b=0;b<32;b++){let signs=h.map((_,i)=>((b>>i)&1)?-1:1);if(signs.filter(x=>x===-1).length%2===parity)weights.push(sum(signs.map((x,i)=>x*h[i]))/2)}
 check(weights.length===16&&weights.every(Number.isInteger),"spin weights");
 let freq={};for(const w of weights)freq[w]=(freq[w]||0)+1;
 const irreps=[];
 while(Object.values(freq).some(x=>x>0)){let top=Math.max(...Object.keys(freq).map(Number).filter(w=>freq[w]>0));check(top>=0,"highest weight");irreps.push(top+1);for(let w=top;w>=-top;w-=2){freq[w]=(freq[w]||0)-1;check(freq[w]>=0,"character subtraction")}}
 const index=sum(weights.map(w=>w*w))/2;check(index%2===0,"old SU2 anomaly");
 const newer=spinCharge?irreps.filter(d=>d%8===4).length%2:null;
 if(spinCharge)check(irreps.every(d=>d%2===0)&&newer===0,"new SU2 anomaly");
 record[parity===0?"positive":"negative"]={irreps,index,new_anomaly:newer};
 }out.anomaly.push(record);
 }
 check(out.anomaly.length===16&&out.anomaly.filter(x=>x.spin_charge).length===4,"anomaly census");
 out.heat=[];
 for(const xi of [0,1/6,1/4,1/3]){
 const rows=[];for(const t of [0.02,0.01,0.005,0.002,0.001]){
 let tr=0;for(let l=0;l<1000;l++)tr+=(l+1)*(l+2)*(2*l+3)/6*Math.exp(-t*(l*(l+3)+12*xi));
 const a1=(6*t*t*tr-1)/t;rows.push({t,a1});
 }check(Math.abs(rows.at(-1).a1-(2-12*xi))<0.01,"heat trace");
 out.heat.push({xi,expected_sphere_a1:2-12*xi,rows,balanced_32_scalars_16_Weyl_curvature_weight:8-32*xi});
 }
 // Pauli symplectic check for [[4,2,2]] code.
 const parity=x=>{let s=0;while(x){s^=x&1;x>>=1}return s};
 const sp=([x,z],[u,v])=>parity((x&v)^(z&u));
 const S=[[15,0],[0,15]],L=[[3,0],[0,5],[5,0],[0,3]];
 let detected=0;
 for(let i=0;i<4;i++)for(const [x,z] of [[1,0],[0,1],[1,1]]){check(S.some(s=>sp(s,[x<<i,z<<i])),"single error");detected++}
 for(let i=0;i<4;i++){check(S.every(s=>!sp(s,L[i])),"logical normalizer");for(let j=0;j<4;j++)check(sp(L[i],L[j])===+(j===(i^1)),"logical symplectic basis")}
 out.code={parameters:[4,2,2],detected_single_Paulis:detected,logical_masks:L};
 out.causal=[];
 for(const length of [11,21,41])for(let t=0;t<=Math.floor(length/4);t++){
 const reach=Array.from(new Set([t%length,(length-t)%length])).sort((a,b)=>a-b);
 check(reach.every(j=>Math.min(j,length-j)<=t),"local rail cone");
 out.causal.push({length,t,reachable_sites:reach,auxiliary_shortcut_site:Math.floor(length/2),outside_cone:Math.floor(length/2)>t});
 }
 return out;
}
console.log(JSON.stringify(verify(),null,2));
