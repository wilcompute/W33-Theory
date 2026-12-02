// Node.js standalone; integer elimination over F_101.
const mono = n => Array.from({length:n+1}, (_,a)=>Array.from({length:n-a+1},(_,b)=>[a,b,n-a-b])).flat();
function rank(A) {
  let r=0;
  for(let c=0;c<A[0].length;c++) {
    const s=A.findIndex((v,i)=>i>=r && v[c]!==0);
    if(s<0) continue;
    [A[s],A[r]]=[A[r],A[s]];
    const a=A[r][c];
    let z=1;
    while(a*z%101!==1) z++;
    A[r]=A[r].map(v=>v*z%101);
    for(let i=r+1;i<A.length;i++) if(A[i][c]){
      const b=A[i][c];
      A[i]=A[i].map((v,j)=>(v-b*A[r][j]+10100)%101);
    }
    r++;
  }
  return r;
}
const ij=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]];
const rows=[];
for(let n=0;n<4;n++) {
  const m=mono(n), N=mono(n+1), cols=6*m.length;
  const D=Array.from({length:3*N.length},()=>Array(cols).fill(0));
  const T=Array.from({length:m.length},()=>Array(cols).fill(0));
  for(let l=0;l<6;l++) for(let k=0;k<m.length;k++){
    const [a,b]=ij[l], column=l*m.length+k;
    const add=(z,i)=>{
      const v=m[k].slice();
      v[i]++;
      D[z*N.length+N.findIndex(e=>String(e)===String(v))][column]++;
    };
    add(a,b);
    if(a!==b) add(b,a); else T[k][column]++;
  }
  rows.push({degree:n, cols, rank_div:rank(D.map(v=>v.slice())),rank_divTrace:rank(D.concat(T))});
}
if(rows.some((v,i)=>i<3 && v.cols!==v.rank_divTrace)) throw Error("rank witness failed");
const dt=.25;
const omega=k=>2/dt*Math.asin(dt*Math.sqrt(k.reduce((r,x)=>r+4*Math.sin(x/2)**2,0))/2);
console.log(JSON.stringify({rows,frequencies:[[.01,0,0],[.1,.2,.3],[Math.PI,Math.PI,Math.PI]].map(k=>[k,omega(k)])},null,2));
