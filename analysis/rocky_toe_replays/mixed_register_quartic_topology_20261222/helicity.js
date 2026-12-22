console.log(JSON.stringify((()=>{
const Tg=1e6,TE=160,k=7.105489717146442e-8,f=2.7857545044416502e-14,g=106.75,M=2.435e18,T0=2.348e-13,g0=3.91;
const h=Math.sqrt(Math.PI**2*g/90),v=Math.sqrt(1.5*f),kr=k/(h*Tg/M),theta=1/(k*T0*(g0/g)**(1/3))*1.973269804e-16;
const ft=k**3/(Math.PI**2*(Math.PI**2*g/30));
const BmicroG=3.238*Math.sqrt(f*g/2)*(g0/g)**(2/3);
let residual=0, G=Array.from({length:3},()=>[0,0,0]);for(let i=0;i<8;i++)for(let j=0;j<8;j++)for(let l=0;l<8;l++){const [x,y,z]=[i,j,l].map(a=>2*Math.PI*a/8), B=[Math.cos(z)-Math.sin(y),Math.cos(x)-Math.sin(z),Math.cos(y)-Math.sin(x)],curl=[-Math.sin(y)+Math.cos(z),-Math.sin(z)+Math.cos(x),-Math.sin(x)+Math.cos(y)];for(let a=0;a<3;a++)for(let b=0;b<3;b++){G[a][b]+=B[a]*B[b]/512;residual=Math.max(residual, Math.abs(curl[a]-B[a]));}}if(residual>1e-13||G.some((r,a)=>r.some((v,b)=>Math.abs(v-(a===b?1:0))>1e-13)))throw Error('Beltrami');return {G,residual,causalMaximumT:k*M/h,alen:v,Re:[1,10,100].map(c=>v/(c*k)),Rm:100*v/k,initialTurnoversPerHubble:v*kr,turnoversTo160NoDamping:v*kr*(Tg/TE-1),meanFreePathAtCnu100:100*k,oneOverKTodayKilometer:theta/1000,BtodayRedshiftOnlyPicoG:BmicroG*1e6,thermalShellFraction:ft,seedAboveThermal:f/ft};
})(),null,2));
