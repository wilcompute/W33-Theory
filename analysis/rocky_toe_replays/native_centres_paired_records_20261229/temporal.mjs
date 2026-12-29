/* Reconstruct static pair-map and phase readout on native four-qutrit flags. */
function main(){
const m=x=>(x%3+3)%3;
const labels=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const pairs=[];for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)pairs.push([a,b]);
const P=101;function mod(x){return (x%P+P)%P}function inv(a){let x=1;for(let j=0;j<P-2;j++)x=mod(x*a);return x}
function rank(A){A=A.map(r=>r.map(mod));let h=0;for(let c=0;c<A[0].length;c++){let t=A.findIndex((r,i)=>i>=h&&r[c]);if(t<0)continue;[A[h],A[t]]=[A[t],A[h]];let q=inv(A[h][c]);A[h]=A[h].map(v=>mod(v*q));for(let i=h+1;i<A.length;i++)if(A[i][c]){let q=A[i][c];A[i]=A[i].map((v,j)=>mod(v-q*A[h][j]))}h++}return h}
function check(ok,msg){if(!ok)throw Error(msg)}
function cw(i,a){let [x,y]=labels[i];return [a,m(a+x),m(a+y),m(a+x+y)]}
// Physical reduced-state coefficient matrix on matrix units; 3 times reduced density map.
function physicalRows(s){let rows=[];for(let pa of pairs){let E=[0,1,2,3].filter(a=>!pa.includes(a));let A=Array.from({length:81},()=>Array(s.length*s.length).fill(0));
 for(let ii=0;ii<s.length;ii++)for(let jj=0;jj<s.length;jj++)for(let a=0;a<3;a++)for(let b=0;b<3;b++){
   let u=cw(s[ii],a),v=cw(s[jj],b);
   if(E.every(k=>u[k]==v[k])){let r=3*u[pa[0]]+u[pa[1]],c=3*v[pa[0]]+v[pa[1]];A[9*r+c][ii*s.length+jj]++}
 }
 rows.push(...A)}
 return rows}
function groups(s){let gs=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++){if(!a&&!b)continue;let p=a&&b?[a,b]:a?[0,1]:[1,0];
for(let c=0;c<3;c++){let edges=[];for(let i of s){let [x,y]=labels[i];let j=3*m(x+a)+m(y+b);if(s.includes(j)&&m(p[0]*x+p[1]*y)==c)edges.push([i,j])}if(edges.length)gs.push(edges)}}return gs}
let cases=[],checkCount=0;
for(let a=0;a<9;a++)for(let b=a+1;b<9;b++){
 let s=Array.from({length:9},(_,i)=>i).filter(i=>i!==a&&i!==b),A=physicalRows(s),gs=groups(s);
 let diagRank=rank(A.map(r=>s.map((_,i)=>r[8*i])));
 let prob=rank(A.map(r=>s.slice(1).map((_,a)=>r.reduce((sum,v,k)=>{let i=Math.floor(k/7),j=k%7;return sum+v*(Number(i===a+1)+Number(j===a+1)-Number(i===0)-Number(j===0))},0))));
 let B=A.map(r=>s.slice(1).map((_,a)=>r.reduce((sum,v,k)=>sum+v*(Number(Math.floor(k/7)===a+1)-Number(k%7===a+1)),0)));
 let phase=rank(B),mixed=rank(A);
 let axial=labels[a][0]===labels[b][0]||labels[a][1]===labels[b][1];
 check(diagRank===7&&prob===6,"diagonal rank");check(phase===(axial?5:6),"phase rank");check(mixed===(axial?29:31),"mixed rank");
 let cuts=[];for(let k=1;k<64;k++){let v=new Set(s.slice(1).filter((_,i)=>k>>i&1));let ok=B.every(r=>r.reduce((sum,v_,i)=>sum+v_*Number(v.has(s[i+1])),0)===0);if(ok)cuts.push([...v]);}
 check(cuts.length===(axial?1:0),"cut count");
 for(let cut of cuts){let v=new Set(cut);for(let r of A){let h=[0,0,0];r.forEach((c,k)=>h[Number(v.has(s[Math.floor(k/7)]))-Number(v.has(s[k%7]))+1]+=c);check(h[0]===h[2],"exact t to -t reduced equality");checkCount++}}
 let signs=[];for(let cut of cuts){for(let centre of s){let v=new Set(cut),f=i=>Number(v.has(i))-Number(v.has(centre)),sat=s.filter(i=>i!==centre),E=-sat.reduce((q,i)=>q+f(i)**2,0);for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)E+=(f(sat[a])-f(sat[b]))**2;check(E===4||E===6,"positive signed hidden kinetic");signs.push(E)}}
 cases.push({signedHiddenKineticPerThetaSquared:signs,deleted:[a,b],class:axial?"axial":"diagonal",densityRank:mixed,probRank:prob,phaseRank:phase,tangentRank:prob+phase,hiddenCut:cuts[0]||null,nonemptyGroups:gs.length});
}
// For canonical axial deletion, reconstruct generic pure states from direct two-local sums.
const s=[2,3,4,5,6,7,8],gs=groups(s);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mu=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],sc=(a,t)=>a.map(x=>x*t),abs=a=>Math.hypot(...a),div=(a,b)=>sc(mu(a,cj(b)),1/abs(b)**2);
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b)
let seed=20261229;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}
let reconMax=0,minGap=1,ntr=0;
for(let trial=0;trial<256;trial++){
 let z=Array(9).fill(null);for(let i of s)z[i]=[rand()-.5,rand()-.5];let norm=Math.sqrt(s.reduce((a,i)=>a+abs(z[i])**2,0));for(let i of s)z[i]=sc(z[i],1/norm);
 let ph=div(cj(z[3]),[abs(z[3]),0]);for(let i of s)z[i]=mu(z[i],ph);
 let p=z.map(v=>v?abs(v)**2:0),gap=p[3]-p[4];if(Math.abs(gap)<.002)continue;
 let obs=edges=>edges.reduce((r,[i,j])=>add(r,mu(z[j],cj(z[i]))),[0,0]);let get=edges=>{check(gs.some(g=>same(g,edges)),"operator exists");return obs(edges)};
 let r=Array(9).fill(null);r[3]=[Math.sqrt(p[3]),0];r[6]=div(get([[3,6]]),cj(r[3]));r[7]=div(get([[3,7]]),cj(r[3]));r[4]=cj(div(get([[4,7]]),r[7]));
 let y1=get([[2,3],[4,8]]),y2=get([[2,4],[3,8]]);
 r[2]=cj(sc(sub(mu(cj(r[3]),y1),mu(cj(r[4]),y2)),1/gap));
 r[8]=sc(sub(mu(r[3],y2),mu(r[4],y1)),1/gap);
 r[5]=cj(div(sub(get([[5,6],[7,2]]),mu(r[2],cj(r[7]))),r[6]));
 let e=Math.max(...s.map(i=>abs(sub(r[i],z[i]))));check(e<1e-9,"reconstruct");reconMax=Math.max(reconMax,e);minGap=Math.min(minGap,Math.abs(gap));ntr++;
}
// Actual physical pair interrogation after diagonal P_(1,0) kick.
const cut=new Set([3,4,6,7]);let pulseChecks=0,pulseResults=[];
for(let t of [0,.05,-.05,.3,-.3,Math.PI/2,-Math.PI/2,Math.PI]){
 let amp=Array(9).fill([0,0]);for(let i of s){let k=cut.has(i)?t:0;let sign=i===3?-1:1;amp[i]=sc([Math.cos(k),Math.sin(k)],sign/Math.sqrt(7))}
 // Exact codeword projector formula and physical T conditional difference shown in report.
 let psi=new Map();for(let i of s)for(let a=0;a<3;a++){let w=cw(i,a);let nmatch=[[1,0],[0,1],[1,1],[-1,1]].filter(([r,q])=>m(r*(labels[i][0]-1)+q*labels[i][1])===0).length;
 check((nmatch-1)/3===Number(i===3),"pair projector");pulseChecks++;psi.set(w.join(""),sc(amp[i],1/Math.sqrt(3)))}
 let rho=Array.from({length:9},()=>Array.from({length:9},()=>[0,0]));
 for(let [u,z] of psi)for(let [v,w] of psi){if(u[1]===v[1]&&u[2]===v[2]){let i=3*Number(u[0])+Number(u[3]),j=3*Number(v[0])+Number(v[3]);rho[i][j]=add(rho[i][j],mu(z,cj(w)))}}
 let exp=[0,0],normO=0;
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(m(b-a)===2){
   let i=3*a+b,j=3*m(a+2)+m(b+1);exp=add(exp,rho[i][j]);normO+=rho[i][i][0]+rho[j][j][0];
 }
 let mean=exp[1],pPlus=normO/2+mean,pMinus=normO/2-mean,pZero=1-normO;
 check(Math.abs(mean-2*Math.sin(t)/7)<1e-12&&Math.abs(pPlus-(5/14+2*Math.sin(t)/7))<1e-12&&Math.abs(pMinus-(5/14-2*Math.sin(t)/7))<1e-12&&Math.abs(pZero-2/7)<1e-12,"pulse probabilities");
 pulseResults.push({t,mean,pPlus,pMinus,pZero});
}
// Verify the direct three-share Weyl on the actual physical codeword, including phases.
let sx=[1,1,0,0],tz=[2,0,1,0],counts=Array.from({length:3},()=>Array(3).fill(0)),directPaths=0;
for(let i of s)for(let a=0;a<3;a++){
 let w=cw(i,a),v=w.map((x,j)=>m(x+sx[j])),j=3*m(v[1]-v[0])+m(v[2]-v[0]);
 check(v[3]===m(v[1]+v[2]-v[0]),"physical codeword preservation");
 check(j===3*labels[i][0]+m(labels[i][1]-1),"logical Xy displacement");
 let p=m(tz.reduce((sum,b,k)=>sum+b*w[k],0));check(p===labels[i][1],"logical Zy phase");
 if(s.includes(j)){counts[Number(cut.has(i))-Number(cut.has(j))+1][p]++;directPaths++}
}
check(JSON.stringify(counts)===JSON.stringify([[0,0,6],[0,6,0],[6,0,0]]),"physical Weyl phase polynomial");
let results={directThreeShareWeyl:{counts,directPaths,scaledDifferenceAmplitude:4*Math.sqrt(3)/7,flatFisher:24/49},cases,physicalMatrixEntrySignChecks:checkCount,genericAxialReconstruction:{ntr,minGap,reconMax},pulse:{projectorChecks:pulseChecks,results:pulseResults,classicalFisher:16/35,fullPureQFI:48/49,ratio:7/15}};
return results;

}
console.log(JSON.stringify(main(),null,2));

