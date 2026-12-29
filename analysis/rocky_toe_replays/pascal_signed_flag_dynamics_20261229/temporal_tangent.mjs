const mod=(x,p=3)=>((x%p)+p)%p;
const rank=(rows,p)=>{let a=rows.map(r=>r.map(x=>mod(x,p))),n=a[0].length,k=0,inv=x=>{for(let j=1;j<p;j++)if(mod(x*j,p)===1)return j;throw Error("inverse")};for(let j=0;j<n&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];let z=inv(a[k][j]);a[k]=a[k].map(x=>mod(z*x,p));for(i=0;i<a.length;i++)if(i!==k&&a[i][j]){let z=a[i][j];a[i]=a[i].map((x,l)=>mod(x-z*a[k][l],p))}k++}return k};
const pts=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const keep=[2,3,4,5,6,7,8],r=[0,0,1,2,-3,2,4,-2,3],s=[0,0,2,4,1,-5,3,1,-1];
function go(p){let i=Array.from({length:p},(_,j)=>j).find(j=>mod(j*j,p)===p-1),w=Array.from({length:p},(_,j)=>j).find(j=>j!==1&&mod(j*j*j,p)===1),mu=x=>mod(x,p),omega=e=>[1,w,mu(w*w)][mod(e)];
let A=r.map((x,k)=>mu(x+i*s[k])),B=r.map((x,k)=>mu(x-i*s[k])),N=mu(A.reduce((z,x,k)=>z+x*B[k],0));if(!N)throw Error("N zero");let deriv=[];
for(let k of keep)for(let kind of [0,1]){let da=kind?i:1,db=kind?-i:1,dN=mu(da*B[k]+db*A[k]);deriv.push(A.map((a,j)=>B.map((b,l)=>mu(N*((j===k?da*b:0)+(l===k?a*db:0))-a*b*dN))))}
function axial(D,axis){return pts.map(([c,t])=>mu(pts.reduce((z,xy,j)=>z+pts.reduce((zz,uv,k)=>zz+(xy[axis]===c&&uv[axis]===c?D[j][k]*omega(t*(xy[1-axis]-uv[1-axis])):0),0),0)))}
function diagonal(D,flip){const a=flip?([x,y])=>mod(y-x):([x,y])=>mod(x+y),b=flip?([x,y])=>mod(x+y):([x,y])=>mod(y-x);return pts.map(([c,d])=>mu(pts.reduce((z,xy,j)=>z+pts.reduce((zz,uv,k)=>zz+(a(xy)===c&&a(uv)===d&&b(xy)===b(uv)?D[j][k]:0),0),0)))}
return {prime:p,full:rank(deriv.map(D=>D.flat()),p),axial_x:rank(deriv.map(D=>axial(D,0)),p),axial_y:rank(deriv.map(D=>axial(D,1)),p),diagonal_0:rank(deriv.map(D=>diagonal(D,0)),p),diagonal_1:rank(deriv.map(D=>diagonal(D,1)),p)}}
console.log(JSON.stringify([109,193,241].map(go)));
