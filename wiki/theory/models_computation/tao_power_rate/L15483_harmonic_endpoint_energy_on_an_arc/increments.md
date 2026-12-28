---
name: theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/increments
desc: |
  Every fixed open arc detects the signed change forced by a
  miss, even after fitting the ordinary cycle. The first norm
  of localized Fourier coefficients detects all missed mass.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/increments

***

This proves the increment comparisons of
[the statement](_index.md). Use $G_n=F_n-F_{n-1}$, and let
$D_n^*$ be the signed row $D_n$ of L15482 restricted to
$y>2$. Write $\mathcal F_n(t)=\sum_{y>2} D_n(y)e(yt)$,
where $e(t)=\exp(2\pi i t)$. As on the card, the two
coefficients of $e(t),e(2t)$ can be fitted separately
at every $n$.

## 1. Uniform approximation by separated polynomials

Use [the main proof](_proof.md) (1) and (2). Up to the two
fitted terms, $G_n=\mathcal F_n+o_{L^2}(1)$. This error
also tends to zero in $L^1$ on the circle. Fix a tilt as in
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]],
and use its notation for the classes, weights, and signed
class sums. Given $\epsilon>0$, keep a finite list of source
pairs $(v,h)$ from
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_proof|L15482, proof (2)]]
with total omitted variation below $\epsilon$. For all large
$n$, each listed pair with a visit to one contributes only
at $1,2$. For missed classes on this list, the location
$T^{n-h}v$ is common within each class and distinct between
classes. Two different such locations cannot agree after
any equal number of steps, since then the pairs would be
equivalent. They never reach $1,2$.

Consequently for each sufficiently large $n$, $\mathcal F_n$
differs in coefficient first norm by at most
$\epsilon+o(1)$ from a polynomial $Q_n$ with terms at these
missed locations. Its coefficients are the partial sums of
$\nu$ over the list, with first norm error at most
$\epsilon$ from the full sequence on classes, padding with
zeros. The locations together with $1,2$ are separated
under iteration as in §2 of the main proof.

## 2. The two arc norms

Apply (5) of the main proof to $Q_n$ with arbitrary
additional coefficients at $1,2$. Take the infimum and
use the approximation in §1, then let $\epsilon$ decrease
to zero. For each fixed nonempty open arc $I$ this gives
$$
 \liminf_n R_{n,1}(I)\gg_I\|\nu\|_\infty,\qquad
 \liminf_n R_{n,2}(I)\gg_I\|\nu\|_2 .                          \tag{1}
$$
Taking the ordinary terms out of $G_n$ and using Parseval
gives $\limsup_n R_{n,2}(I)\le\|\nu\|_2$. By L15482 (B)
the two lower bounds in (1) control respectively $\|a\|_\infty$
and $\|a\|_2$ at this tilt. At tilt $1/128$ both are therefore
$\gg_I1/m$ for a least miss $m$.

## 3. Localized Fourier coefficients

Fix a nonzero smooth $\varphi$ supported in $I$ and
$L_n=\lfloor(3/2)^n\rfloor$. The term $R_n$ in (1) of the
main proof is negligible in coefficient first norm, also
after convolution with $\widehat\varphi$. For the term $P_n$
there, first project the convolution to $|k|\le L_n$.
Only indices of $\widehat\varphi$ with absolute value at
least $3^{n-1}/2$ can contribute for large $n$, since
$P_n$ vanishes through $3^{n-1}$. By Cauchy–Schwarz and the
second norm convolution bound, its cost in the retained
first norm is at most
$$
 (2L_n+1)^{1/2}\|P_n\|_2
        \sum_{|j|\ge3^{n-1}/2}|\widehat\varphi(j)|=o(1).
$$
The prefactor of the sum is bounded by (2) of the main proof.

For the fixed finite list in §1, all frequencies of $Q_n$
are at most $L_n/2$ for large $n$ by (10) of the main proof.
The same holds for the two arbitrary fitted frequencies.
For $P$ equal to this enlarged polynomial with coefficients
$b_\ell$, the cost of dropping indices $|k|>L_n$ in (6) of
the main proof is at most
$$
                 \|b\|_1\sum_{|j|>L_n/2}|\widehat\varphi(j)|.
$$
Absorb this tail in the lower bound from (6). The argument
is uniform even in unbounded choices of the fitted coefficients.
For the upper bound choose both coefficients of the residual
at $1,2$ equal to zero. With the error from §1 costing at most
$\|\widehat\varphi\|_1(\epsilon+o(1))$, we obtain
$$
 \|\nu\|_1\ll_\varphi\liminf_n C_n(\varphi)
 \le\limsup_n C_n(\varphi)\ll_\varphi\|\nu\|_1
$$
by letting $\epsilon$ decrease to zero. At tilt $1/128$
this norm is comparable with $\|a\|_1=c d$, with $d$ the
total density of misses. These estimates use the fitted
increment. No sum of absolute values of the untruncated
periodic tail is assumed.

## 4. Harmonic parity

By §5 of the proof of L15482 and the delay lower bound of
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]],
$$
    d\ll\liminf_N B_N/N\le \limsup_N B_N/N\le c d.
$$
For the lower bound, the truncated delay divided by $N$
tends under the tilted minimum law to the missed mass by
dominated convergence. This mass is $d$ since the weights
$a_v$ at $1/128$ equal $c$ times that law by
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|L13901, after (1)]],
and their component totals are $c d_C$.

Fix $0<p<1$ with $\sum_{v\in\mathcal H}v^{-p}<\infty$
at some allowed tilt. Then $\sum_\xi a(\xi)^p<\infty$
by subadditivity and $a_v\ll1/v$. The total $c d$ is
the same at every tilt. For nonnegative $b$ with bounded
$p$-power sum, factoring out the maximum or using Hölder gives
$$
       \|b\|_1\ll\min\left\{\|b\|_\infty^{1-p},
                    \|b\|_2^{\,2(1-p)/(2-p)}\right\}.
$$
Indeed write each $b_i$ as the product of $(b_i^p)^{1/(2-p)}$
and $(b_i^2)^{(1-p)/(2-p)}$. Apply this to $a$ and (1).
For the analogous estimate from $V_N$ suppose that
$\liminf_N V_N/\sqrt N$ is finite. Then the cyclic
estimate in the main proof excludes extra cycles. The
only misses are escapes, and $V_N$ agrees for $N\ge2$
with the distance fitting all sites of period at most $N$.
The sequence $(c d_C)_{C\in\mathcal E}$ has bounded $p$-power
sum by the same grouping of heads, now by components.
The escape estimate and the second interpolation bound
give the result.
