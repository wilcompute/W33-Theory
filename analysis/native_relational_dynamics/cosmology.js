function cosmology(){
 const ok=(x,s)=>{if(!x)throw Error(s)},sq=Math.sqrt(1.5);
 function f([x,y],l,b){let m=1-x*x-y*y,u=1+x*x-y*y;return [-3*x+sq*l*y*y-sq*b*m+1.5*x*u,-sq*l*x*y+1.5*y*u]}
 function rk(v,h,l,b){let a=f(v,l,b),add=(v,a,h)=>v.map((x,i)=>x+h*a[i]),c=f(add(v,a,h/2),l,b),d=f(add(v,c,h/2),l,b),e=f(add(v,d,h),l,b);return v.map((x,i)=>x+h*(a[i]+2*c[i]+2*d[i]+e[i])/6)}
 let examples=[];for(let [l,b] of [[2,0],[2,.5],[2,1.1],[2,2],[3,2],[1.5,1]]){let s=l+b,x=sq/s,y=Math.sqrt(x*x+b/s),matter=1-x*x-y*y,w=-b/s;ok(matter>0&&Math.hypot(...f([x,y],l,b))<1e-12,"fixed point");
 let v=[.05,.1],samples=[],minM=1;for(let j=0;j<6000;j++){v=rk(v,.005,l,b);minM=Math.min(minM,1-v[0]**2-v[1]**2);if((j+1)%1000===0)samples.push({N:(j+1)*.005,x:v[0],y:v[1]})}
 let vv=[.05,.1];for(let j=0;j<12000;j++)vv=rk(vv,.0025,l,b);
 let h=1e-5,df=[0,1].map(i=>{let v=[x,y],u=[x,y];v[i]+=h;u[i]-=h;return f(v,l,b).map((a,j)=>(a-f(u,l,b)[j])/(2*h))}),trace=df[0][0]+df[1][1],det=df[0][0]*df[1][1]-df[1][0]*df[0][1],friction=2-1.5*(1+w)+3*b/s,source=1.5*matter*(1+2*b*b),growth=(-friction+Math.sqrt(friction*friction+4*source))/2;
 ok(minM>=-1e-9&&trace<0&&det>0,"stability");
 examples.push({lambda:l,beta:b,x,y,matter,w,acceleration:w< -1/3,massLogPerEfold:3*b/s,forceRatio:1+2*b*b,subhorizonGrowthExponent:growth,jacobianTrace:trace,jacobianDet:det,final:v,fixedResidual:Math.hypot(v[0]-x,v[1]-y),stepHalvingError:Math.hypot(v[0]-vv[0],v[1]-vv[1]),samples})}
 let count=0,minBeta=Infinity,minMass=Infinity;for(let il=1;il<=200;il++)for(let ib=1;ib<=200;ib++){let l=il/50,b=ib/50;if(l*(l+b)>3&&2*b>l){count++;minBeta=Math.min(minBeta,b);minMass=Math.min(minMass,3*b/(l+b));ok(b*b>.5&&3*b/(l+b)>1,"bound")}}
 return {examples,grid:{count,minBeta,minMass,step:.02},analytic:{betaSquaredLower:.5,massLogPerEfoldLower:1,forceRatioLower:2}};
}
console.log(JSON.stringify(cosmology(),null,2));
