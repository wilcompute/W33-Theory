'use strict';
function exactMonadSymmetry(){
const assert=(x,m)=>{if(!x)throw Error(m||'fail')};
const B=[0,1,2,3,4,0],C=[0,1,4],K=[[7,2,6,8,9,7],[1,3,2,8,6,6],[8,9,5,5,5,4]];
function rank(p,z,a,b,d){const mod=x=>(x%p+p)%p;
let A=Array.from({length:90},()=>new Int16Array(45)),inv=[0];for(let i=1;i<p;i++){for(let j=1;j<p;j++)if(i*j%p===1){inv.push(j);break}}
for(let j=0;j<3;j++)for(let i=0;i<6;i++)for(let h=0;h<3;h++){
 let k=mod(B[i]-C[h])%5; // need proper mod5, not modp
 k=(B[i]-C[h]+5)%5;let l=(a*k+b)%5;
 let fac=K[h][i]*Math.pow(z,d[k])%p;
 A[(j*6+i)*5+l][36+j*3+h]=fac;
}
for(let j=0;j<3;j++)for(let i=0;i<6;i++)for(let h=0;h<6;h++){
 let k=(B[h]-C[j]+5)%5;
 A[(j*6+i)*5+k][h*6+i]=mod(A[(j*6+i)*5+k][h*6+i]-K[j][h]);
}
let r=0;for(let c=0;c<45;c++){let k=r;while(k<90&&!A[k][c])k++;if(k===90)continue;[A[r],A[k]]=[A[k],A[r]];let u=inv[A[r][c]%p];for(let l=c;l<45;l++)A[r][l]=A[r][l]*u%p;
for(let k=r+1;k<90;k++){let v=A[k][c];if(v)for(let l=c;l<45;l++)A[k][l]=mod(A[k][l]-v*A[r][l]);}r++;}return r;}
function root5(p){for(let z=2;z<p;z++)if(z**5%p===1)return z;}
let all=[];for(let a=1;a<=4;a++)for(let b=0;b<5;b++)for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let k=0;k<5;k++)all.push([a,b,[0,0,i,j,k]]);
let output=[];for(let p of [11,31,101]){let z=root5(p),survive=[];const counts={};for(const [a,b,d] of all){let r=rank(p,z,a,b,d);counts[r]=(counts[r]||0)+1;if(r<45) survive.push([a,b,d]);}
output.push({p,z,input:all.length,counts,surviving:survive});all=survive}
assert(all.length===1&&JSON.stringify(all[0])===JSON.stringify([1,0,[0,0,0,0,0]]),JSON.stringify(all));
return output;
}
function compareMetric(){
const target=[[0.013031091200716575,-0.010916651644638817,-0.023356076273478868],[-0.010916651644638817,0.520454757339879,0.7267579789126174],[-0.023356076273478868,0.7267579789126174,1.0880366901789795]], runs=[{"i":0,"m":1,"seed":1,"steps":0,"flat":true,"hym":2.6369352198779175,"gram":[[0.0001225239142303449,0.0000403411640796185,-0.00000631032778587275],[0.0000403411640796185,0.00024028479041910853,0.00019559097373043525],[-0.00000631032778587275,0.00019559097373043525,0.00037503547326639544]],"cos":[[1,-0.5296850869882906,-0.5146772038601505],[-0.5296850869882906,0.9999999999999999,0.022630075300099122],[-0.5146772038601505,0.022630075300099122,1.0000000000000002]],"kappa":[20.52721490320154,0.6963190228225529,0.3228874139497358]},{"i":1,"m":1,"seed":1,"steps":0,"flat":false,"hym":2.76817438864095,"gram":[[0.00012799267027012765,0.0000417500691422491,-0.000006281768820337106],[0.0000417500691422491,0.00025462306919180245,0.00020861073547494014],[-0.000006281768820337106,0.00020861073547494014,0.0003986332159240573]],"cos":[[0.9999999999999999,-0.5284238720949211,-0.5103635941024127],[-0.5284238720949211,1,0.01975681378911252],[-0.5103635941024127,0.01975681378911252,0.9999999999999999]],"kappa":[18.711044537403026,0.6390025672230218,0.2999372275294913]},{"i":2,"m":1,"seed":1,"steps":12,"flat":false,"hym":1.8076493725866813,"gram":[[0.0001287133090337622,0.00003539592335059075,-0.000009374087640306335],[0.00003539592335059075,0.000234611627678451,0.0001919686877957221],[-0.000009374087640306335,0.0001919686877957221,0.00038899382558251416]],"cos":[[0.9999999999999999,-0.5298652974416063,-0.5414924135211877],[-0.5298652974416063,1,0.03339344499548984],[-0.5414924135211877,0.03339344499548984,0.9999999999999998]],"kappa":[20.17080004330089,0.611530068108214,0.3351504049031367]},{"i":3,"m":2,"seed":1,"steps":12,"flat":false,"hym":1.5309246297463375,"gram":[[0.00012898834079956643,0.00003517824837062503,-0.000009011485901246867],[0.00003517824837062503,0.00023245999266938334,0.00018971296584421152],[-0.000009011485901246867,0.00018971296584421152,0.00038661887509405666]],"cos":[[0.9999999999999998,-0.530941422354161,-0.5439117211117926],[-0.530941422354161,0.9999999999999997,0.03427101301205716],[-0.5439117211117926,0.03427101301205716,1.0000000000000002]],"kappa":[20.444640964663183,0.6093672120147711,0.3382647051336575]},{"i":4,"m":2,"seed":2,"steps":12,"flat":false,"hym":1.5202834580770497,"gram":[[0.0001262535038657833,0.00003133065141605012,-0.000010135046765436413],[0.00003133065141605012,0.00021600983673240626,0.00016895136239078652],[-0.000010135046765436413,0.00016895136239078652,0.00035926807565744905]],"cos":[[1,-0.5516261670422065,-0.5635577698577116],[-0.5516261670422065,1,0.06651922877124831],[-0.5635577698577116,0.06651922877124831,1.0000000000000002]],"kappa":[23.251007222816146,0.6267073385849788,0.36960982363619244]},{"i":5,"m":3,"seed":1,"steps":12,"flat":false,"hym":1.311439053452083,"gram":[[0.00012443276000375313,0.00003198343626907907,-0.000010656082215603658],[0.00003198343626907907,0.00021672811182618602,0.0001716077016795631],[-0.000010656082215603658,0.0001716077016795631,0.0003598373384992584]],"cos":[[0.9999999999999998,-0.5448900009813316,-0.5591840750302687],[-0.5448900009813316,1,0.05932193288388273],[-0.5591840750302687,0.05932193288388273,1]],"kappa":[23.01534226580005,0.6462755373506205,0.3693826583446205]}];
function mat(f){return [0,1,2].map(i=>[0,1,2].map(j=>f(i,j)))}
function mul(a,b){return mat((i,j)=>[0,1,2].reduce((s,k)=>s+a[i][k]*b[k][j],0))}
function tr(a){return mat((i,j)=>a[j][i])}
function chol(a){let l=mat(()=>0);for(let i=0;i<3;i++)for(let j=0;j<=i;j++){let x=a[i][j];for(let k=0;k<j;k++)x-=l[i][k]*l[j][k];l[i][j]=i===j?Math.sqrt(x):x/l[j][j]}return l}
function invL(l){let r=mat(()=>0);for(let i=0;i<3;i++)for(let j=0;j<=i;j++){let x=j===i?1:0;for(let k=j;k<i;k++)x-=l[i][k]*r[k][j];r[i][j]=x/l[i][i]}return r}
function eig(a){a=a.map(r=>r.slice());for(let i=0;i<100;i++){let p=0,q=1;for(let j=0;j<3;j++)for(let k=j+1;k<3;k++)if(Math.abs(a[j][k])>Math.abs(a[p][q])){p=j;q=k}
let v=a[p][q];if(Math.abs(v)<1e-12*Math.max(...a.map((x,k)=>Math.abs(x[k]))))break;
let phi=Math.atan2(2*v,a[q][q]-a[p][p])/2,c=Math.cos(phi),s=Math.sin(phi),u=mat((i,j)=>i===j?1:0);u[p][p]=c;u[q][q]=c;u[p][q]=s;u[q][p]=-s;a=mul(mul(tr(u),a),u)}
return a.map((r,i)=>r[i]).sort((a,b)=>a-b);}
const results=runs.map(r=>{let l=chol(r.gram),b=invL(l),h=mul(mul(b,target),tr(b)),v=eig(h);let k=v[2]/v[0],c=2/(v[2]+v[0]);let mu=Math.max(Math.abs(r.cos[0][1]),Math.abs(r.cos[0][2]),Math.abs(r.cos[1][2]));
let amplitudeRatio=Math.max(...r.kappa)/Math.min(...r.kappa);
return {run:r.i,hym:r.hym,relativeEigenvalues:v,condition:k,optimalScalar:c,bestRelativeOperatorDistance:(k-1)/(k+1),minimumMultiplicativeFactor:Math.sqrt(k),maxOverlap:mu,orthogonalityOnlyConditionLower:(1+mu)/(1-mu),amplitudeEqualityConditionLower:amplitudeRatio**(2/3)}});
return results;
}
const metric=compareMetric(); const T=1.0523473310966764e-36*120544768459452208193553584314368;
for(const r of metric){r.commonCouplingLowerAtFixedMetric=T*r.relativeEigenvalues[2]**1.5;r.unitCouplingMetricViolationFactor=T**(2/3)*r.relativeEigenvalues[2];}
console.log(JSON.stringify({modularAutomorphisms:exactMonadSymmetry(),targetCubicScale:T,metric},null,2));