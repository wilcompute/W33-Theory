"use strict";
function extension(){
 const ck=(v,m)=>{if(!v)throw Error(m)},L=4,grades=Array.from({length:12},(_,i)=>[Math.floor(i/3),i%3]),y=grades.map(([k,l])=>-2*k+3*l);
 const ok=(a,b)=>y[a]===y[b]&&grades[a][0]%3===grades[b][0]%3&&grades[a][1]%2===grades[b][1]%2;
 const configs=[];for(let a=0;a<12;a++)for(let b=0;b<12;b++)for(let c=0;c<12;c++)for(let d=0;d<12;d++)if(ok(a,b)&&ok(b,c)&&ok(c,d)&&ok(d,a))configs.push([a,b,c,d]);
 ck(configs.length===26,"Gauss dimension");const ix=new Map(configs.map((a,i)=>[a.join(","),i])),uniform=configs.filter(a=>a.every(v=>v===a[0])),neutral=configs.filter(a=>a.every(v=>v===0||v===11));ck(uniform.length===12&&neutral.length===16,"blocks");
 const n=configs.length,Z=()=>Array.from({length:n},()=>Array(n).fill(0)),H=Z(),B=Z(),A=[9,16,9],W=[4,4];let pEdges=0,bEdges=0;
 for(let a=0;a<n;a++){let s=configs[a];if(s.every(v=>v===s[0])){const [k,l]=grades[s[0]];for(let [dk,dl,v] of [[1,0,A[k]],[0,1,W[l]],[1,1,A[k]*W[l]]]){if(k+dk>3||l+dl>2)continue;let b=ix.get(Array(L).fill(3*(k+dk)+l+dl).join(","));H[a][b]=H[b][a]=v;pEdges++;}}for(let j=0;j<L;j++)if(s[j]===0){let t=s.slice();t[j]=11;let b=ix.get(t.join(","));if(b!==undefined){B[a][b]=B[b][a]=1;bEdges++;}}}
 ck(pEdges===23&&bEdges===32,"edges");let isolated=H.filter(r=>r.every(v=>v===0)).length;ck(isolated===14,"dark");
 const classes=[];for(let a of uniform)if(a[0]!==0&&a[0]!==11)classes.push([ix.get(a.join(","))]);for(let m=0;m<=4;m++)classes.push(neutral.filter(s=>s.filter(v=>v===11).length===m).map(a=>ix.get(a.join(","))));
 const quotient=M=>classes.map(r=>classes.map(s=>r.reduce((z,a)=>z+s.reduce((v,b)=>v+M[a][b],0),0)/Math.sqrt(r.length*s.length)));
 let residual=0;for(let M of [H,B]){let q=quotient(M);for(let j=0;j<15;j++)for(let a=0;a<n;a++){let i=classes.findIndex(s=>s.includes(a)),lhs=classes[j].reduce((s,b)=>s+M[a][b],0)/Math.sqrt(classes[j].length);residual=Math.max(residual,Math.abs(lhs-q[i][j]/Math.sqrt(classes[i].length)));}}ck(residual<1e-12,"quotient");
 function eig(A){let M=A.map(r=>r.slice()),n=M.length;for(let t=0;t<100*n*n;t++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(M[i][j])>m){m=Math.abs(M[i][j]);p=i;q=j;}if(m<1e-11)return M.map((r,i)=>r[i]).sort((a,b)=>a-b);let z=.5*Math.atan2(2*M[p][q],M[q][q]-M[p][p]),c=Math.cos(z),s=Math.sin(z),a=M[p][p],b=M[q][q],d=M[p][q];M[p][p]=c*c*a-2*c*s*d+s*s*b;M[q][q]=s*s*a+2*c*s*d+c*c*b;M[p][q]=M[q][p]=0;for(let i=0;i<n;i++)if(i!==p&&i!==q){let a=M[i][p],b=M[i][q];M[i][p]=M[p][i]=c*a-s*b;M[i][q]=M[q][i]=s*a+c*b;}}throw Error("Jacobi");}
 const spectra=[];for(let g of [0,.1,1,4]){let energy=configs.map(s=>s.reduce((a,b)=>a+10*(Number(grades[b][0]===1||grades[b][0]===2)+Number(grades[b][1]===1)),0));let F=H.map((r,i)=>r.map((v,j)=>-v-g*B[i][j]+(i===j?energy[i]:0)));let ev=eig(F),q=eig(quotient(F));ck(Math.abs(ev[0]-q[0])<1e-8,"ground quotient");spectra.push({g,ground:ev[0],gap:ev[1]-ev[0],spectrum:ev});}
 let hyper=neutral.map(a=>neutral.map(b=>Number(a.filter((v,i)=>v!==b[i]).length===1))),hist={};eig(hyper).map(Math.round).forEach(x=>hist[x]=(hist[x]||0)+1);ck(hist[4]===1&&hist[2]===4&&hist[0]===6&&hist[-2]===4&&hist[-4]===1,"hypercube");
 // General L census: 10 nonzero-y grades, plus 2^L independent neutral determinant labels. 
 let general=[];for(let l=2;l<=12;l++)general.push({L:l,Gauss_dimension:10+2**l,uniform:12,dark:2**l-2});
 return {Gauss_dimension:26,uniform_subspace:12,neutral_hypercube:16,intersection:2,additional_dark:14,plaquette_edges:pEdges,neutral_edges:bEdges,permutation_symmetric_dimension:15,quotient_residual:residual,neutral_hypercube_spectrum:hist,spectra,general};
}
console.log(JSON.stringify(extension(),null,2));
