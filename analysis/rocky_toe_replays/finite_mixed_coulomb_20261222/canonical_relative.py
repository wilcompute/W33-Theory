"""Full relative longitudinal Gauss kinetic and dispersion. Noncompact quadratic comparator."""
import numpy as np,json,math,itertools
# Check equations in random Fourier symbols using physical d(q) and normalized fibre Laplacian mode.
rng=np.random.default_rng(49)
worst=0;gauss=0;checks=0
for _ in range(1000):
 q=rng.uniform(-np.pi,np.pi,3); d=np.exp(1j*q)-1;k2=np.vdot(d,d).real
 l,Ux,Uy,Kx,Km=np.exp(rng.uniform(-3,3,5))
 P=np.outer(d,d.conj())/k2
 I=np.eye(3);G=(I-P)/Ux+P*l/(Ux*l+Uy*k2)
 V=Kx*k2*(I-P)+Km*l*I
 # generalized squared-frequency eigs
 W=np.linalg.eigvals(np.linalg.solve(G,V)).real
 target=[Ux*(Kx*k2+Km*l)]*2+[Km*(Ux*l+Uy*k2)]
 worst=max(worst,np.max(np.abs(np.sort(W)-np.sort(target)))/(1+max(target)))
 z=rng.normal(size=3)+1j*rng.normal(size=3)
 a0=Uy*np.vdot(d,z)/(Ux*l+Uy*k2)
 gauss=max(gauss,abs(np.vdot(d,z-d*a0)/Ux-l*a0/Uy))
 checks+=1
assert worst<1e-11 and gauss<1e-11
# Rigorous closed form axial Green bound at equal Ux=Uy from prior analytic fibre gap.
N=27360; l=.15; c=math.exp(-math.sqrt(2))/(math.pi**2*math.sqrt(12))
a=math.acosh(1+l/2)
def upper_ratio(R):
 return (N-1)*R*math.exp(-a*R)/(math.sqrt(l*(l+4))*c)
rows=[{'distance':r,'massive_to_diagonal_upper':upper_ratio(r)} for r in (10,20,40,50,60,70,80,100)]
for cutoff in (1,.1,.01,.001):
 r=1
 while upper_ratio(r)>cutoff:r+=1
 rows.append({'target_ratio':cutoff,'all_R_at_least':r,'bound':upper_ratio(r)})
print(json.dumps({'random_gauss_dispersion_checks':checks,'relative_frequency_sq_residual':worst,'gauss_residual':gauss,'axial_bounds':rows,'analytic_fibre_gap_lower':l,'diagonal_lattice_green_lower_constant':c,'common_speed_condition':'Ux Kx = Uy Km','scope':'noncompact canonical relative field, hard internal compact flatness for the reduction; no proof of a photon spectral residue of interacting compact diagonal sector'},indent=2))
