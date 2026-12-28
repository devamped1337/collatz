---
name: theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/escape
desc: |
  The positive part of the difference between earlier and
  later visit counts recovers the masses of escaping components.
  The two-date version needs only the largest entries for
  the total mass.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/escape

***

This proves the finite escape tests of [L15483](_index.md).
Use the path blocks $M_{r,s}^w$ and positive mixtures
$H_{r,s}$ of the [main proof](_proof.md). Write $a_+$
entrywise for the positive part of a real sequence $a$.

## 1. The surplus of earlier visits

For $r\ge0$ and $N\ge1$ put
$$
   L_{r,N}^w=M_{r,r+N}^w-M_{r+N,r+2N}^w,\qquad
   L_{r,N}=H_{r,r+N}-H_{r+N,r+2N}.
$$
For every $w$, $r$, and $N$ one has
$$
         0\le (L_{r,N}^w)_+(y)\le1,\qquad
         \|(L_{r,N}^w)_+\|_q\le N^{1/q}
                  \quad(1\le q<\infty).                        \tag{1}
$$
Each transient site occurs at most once. If a cycle site
of period $P$ occurs in the earlier block then it occurs at
most $\lceil N/P\rceil$ times there and at least
$\lfloor N/P\rfloor$ times in the later one. This proves
the pointwise bound, and at most $N$ sites can contribute.

The sign matters. For a start $2^{N+1}$ the first $N$
sites miss the ordinary cycle, and all of the next $N$ sites
are on it. The norm of the unmodified difference in $\ell^2$
is at least $N/\sqrt2$. Even a cancellation of all complete
periods in the common cyclic part of two blocks would leave
a possible surplus of this size in the later block.

For each fixed cyclic start the positive surplus is supported
on finitely many sites independent of $N$ and $r$. By (1)
its $q$-norm is $o(N^{1/q})$ for every finite $q$. Positive
part is subadditive and the weights $a_w$ sum to $c$.
Dominated convergence therefore gives the same estimate for
the positive surplus of the mixture on all cyclic components.

On escaping components the mixture has disjoint support
from all cyclic components. As in §4 of the main proof,
replace each head's path by the path of the representative
$z_C$. The error for each fixed head is bounded in first
norm, uniformly in the starting date $r$, by the two fixed
meeting offsets times an absolute constant. In $q$-norm
it is at most $2(2N)^{1/q}$ uniformly in the head.
Pass through the weighted sum by dominated convergence,
then take positive parts using the 1-Lipschitz bound.
The two consecutive blocks of a representative are disjoint,
and representatives from distinct components never meet.
Combining the cyclic and escaping terms gives, uniformly
in $r\ge0$,
$$
 \left\|(L_{r,N})_+-c\sum_{C\in\mathcal E}d_C M_{r,r+N}^{z_C}
 \right\|_q=o(N^{1/q}),\qquad 1\le q<\infty.                   \tag{2}
$$

## 2. A finite row with the total mass

Let
$$
     U_N(y)=[y\le3^{2N}]\big(2\mu_{3N}(y)-\mu_{4N}(y)
                                   -\mu_{2N}(y)\big)_+ .
$$
Only finite preimage sums enter, with $x\le2^{4N}3^{2N}$
sufficient. For $2N<n\le4N$ the periodic $P_n$ in (1)
of the main proof vanishes through $3^{2N}$. Replacing the
signed increment through $3^{2N}$ by $D_n$ changes only
transported sources above $\min(2^n,3^{2N})$. This assertion
also covers $3^{2N}<2^n$. Any such source starts at $x$
satisfying
$$
 x+1>\min\big((4/3)^n,3^{2N}(2/3)^n\big)
                                   \ge(16/9)^N .
$$
The logarithmic moments in L13901 (6) bound its total cost
over these $2N$ dates by $O_D(N^{-D})$ for every fixed $D$,
using one more moment. By (3) of the main proof, subtracting
the two blocks and taking positive parts now gives
$$
             \|U_N-(L_{2N,N})_+\|_1=O(1).
$$
By (2), for $1\le q<\infty$,
$$
 \left\|U_N-c\sum_{C\in\mathcal E}d_C M_{2N,3N}^{z_C}
       \right\|_q=o(N^{1/q}).                                  \tag{3}
$$
The coefficient sequence on the right of the subtraction
has exactly $N$ occurrences of $c d_C$ per escaping component,
counting equal values separately. Its norm gives the claimed
limit. The case $q=1$ gives the total natural density of
escapes times $c$ after division by $N$. Indeed the component
densities sum to one. Approximate the components of either type
from inside by finite unions, then apply the bounds to both
a set and its complement.

On the union of the representative frequencies, (6) of
the main proof applies. Convolution with $\widehat\varphi$
is bounded on $\ell^q$, so the error in (3) remains of
the same order after localization. This proves the localized
coefficient statement. Using (5) of the main proof at $q=2$
and Parseval for the error gives the corresponding second
norm bounds on every nonempty open arc.

## 3. Recovering the sorted densities from two dates

Set
$$
 A_N(y)=[y\le3^N](2\mu_N(y)-\mu_{2N}(y))_+,\qquad
 Z_N(y)=[y\le3^N](L_{0,N}(y))_+ .
$$
By (4) of the main proof and the positive part inequality,
$\|A_N-Z_N\|_2=O(1)$. The two-date estimate is in second norm
because the periodic terms need not disappear. By (2) above
at $q=1$,
$$
    \left\| Z_N-c\sum_{C\in\mathcal E}d_C M_{0,N}^{z_C}
                 \right\|_1=o(N).
$$
Indeed each fixed representative block lies below the cutoff
for all large $N$ by $T^j z_C+1\le(3/2)^j(z_C+1)$.
The discarded first norm divided by $N$ tends to zero by
dominated convergence.

Sort nonnegative entries into decreasing order, allowing
ties and padding by zeros. Sorting contracts first and second
norm distances. For finite lists this follows by uncrossing
a pair of mismatches, since for $a\ge b$ and $s\ge t$,
$$
       |a-s|^q+|b-t|^q\le |a-t|^q+|b-s|^q
                         \qquad(q=1,2).
$$
The first inequality follows by monotonicity of
$|x-t|-|x-s|$ in $x$ and the second by expansion. For
summable lists use finite truncation, since the sorted
truncations increase entrywise and their totals converge.

Let $b_1\ge b_2\ge\cdots$ be the sorted escaping densities.
The model sequence in the first norm estimate sorts to
$c b_{\lceil k/N\rceil}$ at rank $k$. Keep the first
$K_N=\lfloor N^{3/2}\rfloor$ ranks of the sorted $A_N$,
setting all other entries to zero. On the retained ranks
the change from the sorted $Z_N$ costs $O(\sqrt{K_N})=o(N)$
in first norm by Cauchy–Schwarz. The tail of the model past
$K_N$ costs at most $cN\sum_{j>\lfloor K_N/N\rfloor}b_j=o(N)$.
Hence the total first norm error from the model after
this truncation is $o(N)$.

Reading rank $\lceil tN\rceil$ at $t>0$ makes the integral
of the absolute error equal to the first norm error divided
by $N$. This proves convergence in $L^1(0,\infty)$ to
$c b_{\lceil t\rceil}$. For each nonintegral $t>0$, bound
the decreasing function at $t$ above and below by its means
on small intervals to its left and right contained in the
same unit interval. Both means tend to $c b_{\lceil t\rceil}$,
proving the rank limit.
