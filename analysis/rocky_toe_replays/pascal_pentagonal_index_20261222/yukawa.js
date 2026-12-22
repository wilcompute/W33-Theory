console.log(JSON.stringify((()=>{
const b=21/(12*Math.PI), D=[15.291644934864266,15.09255525826076,14.880718524368408], dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
const ratio=((56/3-10-16/24)/32)/(10/24);
const roots=[[1,-3/10,-5/3], [1,33/7,-152/21]],C=[[.2,1,-3.9,0,.7,2],[8,-32/7,0,-78/7,40/7,2]];
const X=roots.map((p,i)=>{const c=C[i],L=-b*(c[1]*Math.log(2)+c[i===0?2:3]*Math.log(.5)+(c[4]+c[5])*Math.log(2.5));return Math.exp((L-dot(p,D))/(b*c[0]));});
const xmin=Math.min(...X),floor=Math.sqrt(ratio*(xmin*xmin-1)),upper=b*(16*Math.log(2/xmin)+24*Math.log1p(1/floor)+8*Math.log1p(3/floor)),need=dot([-4,12,-16/3],D);
if(Math.abs(ratio-3/5)>1e-12||xmin<27||upper>=need)throw Error("no-go not certified");
return {ratio,X,floor,upper,need,margin:need-upper};
})(),null,2));