function collective(){
 const ok=(x,s)=>{if(!x)throw Error(s)},rows=[];
 // Ground-energy of an auxiliary scalar with inverse-power potential, min_{u>0} u X + A u^{-r}.
 for(let gamma of [.01,.05,.1,1/3,.6]){let a=1.5*gamma,r=a/(1-a),A=(1-a)*a**r,tests=[];for(let X of [.001,.1,1,10,100]){let u=(r*A/X)**(1/(r+1)),E=u*X+A*u**(-r),hess=r*(r+1)*A*u**(-r-2);ok(Math.abs(E/X**a-1)<1e-12,"envelope");tests.push({X,u,E,curvature:hess})}
 // Canonical phonon cubic/quartic coefficient at X=3, rho=1, background unit gradient.
 let K=2*a/3,FX=-a/3,FXX=-a*(a-1)/9,FXXX=-a*(a-1)*(a-2)/27,FXXXX=-a*(a-1)*(a-2)*(a-3)/81;
 let pureTimeQuartic=FXX/(2*K*K),longCubic=(2*FXX+4*FXXX/3)/K**1.5,longQuartic=(FXX/2+2*FXXX+2*FXXXX/3)/K**2;
 rows.push({gamma,a,r,A,K,tests,pureTimeQuartic,longCubic,longQuartic,quarticScaleOverRhoQuarter:Math.abs(pureTimeQuartic)**(-.25)})}
 // analytic finite-density counterexample: any finite gapped analytic Hamiltonian near X=0 with isolated eigenvalue gives Taylor integer powers; finite slope cannot realize X^a, 0<a<1.
 // Exact spectral construction X^a=(sin(pi a)/pi) int_0^infty X/(X+t) t^(a-1) dt. quadrature log t, compare broad finite cutoffs.
 let spectral=[];for(let a of [.075,.15,.5])for(let width of [10,30,100,300]){let h=.025,n=Math.round(2*width/h),S=0;for(let i=0;i<=n;i++){let t=-width+i*h,weight=i===0||i===n?.5:1;S+=weight*Math.exp(a*t)/(1+Math.exp(t))}let val=h*S*Math.sin(Math.PI*a)/Math.PI;spectral.push({a,width,valueAtX1:val,relativeError:1-val})}
 return {rows,spectral};
}
console.log(JSON.stringify(collective(),null,2));
