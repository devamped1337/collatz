---
name: theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_proof
desc: |
  An entropy inequality controls predictors using a distant
  suffix. A mixture with a prescribed terminal path gives
  counterexamples outside the stated range of marginals.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_proof

***

For [[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|L15431]] use the shifted-weight estimate
and strict profile construction of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]].
The [interior law](interior.md) uses the prediction estimate
proved here.

Take **forward** bits
$e_1,\ldots,e_n$ of paths ending at one positive integer
$y$ under $T(2v)=v$, $T(2v+1)=3v+2$. Write
$\theta=\log_2 3$, $r=1/\theta$, $f(v)=H_2(v)-\theta v$
in bits. For any consecutive block $D$ let
$$
      A(D)=\max_{\text{suffix }S\text{ of }D}
                 \left(\theta\sum_{i\in S}e_i-|S|\right)
$$
including the empty suffix. Write $A$ for the whole-word
maximum. We have $A\le\log_2 y$ by the inverse state formula.

## 1. The entropy inequality

Assume $\mathbb E A=o(n)$. First use a profile
$p_i\in[a,b]$ with
$$
 0<a\le b\le1/2,\qquad (3b)^r(1-a)^{1-r}\le1,\qquad
          \sum_i|\Pr(e_i=1)-p_i|=o(n).                       \tag{1}
$$
Alternatively take constant $p_i=p\in[p_0,1/2]$, $p_0>0$,
and assume just the exact count $\sum e_i=np$ in place
of the marginal condition.

For $v_i=p_i-\xi$ with $\xi\ge0$ sufficiently small use
$$
            W_{\mathbf v}=\prod_i(3v_i)^{e_i}(1-v_i)^{1-e_i}.
$$
For a fixed pattern of length $l$ let $g_i$ be its indicator
at start $i$, $m_i(\mathbf v)$ its independent probability
there. Sum only over starts where the whole pattern fits.
For arbitrary coefficients $|c_i|\le1$ put
$Z_{\mathbf v}=\sum c_i(g_i-m_i(\mathbf v))$. At every
target the [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|weighted proof of L15430]]
gives constants $\kappa,C>0$ such that
$$
       \ln\sum W_{\mathbf v}\exp(t Z_{\mathbf v}-C A)
           \le C t^2 n+o(n),\qquad |t|\le\kappa\xi .          \tag{2}
$$
Here we use (5) of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] on reversed bits with all data
reversed. For constant $p$ use its constant-bias variant,
with uniform constants over the compact interval.

For any positive weights $w$ on the words,
$$
                  H+\mathbb E\ln w\le\ln\sum w,
$$
where $H$ is entropy in natural units. This follows by
Jensen on $w$ divided by the sampling probabilities on
their support. A word at a given target determines a unique
source. With $T_0=\sum f(p_i)$,
$$
   \mathbb E\ln W_{\mathbf p}=-(\ln 2)T_0+o(n),\qquad
   \mathbb E\ln W_{\mathbf v}
       \ge-(\ln 2)T_0-O(\xi^2 n)-o(n).                       \tag{3}
$$
Indeed logs of the individual factors are bounded. Replacing
the marginals by $p_i$ costs $o(n)$, or zero under the exact
count at constant bias. Shifting the biases then costs the
sum of binary relative entropies $O(\xi^2 n)$ by Taylor
expansion on a compact interval. Use (2) at $t=\xi=0$ to
get $H/\ln 2\le T_0+o(n)$.

Suppose now that $H/\ln 2\ge T_0-o(n)$. Use the signs of
$\mathbb E g_i-m_i(\mathbf p)$ as coefficients in (2) with
$t=\kappa\xi$, $\xi>0$. Since
$|m_i(\mathbf v)-m_i(\mathbf p)|\le l\xi$, (3) and the
entropy inequality give
$$
        \kappa\xi\sum_i|\mathbb E g_i-m_i(\mathbf p)|
                               \le O(\xi^2 n)+o(n).
$$
Send $n$ to infinity and then $\xi$ to zero. Thus each
fixed contiguous pattern has total absolute error $o(n)$.

## 2. Prediction from a suffix

Put $\mathcal F_j=\sigma(e_j,\ldots,e_n)$, trivial beyond
$n$. For every fixed pattern we prove
$$
 \lim_{d\to\infty}\limsup_{n\to\infty}\frac1n
      \sum_i\mathbb E
       \left|\mathbb E(g_i\mid\mathcal F_{i+d})
                         -m_i(\mathbf p)\right|=0 .           \tag{4}
$$

Split into consecutive blocks $D$ of length $d\ge l$
and a possible shorter final one. Under independent bits
with the prescribed probabilities, $\mathbb E A(D)$ is
bounded uniformly in $d$. Indeed choose $\delta>0$ small
so $(1+\exp(\delta\theta))\exp(-\delta)/2<1$, possible
because $\theta<2$. The exponential moment of the maximum
is bounded by summing the geometric bounds on the moments
for all suffix lengths. At fixed $d$ transfer the expectation
to the actual law in sum over complete blocks by applying
Section 1 to the finitely many length-$d$ patterns. Thus
$$
          \mathbb E\sum_D A(D)\le O(n/d)+o_d(n)+O(d).         \tag{5}
$$

In each complete block retain only internal pattern starts
and put
$$
        c_i=\operatorname{sgn}\big(
           \mathbb E(g_i\mid\mathcal F_{i+d})-m_i(\mathbf p)
                              \big).
$$
Extend the coefficients by zero on suffixes of probability
zero. These coefficients use only bits after their block.
Apply (2) to each block with its own penalty $C A(D)$.
The resulting sum bounds multiply. Indeed the later forward
bits determine the entering target and all coefficients for
the corresponding inverse block. Thus at every continuation
the same upper bound applies, and iterated summation gives
the product. Bound any last incomplete block by $\exp(O(d))$.

Apply the entropy inequality to this product of weights,
using (3) and (5). The discarded starts number at most
$O_l(n/d+d)$. At $t=\kappa\xi$ this gives
$$
 \limsup_n\frac{\kappa\xi}n\sum_i\mathbb E
   \left|\mathbb E(g_i\mid\mathcal F_{i+d})-m_i(\mathbf p)\right|
          \le O(\xi^2)+O_l(1/d)+o_{d\to\infty}(1).
$$
The last error comes from the uniform $o(d)$ in (2).
Let $d$ grow at fixed $\xi$ and then let $\xi$ decrease
to zero. This proves (4).

## 3. Common exceptional positions

Fix a tuple size bound $l$ and a tolerance $\epsilon>0$.
Call a tuple of distinct positions bad if its law is farther
than $\epsilon$ in total variation from the product of its
prescribed bit laws. Every disjoint family of bad tuples
has size $o(n)$.

Indeed suppose along a subsequence there are at least
$\delta n$ disjoint bad tuples, $\delta>0$. Pass to a
fixed tuple size retaining a positive fraction, and sort
positions in increasing order. For each successive gap,
if some fixed value occurs for a positive fraction along a
subsequence, keep only those tuples on that subsequence.
Otherwise the number with a bounded gap is $o(n)$ for
each fixed bound. Discard $o(n)$ tuples to force that gap
to tend uniformly to infinity, increasing its lower bound
sufficiently slowly. After these finitely many choices we
still have linearly many disjoint tuples. Split each into
groups at the growing gaps. Each group has fixed span and
relative positions.

For any tuple pattern, replace each group indicator by its
independent probability from left to right. For fixed $d$
and all large $n$ the later groups are measurable in
$\mathcal F_{i+d}$ where $i$ starts the group being
replaced. Each replacement error is bounded by the sum
of the conditional errors in (4) for the finitely many
contiguous patterns filling that group. Each start occurs
at most once in the disjoint family. Sum over the family
and the finitely many patterns, let $n$ tend to infinity
and then $d$ to infinity. The total distance is $o(n)$,
a contradiction.

Delete the positions in a maximal disjoint bad family.
These meet all bad tuples and number $o(n)$. Taking $l$
to infinity and $\epsilon$ to zero sufficiently slowly
gives one sequence of deletions for all fixed tuple sizes.
This implication used only (4).

## 4. Sharpness under the marginal hypothesis

Suppose $0<a\le b\le1/2$ but $(3b)^r(1-a)^{1-r}>1$.
Then $a<b$ since $2b^r(1-b)^{1-r}\le1$ on the diagonal.
Choose rational $\tau\in(1/2,r)$ sufficiently close to $r$
that
$$
           \chi=\tau\log_2(3b)+(1-\tau)\log_2(1-a)>0 .
$$
For $L$ a multiple of the denominator of $\tau$, take
the inverse word with cumulative count $\lfloor\tau i\rfloor$
through $i$. It ends in one and begins with zero, one.
The reverse heights satisfy $a_i=i-\theta\lfloor\tau i\rfloor
\ge (1-\theta\tau)i$. Fix $0<\sigma<1-\theta\tau$.

This word gives a path of length $L$ from a source $z$
prime to six to a target $y$ prime to six satisfying
$T^j z>2^{\sigma(L-j)}y$ for all $j<L$. To see this, put
$k=\tau L$. Choose a sufficiently large positive odd lift
of the offset $U_L$ modulo $3^k$ in the notation of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, Section 1]]. It is prime to
three by the first one. The offsets are bounded uniformly
by $\sum_{i\ge1}2^{-(1-\theta\tau)i}/3$. Hence for all
$i\ge1$,
$$
               2^{a_i}(1-U_i/y)>2^{\sigma i}
$$
at a sufficiently large lift. The final inverse bit makes
$z$ odd. Increasing $y$ by $2\cdot3^k$ adds $2^{L+1}$
to $z$, allowing the choice $3\nmid z$.

Write $w_j$ for this terminal word in forward order.
Set $p_j=b$ at its ones and $a$ at its zeros. Use bars
for averages over the terminal segment. Put
$$
 v_j=\frac{p_j-\lambda w_j}{1-\lambda},\qquad
 G=(1-\lambda)\overline{f(v)}-\overline{f(p)}.
$$
At $\lambda=0$ the derivative of $(1-\lambda)f(v_j)$ is
$-f(p_j)+(p_j-w_j)f'(p_j)$, equal to $\log_2(3b)$ at
a one and $\log_2(1-a)$ at a zero. Hence $G'(0)=\chi$.
Fix $\lambda>0$ small so $G>0$ and $a<v_j<b$ throughout.

### Keeping both the count and the entropy

Prepend two intervals of length $M=AL$ each, $A$ here a
large fixed positive integer. Prescribe distinct interior
values $c_1,c_2$ in $(a,b)$ on these two intervals. Adjust
$c_1$ by at most $1/M$ so
$K=M(c_1+c_2)+L\bar p$ is integral. Solve for $u_1,u_2$ by
$$
   u_1+u_2=\bar p-\tau,\qquad
   f'(c_1)u_1+f'(c_2)u_2=\overline{f(p)}+G .
$$
Strict concavity gives a nonsingular system with uniformly
bounded solution. Use the two prefix profiles
$$
   c_i^{(1)}=c_i+u_i/A,\qquad
   c_i^{(2)}=c_i-\frac{\lambda u_i}{(1-\lambda)A}.
$$
Both stay inside $(a,b)$ for $A$ sufficiently large.

Use the strict construction (8) from
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, Section 6]] twice. All the
probabilities used there are in a compact subinterval of
$(0,\min(p_*,(1-\sigma)/\theta))$, as $b\le1/2<\tau$.

1. Take the first prefix profile at $z$ with count $K-k$,
   by the first equation for $u_i$. Append the terminal path
   to $y$. Strictness at the join follows by multiplication.
2. Take the second prefix profile and terminal probabilities
   $v_j$ at $y$, with total count $K$ by the pointwise
   mixture identity. Require the first two inverse bits to
   be zeros. This family is disjoint from the first one.

Let $n=2M+L$ and $T_0=M(f(c_1)+f(c_2))+L\overline{f(p)}$.
The two binary log sizes up to $o(n)$ are
$$
 \begin{aligned}
  M\sum_{i=1}^2 f(c_i^{(1)})&=T_0+LG+O(L/A),\\
  M\sum_{i=1}^2 f(c_i^{(2)})+L\overline{f(v)}
                            &=T_0+LG+O(L/A).
 \end{aligned}
$$
Taylor expansion uses the second equation for $u_i$ and
$(1-\lambda)\overline{f(v)}=\overline{f(p)}+G$.
Choose $A$ sufficiently large before $L$ grows. Both
families then have sizes at least $2^{T_0+LG/2}$ for
all large $L$. In each, the total marginal error relative
to its own profile is $o(n)$.

Take $N=\lfloor2^{T_0+LG/4}\rfloor$ or
$N=\lfloor2^{T_0}\rfloor$. Select $\lfloor\lambda N\rfloor$
words of the first family and the remainder from the second.
One can preserve each original marginal within $1/n$.
Indeed for a uniform subset the variance of its sample
proportion is at most the reciprocal sample size. Both
sizes grow exponentially since $f$ is positive on $[a,b]$.
Use a union bound. Under uniform sampling of the union the
target profile has total marginal error $o(n)$, since at
each date the mixture with weights $\lambda,1-\lambda$
gives the prescribed probability. The entropy in bits is
$\log_2 N$, above $T_0$ by a positive multiple of $n$ in
the first case and $T_0+o(n)$ in the second.

In either case choose a fixed $l$ with $b^l<\lambda/2$.
After deleting $o(n)$ positions, choose $l$ surviving ones
of the terminal word. Their probability of being all ones
is at least $\lambda-o(1)$, while the independent probability
is at most $b^l$. Thus the common-deletion conclusion and
by Section 3 also (4) fail.

### Fixed targets

If $3b(1-a)>1$ the same examples can be made at $y=1$
by taking $z=1$, $\tau=1/2$ and repeating the terminal
forward word $10$. Use any $0<\sigma<1-\theta/2$ on the
variable segments. Here $\chi>0$ still holds. The terminal
word has nonnegative reverse heights, so $A=0$ throughout
both families, although earlier visits are allowed.

At any fixed $y$ prime to three with no logarithmic bound
on its first visits, failure of the interval inequality in (1)
suffices even for first visits. Take the long first visits
from $z$ prime to six in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/pressure|L15430, Section 1 of the pressure argument]].
Then $z\to\infty$ and $\tau_L=k/L\to r$. Use those
terminal words, with $\tau_L$ in place of $\tau$ in
the mixture calculation. The derivative of $G$ stays
bounded below by a positive constant, so one small fixed
$\lambda$ yields a uniform positive gain. Use any fixed
$0<\sigma<1-\theta/2$ in the two strict constructions.
The first family makes first visits because $z>y$.

For disjointness here, discard from the second family
the words having that prescribed terminal segment.
Their fraction tends to zero. In the construction in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, Section 6]], the first $L$
inverse letters contain whole blocks of total length
$L-o(n)$, as the block lengths and initial zeros are
$o(n)$. Each whole block of length $h$ gives at least
$2^{c h}$ choices for fixed $c>0$ under the compact
profile restriction, uniformly given the past inverse bits.
Thus matching this terminal segment has exponentially
small probability. The deletion preserves the asymptotic
sizes and marginal estimates, and $A\le\log_2 y$ suffices.
This case is conditional on the existence of such visits.
