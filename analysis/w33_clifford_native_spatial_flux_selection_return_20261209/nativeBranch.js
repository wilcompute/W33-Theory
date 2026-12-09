function nativeBranch(){
const R=n=>Array.from({length:n},(_,i)=>i),b=[["1000","0100","1100"],["0011","1222","1211"],["0010","0101","0121"],["1020","0001","1021"],["0120","1202","1112"]].map(a=>a.map(x=>x.split("").map(Number))),mod=x=>(x%3+3)%3,adj=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0,per=(i,j)=>b[i].map(x=>b[j].findIndex(y=>adj(x,y))),inv=p=>R(3).map(i=>p.indexOf(i)),cmp=(p,q)=>q.map(x=>p[x]),frame=[per(2,0),per(2,1),[0,1,2],cmp(per(0,3),per(2,0)),cmp(per(0,4),per(2,0))],u=[[1/Math.sqrt(2),-1/Math.sqrt(2),0],[1/Math.sqrt(6),1/Math.sqrt(6),-2/Math.sqrt(6)]],H=R(15).map(()=>R(15).map(()=>0)),deg=R(5).map(()=>0),w=1/Math.sqrt(2),links=[];
function add(i,j,a){if(!adj(b[Math.floor(i/3)][i%3],b[Math.floor(j/3)][j%3]))throw Error("edge");H[i][j]+=a;H[j][i]+=a;H[i][i]-=a;H[j][j]-=a}
for(let i of [0,1])for(let j of [2,3,4]){let p=per(i,j),a=i===1&&j===4?-w:w;deg[i]+=a;deg[j]+=a;for(let k of R(3))add(3*i+k,3*j+p[k],a);links.push({i,j,p,a})}
for(let i of R(5))for(let j of R(3))for(let k=j+1;k<3;k++)add(3*i+j,3*i+k,-deg[i]/3);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),app=x=>H.map(r=>dot(r,x)),V=(i,c)=>R(15).map(j=>Math.floor(j/3)===i?u[c][inv(frame[i])[j%3]]:0),out=[];
for(let c of [0,1]){let x=V(2,c),h=app(x),h2=app(h),h3=app(h2),e=R(15).map(i=>x[i]-h2[i]),dest=[3,4].map(j=>dot(e,V(j,c))),res=Math.max(...h3.map((a,i)=>Math.abs(a-2*h[i])));out.push({c,dest,res,norm:dot(e,e),source:dot(x,e)})}
return {links,frame,out,scope:"native real signed SWAP static conditional transfer on 15 W33 carriers, one shared mobile two-level payload, not independent data register"}
}
console.log(JSON.stringify(nativeBranch(),null,2));
