from fractions import Fraction as F
# c1,c2 follow from exact singleton and pair coefficients.
# Chemical potential tunes k=4; contour difference bound compares all 41 occupations.
f=F(1,100000);mu=f/8+f*f*(-F(13,128)+F(7,384))
low=[]
for k in range(41):
 E=f*k/8+f*f*(-F(13,128)*k+F(k*(k-1),384))-mu*k
 assert E+f*f*F(16,384)==f*f*F((k-4)**2,384)
 if k!=4:
  gap=f*f*F((k-4)**2,384)
  err=F(k+4,2)*(2*f)**3/(3*(1-2*f))
  assert gap>err
  low.append(float(gap-err))
print(dict(mu=float(mu),f=float(f),certified_gap=min(low),number_of_occupancies=41))
