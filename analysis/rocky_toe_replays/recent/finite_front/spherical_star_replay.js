function H(p){
 let val=0, maxdef=0;
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  let rem=[0,1,2,3,4].filter(x=>x!==i&&x!==j), prime=0, def=2*Math.PI;
  for (let o of rem) { let [k,l]=rem.filter(x=>x!==o), u=p[o]**2+p[k]**2,v=p[o]**2+p[l]**2,b=p[k]*p[l]/Math.sqrt(u*v);
     prime+=b*(1/u+1/v)/(2*Math.sqrt(1-b*b)); def-=Math.acos(-b);}
  let sm=p[i]+p[j],s=p[i]**2+p[j]**2,n=Math.sqrt(1-s),d=1+sm;
  let Ap=(s*d/n+n*sm)/(d*d+n*n);
  val+=prime*Ap;maxdef=Math.max(maxdef,Math.abs(def));
 }
 return {p,val,maxdef};
}

const center=Array(5).fill(1/Math.sqrt(5)), skew=[1/4,1/4,1/4,1/4,Math.sqrt(3)/2];
const exact=[25/(1+1/Math.sqrt(5)),64];
function dS(h,p){
 let r=Math.sqrt(1-h),g=p.map(x=>r*x), val=0;
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  let rem=[0,1,2,3,4].filter(x=>x!==i&&x!==j),def=2*Math.PI;
  for(let o of rem){let[k,l]=rem.filter(x=>x!==o);
   const s=h+g[o]**2; 
   def-=Math.acos(-g[k]*g[l]/Math.sqrt((s+g[k]**2)*(s+g[l]**2)));
  }
  let s=g[i]**2+g[j]**2, sm=g[i]+g[j],n=Math.sqrt(1-s),d=1+sm;
  val+=def*(s+sm)/(2*(1-h)*n*(1+g[i])*(1+g[j]));
 }
 return val;
}
for (const [k,p] of [center,skew].entries()){
 const row=H(p);
 if(Math.abs(row.val-exact[k])>1e-12 || row.maxdef>2e-15)throw Error("analytic check");
 const h=1e-4,n=64;
 let s=dS(0,p)+dS(h,p);
 for(let j=1;j<n;j++)s+=(j%2?4:2)*dS(j*h/n,p);
 s*=h/(3*n);
 console.log({analytic:row,slopeCheck:dS(h,p)/h, integratedQuadratic:2*s/(h*h)});
}

