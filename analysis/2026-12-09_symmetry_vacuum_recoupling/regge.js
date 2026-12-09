function regge(){
 const ck=(v,m)=>{if(!v)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=a=>Math.hypot(...a),pair=(a,b)=>Math.min(a,b)+","+Math.max(a,b);
 const C=[[1,0,0],[-.5,Math.sqrt(3)/2,0],[-.5,-Math.sqrt(3)/2,0],[0,0,.9],[0,0,-.7]],D=new Map();for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)D.set(pair(i,j),norm(sub(C[i],C[j])));
 const T2=[[0,1,2,3],[0,1,2,4]],T3=[[0,1,3,4],[1,2,3,4],[2,0,3,4]],L0=D.get("3,4");
 function calculate(T,L){let dist=(a,b)=>a===b?0:pair(a,b)==="3,4"?L:D.get(pair(a,b)),angles=new Map(),faces=new Map(),vol=0;
 for(let t of T){let d=(i,j)=>dist(t[i],t[j]),a=d(0,1),x=(a*a+d(0,2)**2-d(1,2)**2)/(2*a),y=Math.sqrt(d(0,2)**2-x*x),u=(a*a+d(0,3)**2-d(1,3)**2)/(2*a),v=(d(0,2)**2+d(0,3)**2-d(2,3)**2-2*x*u)/(2*y),w=Math.sqrt(d(0,3)**2-u*u-v*v);ck(Number.isFinite(w)&&w>0,"simplex");vol+=a*y*w/6;let q=[[0,0,0],[a,0,0],[x,y,0],[u,v,w]],normal=[];for(let i=0;i<4;i++){let f=[0,1,2,3].filter(j=>j!==i),r=cross(sub(q[f[1]],q[f[0]]),sub(q[f[2]],q[f[0]]));if(dot(r,sub(q[i],q[f[0]]))>0)r=r.map(x=>-x);normal.push(r.map(x=>x/norm(r)));let k=f.map(j=>t[j]).sort((a,b)=>a-b).join(",");faces.set(k,(faces.get(k)||0)+1);}
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let [a,b]=[0,1,2,3].filter(k=>k!==i&&k!==j),angle=Math.acos(Math.max(-1,Math.min(1,-dot(normal[a],normal[b])))),k=pair(t[i],t[j]);angles.set(k,(angles.get(k)||0)+angle);}}
 let boundary=new Set();for(let [k,n] of faces)if(n===1){let a=k.split(",").map(Number);for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)boundary.add(pair(a[i],a[j]));}
 let action=0,deficit={};for(let [k,a] of angles){let [i,j]=k.split(",").map(Number),d=(boundary.has(k)?Math.PI:2*Math.PI)-a;action+=dist(i,j)*d;deficit[k]=d;}return {action,vol,deficit};}
 const A=calculate(T2,L0),B=calculate(T3,L0);ck(Math.abs(A.action-B.action)<1e-12&&Math.abs(A.vol-B.vol)<1e-12&&Math.abs(B.deficit["3,4"])<1e-12,"Pachner");
 const rows=[];for(let l of [1.1,1.3,1.5,1.6,1.7,1.9,2.1]){try{let z=calculate(T3,l),h=1e-5,der=(calculate(T3,l+h).action-calculate(T3,l-h).action)/(2*h);ck(Math.abs(der-z.deficit["3,4"])<1e-7,"Schlaefli");rows.push({length:l,action:z.action,deficit:z.deficit["3,4"],gradient:der,residual:Math.abs(der-z.deficit["3,4"])});}catch(e){if(String(e).includes("simplex"))continue;throw e;}}
 let h=1e-4,H=(calculate(T3,L0+h).deficit["3,4"]-calculate(T3,L0-h).deficit["3,4"])/(2*h);
 return {flatLength:L0,twoTetra:A,threeTetra:B,actionDifference:B.action-A.action,volumeDifference:B.vol-A.vol,internalHessian:H,rows};
}
console.log(JSON.stringify(regge(),null,2));
