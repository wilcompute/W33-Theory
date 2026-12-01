function addendum(){
const mod=x=>((x%3)+3)%3,sum=a=>a.reduce((s,x)=>s+x,0),wt=a=>a.filter(Boolean).length,assert=(a,m)=>{if(!a)throw Error(m)},dot=(a,b)=>mod(sum(a.map((x,i)=>x*b[i]))),tup=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
const g=[2,0,1,2,1,1],C=tup(6).map(v=>Array.from({length:11},(_,i)=>mod(sum(v.map((x,j)=>x*(g[i-j]||0)))))),D=C.filter(x=>mod(sum(x))===0),R=C.filter(x=>mod(sum(x))===2&&wt(x)===5);
const hist=new Map;for(const a of R)for(const b of R){const x=a.map((v,i)=>mod(v-b[i])),k=x.join("");hist.set(k,(hist.get(k)||0)+1)}const difference={};for(const d of D){const k=`${wt(d)}:${hist.get(d.join(""))||0}`;difference[k]=(difference[k]||0)+1}assert(hist.size===D.length,"full dual");
const f=x=>(484*x-49)*(484*x-1)/(435*483);assert(Math.abs(f(1)-1)<1e-15&&f(49/484)===0&&f(1/484)===0,"projector");
function rank(M){M=M.map(r=>r.slice());let j=0;for(let i=0;i<M[0].length&&j<M.length;i++){let k=M.findIndex((r,l)=>l>=j&&r[i]);if(k<0)continue;[M[j],M[k]]=[M[k],M[j]];if(M[j][i]===2)M[j]=M[j].map(v=>2*v%3);for(let k=0;k<M.length;k++)if(k!==j&&M[k][i]){let a=M[k][i];M[k]=M[k].map((v,l)=>mod(v-a*M[j][l]))}j++}return j}
const dbase=[];for(const x of D)if(rank([...dbase,x])>dbase.length)dbase.push(x);
const xchecks=[...dbase.map(x=>[...x,0,0,0,0]),...Array.from({length:3},(_,i)=>[...Array(11).fill(0),...Array.from({length:4},(_,j)=>j===i?1:j===3?2:0)])],zchecks=[...dbase.map(x=>[...x,0,0,0,0]),[...Array(11).fill(2),...Array(4).fill(2)]];
assert(rank(xchecks)===8&&rank(zchecks)===6&&xchecks.every(x=>zchecks.every(z=>dot(x,z)===0)),"CSS");
let hx=Array(16).fill(0),hz=Array(16).fill(0);for(const x of C)for(const e of tup(4))if(mod(sum(e))===2*mod(sum(x))%3&&mod(sum(x))===2)hx[wt(x)+wt(e)]++;
for(const z of C)for(let a=0;a<3;a++)if(mod(sum(z)+a)===1)hz[wt(z)+(a?4:0)]++;
assert(hx.findIndex(Boolean)===6&&hz.findIndex(Boolean)===4,"asymmetric distances");
const pi=Math.PI,ac=[19,16,10,4,1],clock=[];
for(const N of [3,5,9,17,33,65,129]){let v=Array.from({length:N},(_,i)=>Math.sqrt(2/(N+1))*Math.sin(pi*(i+1)/(N+1)));const mul=x=>x.map((_,i)=>sum(Array.from({length:9},(_,k)=>{let j=i+k-4;return j>=0&&j<N?ac[Math.abs(k-4)]*x[j]/81:0})));let s=sum(mul(v).map((x,i)=>x*v[i]));for(let k=0;k<5000;k++){let w=mul(v),norm=Math.sqrt(sum(w.map(x=>x*x)));v=w.map(x=>x/norm)}let w=mul(v),ray=sum(w.map((x,i)=>x*v[i])),upper=Math.max(...w.map((x,i)=>x/v[i]));clock.push({N,sine_F:s,optimal_rayleigh_lower:ray,optimal_Perron_upper:upper,improvement:ray-s,universal_infidelity_lower:32/81*(1-Math.cos(pi/(N+1)))})}
return {difference_histogram:difference,syndrome_filter:{squared_eigenvalues:["1","49/484","1/484"],gap:"435/484",projector:"f(A_X^* A_X) f(A_Z^* A_Z), f(x)=(484x-49)(484x-1)/(435*483)"},gauge_dressed:{X_checks:xchecks,Z_checks:zchecks,parameters:[15,1,4],dX:6,dZ:4,X_min_count:hx[6],Z_min_count:hz[4],X_coset_weight_enum:hx,Z_coset_weight_enum:hz},clock_optimization:clock}
}
console.log(JSON.stringify(addendum(),null,2));
