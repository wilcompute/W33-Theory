"""Exact arithmetic for the scalar majorant only; not a proof of local operator bounds."""
from fractions import Fraction as F
E=65536
# M>=1. y0<=2^-E; y'<=2^500 y^(31/16) implies y'<=y^(3/2).
assert F(7,16)*E>500
# Convexity (3/2)^j >= 1+j/2 bounds the generated relative-norm budget
# 2^500 * sum_j 2^[-E * (15/16) * (3/2)^j] by a geometric series.
b0=F(1,2**(E*15//16-500)); rr=F(1,2**(E*15//32))
assert b0/(1-rr)<F(1,2**114)
# Restoring polynomial powers costs a decay loss y^(1/512) each step;
# mu_n = 2^-n [mu_0 - sum_{j<n} 2^(j+1) y_j^(1/512)].
decay_loss=F(1,2**127)/(1-F(1,2**63))
assert decay_loss<F(1,2**126)<F(1,2)
# Initial pure gauge y=M^2 delta <=2^60 * 2^40 * rho.
# rho bound has room for higher expansions in this conditional ledger.
assert 66000-60-40>E
print('Scalar recursion: y shrinks at least as y^(3/2); generated relative-norm budget <2^-114.')
print('Rescaled decay-rate loss <2^-126. Conditional scalar bookkeeping only.')
