// node extra.js > extra_results.json
function extra(){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")},R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),norm=x=>Math.sqrt(dot(x,x));
function eig(A){let n=A.length;A=A.map(r=>r.slice());for(let it=0;it<60;it++){let m=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let v=A[p][q];m=Math.max(m,Math.abs(v));if(Math.abs(v)<1e-13)continue;let th=.5*Math.atan2(2*v,A[q][q]-A[p][p]),c=Math.cos(th),s=Math.sin(th),a=A[p][p],b=A[q][q];for(let i=0;i<n;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[p][i]=A[i][p]=c*x-s*y;A[q][i]=A[i][q]=s*x+c*y}A[p][p]=c*c*a-2*s*c*v+s*s*b;A[q][q]=s*s*a+2*s*c*v+c*c*b;A[p][q]=A[q][p]=0}if(m<1e-12)break}return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
let checks=[];
for(let n=2;n<=7;n++){let N=2*n,states=[],flux=[];function rec(bits,E,j,energy){if(j===N){if(E===0){states.push(bits);flux.push(energy)}return}for(let o of [0,1]){let F=E+2*o-1;if(Math.abs(F)<=2)rec(bits|(o<<j),F,j+1,energy+F*F)}}rec(0,0,0,0);
let idx=new Map(states.map((x,i)=>[x,i])),D=states.length;
for(let a of [0,.08,.16,.24]){let links=states.map(x=>{let row=[];for(let j=0;j<N-1;j++){if(!(((x>>j)^(x>>(j+1)))&1))continue;let y=idx.get(x^(3<<j));if(y!==undefined)row.push([y,j%2?1:a])}return row}),apply=x=>x.map((v,i)=>.25*flux[i]*v-sum(links[i].map(([j,t])=>t*x[j])));
 // independent full-basis Lanczos with two-pass reorthogonalization; exact full basis for smaller sizes.
let x=R(D).map(i=>Math.sin(1.731*(i+1))+.4*Math.cos(.71*(i+1))),s=norm(x);x=x.map(v=>v/s);
let Q=[],alpha=[],beta=[],prev=0,limit=Math.min(D,100);
for(let it=0;it<limit;it++){Q.push(x);let y=apply(x),a=dot(x,y);alpha.push(a);for(let pass=0;pass<2;pass++)for(let q of Q){let v=dot(q,y);for(let i=0;i<D;i++)y[i]-=v*q[i]}let b=norm(y);if(b<1e-11||it===limit-1)break;beta.push(b);x=y.map(v=>v/b)}
let T=R(alpha.length).map(i=>R(alpha.length).map(j=>i===j?alpha[i]:Math.abs(i-j)===1?beta[Math.min(i,j)]:0));let ev=eig(T);
let ev2=null;if(D<=162){let A=R(D).map(i=>R(D).map(j=>i===j?.25*flux[i]:-sum(links[i].filter(e=>e[0]===j).map(e=>e[1]))));ev2=eig(A);assert(Math.abs(ev2[0]-ev[0])<1e-9);if(a>0)assert(Math.abs(ev2[1]-ev[1])<1e-9)}
// a=0 degeneracy: scalar Krylov can see each distinct eigenvalue just once, so do not label its second Ritz value as E1.
checks.push({n,a,dim:D,krylov:alpha.length,levels:a===0?(ev2?ev2.slice(0,3):null):ev.slice(0,3),independent_full_diagonalization:ev2?ev2.slice(0,3):null,gap:a===0?0:ev[1]-ev[0],hard_gap:a===0?(ev2?ev2[2]-ev2[0]:null):ev[2]-ev[0]});
}}
 // Clifford algebra product in dimension four, complex coefficients represented as re/im.
function cmul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
function prod(a,b){let c=R(16).map(()=>[0,0]);for(let i=0;i<16;i++)for(let j=0;j<16;j++){let sign=1;for(let k=0;k<4;k++)if(i&(1<<k))for(let l=0;l<k;l++)if(j&(1<<l))sign=-sign;let [x,y]=cmul(a[i],b[j]);c[i^j][0]+=sign*x;c[i^j][1]+=sign*y}return c}
function rot(j,t){let a=R(16).map(()=>[0,0]);a[0]=[Math.cos(t),0];a[1<<j]=[0,-Math.sin(t)];return a}
let clock=[];for(let eps of [.2,.1,.05,.025,.0125]){let v=[1.2,.7,-.4,.9].map(x=>eps*x),U=rot(3,v[3]);for(let j=2;j>=0;j--)U=prod(prod(rot(j,v[j]/2),U),rot(j,v[j]/2));let scalar=v.reduce((s,x)=>s*Math.cos(x),1),w=Math.acos(scalar),coeff=R(4).map(i=>Math.sin(v[i])*v.slice(i+1).reduce((s,x)=>s*Math.cos(x),1));assert(Math.abs(U[0][0]-scalar)<1e-13);for(let j=0;j<4;j++)assert(Math.abs(U[1<<j][1]+coeff[j])<1e-13);assert(U.every((c,i)=>i===0||[1,2,4,8].includes(i)||Math.hypot(...c)<1e-13));let deriv=v.map((x,i)=>Math.sin(x)*v.reduce((s,y,j)=>s*(i===j?1:Math.cos(y)),1)/Math.sin(w));let defect=1-dot(deriv,deriv);let weights=R(16).map(mask=>v.reduce((s,x,i)=>s*(mask&(1<<i)?Math.sin(x)**2:Math.cos(x)**2),1)),multi=sum(weights.filter((_,i)=>i&&(i&(i-1))));assert(Math.abs(defect-multi/(1-weights[0]))<1e-12);
clock.push({eps,omega:w,normalized_velocity:deriv.slice(0,3),clock_response:deriv[3],defect,defect_over_eps2:defect/eps**2})}
return {checks,clock}
}
console.log(JSON.stringify(extra(),null,2));
