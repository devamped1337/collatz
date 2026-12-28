---
name: theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_proof
desc: |
  Sum crossing intervals at a common input before
  taking variation. Apply rotation discrepancy to
  short blocks of lags for first differences and
  to binomial level sets for the centered errors.
tags: []
sources: []
created: 2026-12-27T03:51:07Z
updated: 2026-12-27T03:51:07Z
---

# theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/_index|L15898]].
We use the input residue estimate and the binary
recursion to control the sources. A polynomial
denominator bound suffices for the rotation estimates.

## 1. Two families of sources

The recursion (4) of the
[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_proof|proof of L15647]]
gives $L_n=\sum_{r=0}^n P^{n-r}f_r$. The operator $P$
preserves the phase mean. Thus the same identity holds
with $L_n-d_n$ and $f_r^\circ$. Integrating the individual
reciprocal crossings gives $d_n=D'_n/\ln2$ in the
notation of
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]],
since the integral from $\log_2 Z_n$ to $\log_2 Z_{n+1}$
of $2^{-v}\,dv$ equals the reciprocal drop divided by
$\ln2$. Also L15647 (5) summed over input blocks gives
$$
                     \sup_s\sum_r|f_r(s)|\ll1.                \tag{4}
$$

Write $f_r=e_r+a_r$. Put $f_0$ entirely in $e_0$.
For $r\ge1$ on the block $2^l\le x<2^{l+1}$ put the
terms with $r-1<l$ in $e_r$ and the rest in $a_r$.
Use zero at negative dates. Let the bounded variation
norm include the supremum and variation on the phase
circle.

For any one start the sum of $W_t(x;s)$ over consecutive
dates $u\le t<v$ counts precisely the boundaries in
$[Z_u(x),Z_v(x))$. Its variation norm is $O(1/x)$.
Indeed the sum of reciprocal boundaries at least $z$
is $2^{1-\{s-\log_2 z\}}/z$, including the value $2/z$
at ties. Subtract the two endpoint functions.

For $a_r$, group in each block by $(T^lx,J_l(x))$.
Each group has common crossings for all $r-1\ge l$.
Replace the coefficient of each representative,
$\tfrac12\sum_x(3[x\equiv2\bmod3]-1)$ over its group,
by its absolute value to define $g_r\ge|a_r|$. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at step one, length $2^l$, modulus three, and time $l$,
the absolute coefficients in the block sum to
$O(2^l(1+l)^{-2})$. For any finite interval $I$ of
source dates the restriction $r-1\ge l$ still gives
consecutive dates within the block. Hence
$$
 \left\|\sum_{r\in I}a_r\right\|_{BV}
 +\left\|\sum_{r\in I}g_r\right\|_{BV}\ll1,\qquad
                     \sum_r\int_0^1 g_r\ll1 .                 \tag{5}
$$
The last bound follows by positivity.

For $e_r$, the early absolute estimate in the proof
of L15647 (5) costs $O((1+t)2^{-l}3^{t/2})$ per block
at crossing date $t=r-1<l$. The initial $L_0$ has
block cost $O(2^{-l})$, also for $l=0$. Consequently
$\sum_r\|e_r\|_\infty\ll1$. Deleting all blocks $l\ge B$
for integer $B\ge1$ costs $O(e^{-cB})$ in this last
sum for some $c>0$. The retained sources vanish for
$r>B$ and each has variation norm $O(B)$, by summing
the individual $O(1/x)$ estimates.

## 2. Rotation of a function of bounded variation

For a convergent denominator $q$ of $\theta$ the sum
of $F^\circ$ at $q$ consecutive rotation points is
$O(\|F\|_{BV})$ uniformly in the initial phase. Indeed
the points are within $1/q$ of a translated uniform
mesh. Every interval has bounded counting discrepancy,
with either endpoint convention. Integrate this estimate
against the variation, or approximate by step functions.

By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
successive denominators satisfy $q'<360q^{133/10}$.
Thus the largest denominator $q\le m$ is
$\gg m^{10/133}$. For $m$ consecutive points, first
take all complete blocks of length $q$. The remainder
has length at most $m/2$, since either $q\le m/2$
or a complete block uses more than half the points.
Iterating and summing the geometric bound gives
$O(m^{1-10/133}\|F\|_{BV})$ for the centered sum.

Put $\alpha=5/133$, $b_i(j)=2^{-i}\binom ij$ with zero
extension for impossible counts. It follows that
$$
               \|P^i F^\circ\|_\infty
                   \ll(1+i)^{-\alpha}\|F\|_{BV}.              \tag{6}
$$
Indeed $P^i$ weights the rotations by $b_i(j)$. Each
positive superlevel set of a binomial row is an interval
of indices. Its cardinality $m(t)$ at height $t$ has
integral one over $0<t\le\max b_i$. Thus the integral
of $m(t)^{1-2\alpha}$ is at most $(\max b_i)^{2\alpha}$
by concavity. Use the peak bound $O((1+i)^{-1/2})$.

## 3. Time differences

Write $S F(s)=F(s+\theta)$, so $P=(1+S)/2$. The kernel
multiplying $f_{n-i}$ in $\Delta^h L_n$ is
$$
 K_{i,h}=\sum_{k=0}^{\min(h,i)}(-1)^k\binom hk P^{i-k}.
$$
For $i\ge h$ this equals $(P-1)^hP^{i-h}$. Each finite
list of initial lags costs $O_h(1)$ in absolute sum
over $n$ uniformly in $s$ by (4), for a list of length
bounded in terms of $h$.

For a dyadic $J\ge2h$ let
$B_{J,h}(n,s)=\sum_{J\le i<2J}K_{i,h}f_{n-i}(s)$.
The absolute coefficient sum of $(P-1)P^l$ as a
polynomial in $S$ is $O((1+l)^{-1/2})$, since its
coefficients are half the adjacent differences of a
unimodal binomial row. Split $i-h$ as evenly as possible
among $h$ such factors. Convolution gives coefficient
sum $O_h(J^{-h/2})$ for $K_{i,h}$. Thus (4) yields
$$
              \sup_s\sum_n|B_{J,h}(n,s)|\ll_h J^{1-h/2}.      \tag{7}
$$
This sums over dyadic $J$ for $h=3$.

For $h=2$ split $i-2$ instead among two first difference
factors and one ordinary binomial factor. Applying the
peak bound to the last factor gives $O(J^{-3/2})$ per
coefficient. At fixed $n$ and shift $j$ the sum over
$i$ of $|f_{n-i}(s+j\theta)|$ is bounded by (4).
There are $O(J)$ shifts, so
$\sup_{n,s}|B_{J,2}(n,s)|\ll J^{-1/2}$.

For $h=1$ the coefficient of $S^j$ is
$(2j-i)b_i(j)/i$ by the adjacent binomial identity.
On $t\sqrt J\le|j-i/2|<(t+1)\sqrt J$, $t\ge0$ integral,
it is bounded in absolute value by $Ce^{-ct^2}/J$,
using the binomial peak and successive ratios.
The terms from $e_{n-i}$ together cost $O(J^{-1/2})$
by the coefficient sum and $\sum_r\|e_r\|_\infty\ll1$.

For the other terms use $g_{n-i}$ and partition the
lags into $O(\sqrt J)$ consecutive intervals $I$ of
length at most $\sqrt J$. In each interval the possible
indices $j$ of a band lie in an interval of length
$O((1+t)\sqrt J)$. Use the coefficient bound, then
sum $G_I=\sum_{i\in I}g_{n-i}$ on the whole index
interval by positivity. Pad to complete blocks of the
largest convergent denominator $q\le\sqrt J$. By (5)
the rotation estimate costs at most
$$
 \frac{Ce^{-ct^2}}J(1+t)\sqrt J\left(\int G_I+1/q\right)
$$
including the coefficient bound. The integrals sum
to $O(1)$ over $I$. Summing over $I,t$ gives
$$
          \sup_{n,s}|B_{J,1}(n,s)|
             \ll J^{-1/2}+1/q\ll J^{-\alpha}.                \tag{8}
$$

For a fixed phase the sum of $p$th powers in each
dyadic block is bounded by (7) times the supremum
bound to the power $p-1$. For $h=1$ this costs
$O_p(J^{1/2-\alpha(p-1)})$, for $h=2$ it costs
$O_p(J^{-(p-1)/2})$. The exponents are negative
in the respective ranges in (1). Even after taking
$p$th roots these bounds sum over dyadic $J$.
The triangle inequality in $\ell^p$ proves (1).

In particular successive differences tend to zero at
every fixed phase. By L15647 the lower limit there is
$\lambda$. For every finite number strictly between
the lower and upper limits, arbitrarily late crossings
of that number have overshoot tending to zero. The
endpoints are themselves subsequential limits, also
for infinite upper limit. This proves the interval
assertion.

## 4. The centered error

For the $e_r$ part of $\sum_{r\le n}P^{n-r}f_r^\circ$,
retain blocks below $B=\lceil C\ln n\rceil$ with $C$
large enough to make the error $O(n^{-2})$ by Section 1.
The same bound applies after any restriction on source
dates. Each of the $O(B)$ retained terms has variation
norm before rotation $O(B)$, and $n-r\ge n-B$.
By (6) the resulting sum is $O(n^{-\alpha}\ln^2 n)$
for large $n$, sufficient for both (2) and (3).

Take $0<\epsilon<\alpha$. For $a_r$ with $r\le n^\epsilon$,
(5) on singletons and (6) give $O(n^{\epsilon-\alpha})$,
again sufficient. For $N\le n<2N$ let
$$
                    G_N=\sum_{N^\epsilon\le r<2N}g_r .
$$
The remaining dates satisfy $n^\epsilon<r\le n$.
Use $|a_r^\circ|\le g_r+\int g_r$ and reorder by lag
$i=n-r$. For each $i$ the source dates are distinct
as $n$ varies. Positivity and (5)–(6) give
$$
 \begin{aligned}
 \frac1N\sum_{N\le n<2N}
   \left|\sum_{n^\epsilon<r\le n}P^{n-r}a_r^\circ(s)\right|
    &\le\frac1N\sum_{i<2N}P^i G_N(s)+2\int G_N\\
    &\ll \int G_N+N^{-\alpha}.
 \end{aligned}                                                \tag{9}
$$
For $N=2^j$ with $j\ge1$ the weight in (2) now costs
$O(1/j)$ times the last bound. For each $r$ the relevant
$j$ satisfy $\log_2 r-1<j\le(\log_2 r)/\epsilon$, so
their weights sum to $O_\epsilon(1)$. Since $\sum_r\int g_r$
is finite, summing (9) proves (2).

For (3) repeat (9) with the summation restricted to
$\delta n\le r\le n$ and use $G_N=\sum_{\delta N\le r<2N}g_r$.
Each $r$ now occurs on only $O_\delta(1)$ dyadic scales.
The last bound of (9) therefore sums without the extra
factor $1/j$, proving (3).
