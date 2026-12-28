---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution
desc: |
  Expand the critical power into measures on prefixes.
  Keeping the residual coordinate gives a coupling for the
  log height, the root, and the sampled length.
tags: []
sources: []
created: 2026-12-26T08:13:57Z
updated: 2026-12-26T08:13:57Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/distribution

***

For [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|L15437]]. Assume $C<\infty$. Write $Q$
for independent bits of bias $\theta$, $w_j$ for their
prefix of length $j$ and $\tau_k=\inf\{j:c(w_j)\ge k\}$.
Use $D_t$ for $t\ge1$, $a(w)$, and $T_w$ from
[[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|the scalar recursions]]. For the terminal measure
use $D_{\rm end}=|R_0|^r$. We take the variation norm of a
signed measure to be its total absolute mass.

## 1. Expanding the power

For $k\ge1$ the exact identity is

$$
 \begin{aligned}
 |R_k|^r\,du
   &=\sum_{w:\ c(w)<k} Q(w)(F_w)_*(D_{k-c(w)}\,du)\\
   &\quad+\mathbb E_Q\left[\mathbf1_{c(w_{\tau_k})=k}
                          (F_{w_{\tau_k}})_*(D_{\rm end}\,du)\right].
 \end{aligned}                                                     \tag{19}
$$

At each node keep the cross term there and expand the separate
powers. Haar change of variables gives $Q(w)=3^{-d}a(w)^r$.
An ordinary overshoot contributes zero. For projections the
mass still to expand at depth $j$ is at most
$\max_{0\le t\le k}M_t\Pr_Q(\tau_k>j)\to0$. The projection
terms are positive. For signed sources the row tree is finite
and (19) is a signed sum.

Put $D=|m|^r\Phi(A,B)$. We have

$$
                \sum_{t=1}^k\|D_t-D\|_1=o(k)                      \tag{20}
$$

for projections and nonnegative sources. Indeed $D_t\to D$
in measure by the first norm convergence. By (6) the sum
of their integrals is $\theta(M_k-M_0)$ for projections and
$M_k-M_0+a\theta M_{k-1}$ for rows. Thus the average tends
to $|m|^r C$ by (2). Also $\int\min(D_t,D)\,du\to\int D\,du$
by domination. This proves (20). Under the hypotheses of (3),
even for signed sources, the sum is $O(1)$ by (9).

At each fixed cost the total $Q$ weight of all prefixes
is at most one for rows and $1/\theta$ for projections by
the geometric waiting time to the next one. The terminal
term has bounded mass. Substitution in (19) gives

$$
 \left\|\,|R_k|^r\,du-|m|^r C\,\mathbb E_Q
          \sum_{j<\tau_k}(F_{w_j})_*\pi\right\|_{\rm TV}=o(k),    \tag{21}
$$

with $O(1)$ under (3). These comparisons hold with the
prefix and residual retained on the disjoint union of
copies of $\mathbb Z_3$ indexed by the word. For a general
signed source (21) on the root alone follows by centering
as shown below.

## 2. Sampling the prefix

Assume $m\ne0$. Replacing $\tau_k$ by
$n_k=\lfloor k/\lambda\rfloor$ costs $O(\sqrt k)$ in (21).
Indeed the centered cost walk stopped at $\tau_k$ has second
moment equal to the variance of one cost times
$\mathbb E_Q\tau_k=O(k)$, by orthogonality of its stopped
increments. The mean bound follows from the negative binomial
waiting time for projections and $\tau_k\le k$ for rows.
The overshoot is bounded, proving
$\mathbb E_Q|\tau_k-n_k|=O(\sqrt k)$. Normalizing the two
measures now gives the stated experiment, with error
$O(k^{-1/2})$ under (3).

For nonnegative sources and projections, couple the normalized
right side of (19), retaining the prefix and residual, to the
experiment with probability of disagreement $o(1)$. Such a
coupling takes the common part of the laws first. We claim

$$
                         \ln R_k(y)=\ln a(w_N)+O_{\Pr}(1).         \tag{22}
$$

Here $y$ is sampled from the actual power law. For roots
with positive weight and each node through first crossing set

$$
         p_w=\frac{a(w)\mathbf1_{[w]}(y)
                       R_{k-c(w)}(T_w y)}{R_k(y)},
$$

with value zero outside the ball and at overshoots.
These shares split additively down the tree by the original
row equation. Given $y$, the chance that the label in (19)
lies at or below $w$ is $p_w^r$, by the same identity in
that subtree and the affine density factor. Stop each path
when $p_w\le e^{-u}$ for the first time. The sum of the
shares over this prefix-free collection is at most one.
Thus the sampled node has $p_w\le e^{-u}$ with probability
at most $e^{-(r-1)u}$.

With probability tending to one the sampled cost remainder
$t=k-c(w_N)$ is positive and tends to infinity in probability.
Indeed in the approximation before replacing $\tau_k$ the
normalized mass at each remaining cost is $O(1/k)$, and
the coupling costs $o(1)$. The residual coordinate has law
$\pi$ independent of that cost in the same approximation.
Since $R_t\to m f$ in measure and $\pi$ is absolutely continuous
and carried by $0<f<\infty$, the log residual is tight.
Taking logs in the share formula proves (22).

## 3. Signs

For any bounded signed $g$, put $\bar g=\int g\,du$ and
$X_k=Z_k^a(p,1)$. The mean-zero case of (2) gives

$$
                  \|R_k-\bar g X_k\|_r=o(k^{1/r}).
$$

Hölder and the mean-value theorem therefore give
$\||R_k|^r-|\bar g X_k|^r\|_1=o(k)$, proving (21) on
roots and the normalized experiment for nonzero mean.
The sharper variation bound under (3) already follows
from the signed expansion and (9), without using positivity.
For the coupling at nonzero mean use the full row experiment
and couple the roots to agree with probability $1-o(1)$.
Under the law proportional to $X_k^r\,du$ the ratio
$R_k/(\bar g X_k)$ tends to one in probability by the same
norm estimate. Thus (22) holds with $\ln|R_k|$.

## 4. The joint limit and moving powers

The logarithm of $a(w_N)$ is the sum of $N$ independent
increments with law $V$ of L15436 given $N$. We have
$N\to\infty$ in probability and $\lambda N/k$ converges to
uniform measure on $[0,1]$. At each fixed trit depth a fixed
sufficiently long initial segment determines the root there
except with arbitrarily small probability, by the binomial
tail at bias $\theta$. This segment contributes $o_{\Pr}(1)$
to the normalized fluctuation. Conditionally on its bits
and on $N$ apply the central limit theorem to the remaining
independent increments. Approximating continuous root tests
by finite trit tests and using (22) gives (4).

In particular $\ln|R_k|/k$ converges jointly with the root
to $\nu x/\lambda$ with $x$ uniform and independent of the
limiting root. On $|R_k|\ge1$ this scaled logarithm is at
most $\ln3+O_g(1/k)$ by domination by $3^k\max(1,\|g\|_\infty)$.
Thus exponentiating and taking fixed derivatives in $s$
gives the desired limit locally uniformly on compact sets,
by boundedness and equicontinuity there. The region
$|R_k|<1$ costs $O(1/k)$ in the unnormalized expression (5),
also after fixed derivatives, since the real part of the
exponent is at least $r/2$ for large $k$. Use (2) to restore
the prefactor. When $m=0$ the same bounds and $M_k=o(k)$
give zero directly.
