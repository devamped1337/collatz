---
name: theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence
desc: |
  Compare the two independent counts with a single binomial,
  check the Fourier transform by its moments, and compute the
  same smoothed correlation from interval integrals and from
  the coefficients of the mark of visiting five.
tags: []
sources: []
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence

[[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_index|..]]

[[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.

The checks follow [[theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/_proof|the proof]].

## Counts

Enumerate the joint binomial weights at each pair of lengths
$m,m+d$ used in (8), for every possible value of the wrap
$d$. Determine these values from the bit length of $3^\ell$.
Compare the full histogram of $J-J'+\ell$ with a binomial
of length $2m+d$ translated by $\ell-m-d$. Use exact integers.
The quick run uses $m=3$ and $0\le\ell\le3$. The full run
also uses $m=17$ and $0\le\ell\le12$.

## Transform

Check the even moments in (9) against derivatives at zero
in (10), with the common factor $V$ removed. For moment
$2r$ divide by $2\sqrt b/(a^{2r+1}\sqrt\pi)$. The integral
of the translated complementary error function gives
$$
 \sum_{j+k=r}\binom{2r}{2j}
        \frac{j!\,b^j}{2j+1}
        \frac{(2k)!\,(1-b)^k}{4^k k!}
$$
by integration by parts and the even normal moments.
Differentiating (10) and removing the Fourier factor
$(-2\pi i)^{2r}$ gives
$$
 \frac{(2r)!}{4^r r!}\sum_{j=0}^r
          \binom rj\frac{(-b)^j}{2j+1}.
$$
Compare the two rational numbers at $b=1/2$ through $r=4$.
The full run adds $b=1/8,2/3,19/20$ through $r=10$.

## Finite octaves

Take the indicator of visiting five. Iterate on each integer
in the octave until reaching one or five, failing if still
undecided after the tested 256 sites. Compute $C_h(\ell)$
by two methods.

1. Integrate the Fejér kernel against the mark on each
   maximal interval of ones. Multiply the two smoothed
   values at the rotation lag and average on $2N-1$ equally
   spaced points, then subtract the squared mean. The grid
   integrates the product exactly since its Fourier degree
   is at most $2N-2$.
2. Integrate each Fourier coefficient on the individual
   cells for integers with mark one. Sum over positive
   frequencies with the squared triangular weights of (11)
   and the cosine of the rotation phase, doubling for the
   negative frequencies.

Use 192-bit real balls in `python-flint`. Require the
difference enclosure to contain zero and lie inside
$(-2^{-100},2^{-100})$. Also require positive smoothed
energy off the zero mode. The quick run uses $(h,N)=(5,4)$
with lags $0,1,3$. The full run adds $(8,8)$ with lags
$0,1,2,5,13$.

These tests cover finite identities and normalizations.
They do not check the asymptotic mark estimates, prove
weak convergence, or decide whether an orbit misses one.
