const P=x=>((x%3)+3)%3,W=[[1,0],[0,1],[-1,-1]], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]],neg=a=>[-a[0],-a[1]],z=[0,0],eq=(a,b)=>a.join()==b.join(),assert=x=>{if(!x)throw Error("check")};
let S=[];for(let rail=0;rail<2;rail++)for(let pos=0;pos<3;pos++)for(let x=0;x<3;x++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)S.push([rail,pos,x,a,b]);
let ids=new Map(S.map((s,i)=>[s.join(),i]));
function hop(s,d){let [r,p,x,a,b]=s, e=d===1?p:p-1, g=(e+r)%2, phase=0;
if(g===0)x=P(x+d*a);else phase=P(d*b*x);
return [ids.get([r,p+d,x,a,b].join()),W[phase]]}
const H=S.map(s=>[...(s[1]>0?[hop(s,-1)]:[]),...(s[1]<2?[hop(s,1)]:[])]);
let T=0;
for(let i=0;i<S.length;i++)for(let [j,c] of H[i]){assert(H[j].some(([q,d])=>q===i&&eq(mul(c,d),W[0])));T++}
function act(v){let out=new Map();for(let [i,c] of v)for(let [j,d] of H[i])out.set(j,add(out.get(j)||z,mul(c,d)));return out}
function clean(v){return new Map([...v].filter(([i,c])=>!eq(c,z)))}
function same(a,b){a=clean(a);b=clean(b);return a.size===b.size&&[...a].every(([i,c])=>eq(c,b.get(i)||z))}
let arrivals=0,cycles=0,phases=[0,0,0];
for(let i=0;i<S.length;i++){let v=new Map([[i,W[0]]]), h1=act(v),h2=act(h1),h3=act(h2);
assert(same(h3,new Map([...h1].map(([j,c])=>[j,add(c,c)]))));
let U=new Map(v);for(let [j,c] of h2)U.set(j,add(U.get(j)||z,neg(c)));U=clean(U);
assert(U.size===1);let [j,c]=[...U][0], [r,p,x,a,b]=S[i];
if(p===0){let phase=r===0?P(b*(x+a)):P(b*x);assert(j===ids.get([r,2,P(x+a),a,b].join())&&eq(c,neg(W[phase])));arrivals++;if(r===0&&x===0)phases[P(a*b)]++}
let u2=new Map(U);for(let [k,d] of act(act(U)))u2.set(k,add(u2.get(k)||z,neg(d)));assert(same(u2,v));cycles++}
assert(phases.join()==="5,2,2");
const lo=(2+3*Math.sqrt(3)-5)/(1-(3*Math.sqrt(3)-5)),x0=(lo-Math.sqrt(lo*lo-4))/2;
let cases=[];
for(let x of [0,.2,x0*.99,x0*1.01,.5,1,2,(1/x0)*.99,(1/x0)*1.01,4]){
 let A=(1-x)**2,B=1+x*x+x, C=5*A+4*B, d=(A+2*B)/3, e=(A-B)/3;
 let lambda=(A+d-Math.sqrt((A-d)**2+8*e*e))/2/C;
 let npt=A*A+10*A*B-2*B*B<0;
 assert(npt===(lambda<0)&&npt===(x>x0&&x<1/x0));
 cases.push([x,C/(36*Math.max(1,x)**2),Math.max(0,-3*lambda)])}
console.log(JSON.stringify({basis:S.length,hermitianDirectedEdges:T,exactMinimalPolynomialChecks:S.length,arrivals,periodicChecks:cycles,phaseMultiplicities:phases,weakRailRatioThreshold:x0,strongRailRatioThreshold:1/x0,robustnessCases:cases}));
