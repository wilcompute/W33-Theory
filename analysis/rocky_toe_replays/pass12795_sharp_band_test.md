# Pass 12795: sharp out-of-band comparator at fixed first moment

This is a spectral-identifiability test, not a new Monte Carlo run. It uses the pinned spin-1 L=6, U=0.5, J=4 electric correlators from [Pass 12795](https://github.com/wilcompute/W33-Theory/commit/b67d912bff115a0e202d1ac66406d6f41db93dc0), not the separate H=.02 sum E² − A worldsheet model. Use speed v=omega/k, k=2sin(q/2), and condition on the archived central equal-time moment and first moment (the latter from the f-sum estimate).

## A sharp obstruction to identifying the line

Let a<b bracket the mean speed m. For every t>0, the exponential exp(−ktv) is convex, so the line through its values at a and b lies below the exponential outside [a,b]. Integrating this affine lower bound over **any** spectrum supported on (-infinity,a] union [b,infinity), with total mass 1 and mean m, shows that the two-point law with weights (b−m)/(b−a) and (m−a)/(b−a) minimizes the Euclidean correlator. At the same time Jensen says the single line at m is the absolute minimum without the support exclusion. Thus the two-point edge law is the closest entirely out-of-band law to the single line **at every positive lag at once**. For the closed exclusion band [5,6], use a=4.999999 and b=6.000001; at exactly 5 and 6 the formula describes the limiting infimum, not an allowed witness. A convexity statement of this kind does not establish uniqueness of any underlying spectral model.

| Momentum | Mean speed | Worst deviation from archived lags, outside law | Worst deviation, single line | Best lag for separating these particular two models |
|---|---:|---:|---:|---|
| pi/3 | 5.282911 | 1.622 marginal SE | 1.467 marginal SE | t=.40, separation .172 SE |
| 2pi/3 | 5.712354 | 1.215 marginal SE | 1.283 marginal SE | t=.23, separation .092 SE |

The same edge frequencies work at both momenta with different positive weights. Both witnesses match the reported initial moments algebraically. They do not establish a simultaneous confidence result, since only marginal errors are archived. Neither the good exponential fit nor equality between the initial derivative and the f-sum centroid distinguishes these spectra.

## Experimental design consequence

If only the marginal variances are known and covariance is otherwise unrestricted, a fixed linear contrast with coefficients a_i has worst-case standard error sum |a_i| sigma_i. The upper bound is the triangle inequality for standard deviations and is attained by a rank-one covariance that aligns the signs. Its guaranteed separation-to-noise ratio cannot beat the best single lag, by the weighted triangle inequality. This is a minimax statement about fixed linear contrasts with unknown covariance, not a bound after actually estimating covariance. It favors keeping the independent-run blocks, unaveraged polarizations, and a genuinely independent dressed probe, rather than treating 51 nearby lags as independent. For the spin-1 initial design, t=.40 at q=pi/3 is a natural scalar checkpoint for this specified alternative.

Replay (Python standard library). Pass the archived [spin-1 JSON file](https://github.com/wilcompute/W33-Theory/blob/b67d912bff115a0e202d1ac66406d6f41db93dc0/data/explore_pass12795_omega_S1_U0.5_b1.5_L6.json) as the first argument.

```python
import json, math, sys
with open(sys.argv[1]) as f:
    d = json.load(f)
a, b = 4.999999, 6.000001
for q in d["q"]:
    k, m = q["k"], q["omega_SMA"]/q["k"]
    p = (b-m)/(b-a)
    assert 0 < p < 1 and a < 5 < 6 < b
    assert abs(p*a+(1-p)*b-m) < 1e-13
    pointwise = []
    for i,(c,s) in enumerate(zip(q["C"],q["C_err"])):
        t=i*d["Tgen"]
        line = q["C"][0]*math.exp(-t*k*m)
        alt = q["C"][0]*(p*math.exp(-t*k*a)+(1-p)*math.exp(-t*k*b))
        pointwise.append(((alt-line)/s, t, abs(alt-c)/s, abs(line-c)/s))
    print(q["q"],m,p,max(pointwise)[:2],
          max(r[2] for r in pointwise),max(r[3] for r in pointwise))
```

For joint-probe spectral bounds see [Abbott, Jay and Oare](https://arxiv.org/abs/2508.01377). This note provides a concrete scalar benchmark for that harder test; it does not analyze the spectral support of the separate dynamical-charge Pass 12796.
