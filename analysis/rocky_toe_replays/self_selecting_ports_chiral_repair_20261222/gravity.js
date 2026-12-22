console.log(JSON.stringify((()=>{
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const cross=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d];
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
let geom=0,brackets=0,max=0;
for(let i=1;i<=6;i++)for(let j=1;j<=6;j++)for(let k=1;k<=6;k++){
 const E=[[i,0,0],[1,j,0],[0,2,k]], [a,b,c]=E,t=dot(a,cross(b,c)), V=Math.sqrt(2*t/9);
 const edges=[cross(b,c),cross(c,a),cross(a,b)].map(w=>w.map(x=>2*x/(3*V)));
 const [x,y,z]=edges; max=Math.max(max,Math.abs(dot(x,cross(y,z))/6-V));
 for(const [m,p,q] of [[0,y,z],[1,z,x],[2,x,y]])max=Math.max(max,...sub(cross(p,q).map(x=>x/2),E[m]).map(Math.abs));
 if(!(2*t>0))throw Error('shape bracket'); geom++; brackets++;
}
const W=(v)=>{const u=1,w=3-u-v; return 2*Math.sqrt(5-u*u)/(3*Math.sqrt(2*Math.sqrt(50+2*u*v*w-w*w-5*v*v-10*u*u)/9));};
const h=1e-5,d=(W(h)-W(-h))/(2*h),kick=3*d;
if(max>1e-11||Math.abs(kick+1/(3*Math.sqrt(3)))>1e-9)throw Error('shape or coupling');
return {geom,brackets,max,kick,exact:-1/(3*Math.sqrt(3)),clockRate:W(0)};
})(),null,2));
