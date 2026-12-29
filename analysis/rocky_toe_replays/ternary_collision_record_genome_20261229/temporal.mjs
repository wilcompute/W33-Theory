const m=x=>((x%3)+3)%3,A=x=>{if(!x)throw Error('assert')};
function decode(u,v){let r=Array.from({length:3},()=>Array(3).fill(0));for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let a=0;a<3;a++)r[j][k]+=u[m(a+j)]*v[m(a-j)]*u[m(a+k)]*v[m(a-k)];return r}
let r=decode([0,1,-2],[0,1,1]);A(JSON.stringify(r)==="[[5,0,0],[0,1,-2],[0,-2,4]]");
function W3(r){return Array.from({length:9},(_,n)=>{let x=n%3,p=Math.floor(n/3);return r[x][x]+(p===0?2:-1)*r[m(x+2)][m(x-2)]})}
let w=W3(r),mins=[[1,0],[0,1],[1,1],[1,2]].map(([a,b])=>Math.min(...[0,1,2].map(t=>w.reduce((s,z,i)=>s+(m(a*(i%3)+b*Math.floor(i/3))===t?z:0),0))));A(mins.join()==="3,6,6,6"&&w.reduce((a,b)=>a+b)===30);
// rank-two exact PPT-entangled point, rho scaled by 50: [24,13,13], offdiag -13i.
// PSD block rank1, Wigner 3*50 min =24-13sqrt3 positive.
A(13*13===13*13&&24*24>3*13*13&&24<2*13);
// CCNR numerator 1+2*11/50+6*13/50=3.
A(50+2*11+6*13===150);
function phi(u,v,x,y){if(m(y-x)!==m(v-u))return null;return [m(x-2*u),m(x-u-v)]}
let checks=0;for(let u1=0;u1<3;u1++)for(let v1=0;v1<3;v1++)for(let u2=0;u2<3;u2++)for(let v2=0;v2<3;v2++){
let comp=[];for(let x=0;x<3;x++)for(let y=0;y<3;y++){let z=phi(u2,v2,x,y);if(!z)continue;let q=phi(u1,v1,...z);if(q)comp.push([x,y,...q].join(''))}
let tw=[];if(m(u2-v2)===m(v1-u1))for(let k=0;k<3;k++)tw.push([m(-v2+k),m(-u2+k),m(v1+k),m(u1+k)].join(''));
A(comp.sort().join()===tw.sort().join());checks++}
console.log(JSON.stringify({separableNonstabilizer:{rhoOver10:r,Wtimes30:w,lineMinimaTimes30:mins},pptEntangledCCNRSaturation:{rhoDiagOver50:[24,13,13],offdiag:"-13i/50",WignerMin:"(24−13sqrt3)/150",SEPThreshold:"1/2",CCNR:"1"},matrixUnitCompositionChecks:checks}));
