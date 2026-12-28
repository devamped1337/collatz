---
name: theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_proof
desc: |
  Use two conditional digit statistics, with and without
  a cut. For a cut in the right block reveal that block,
  and otherwise keep its uncut observations. An entropy
  estimate iterated over scales removes the input trit.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_index|L15872]].
We use the gap recovery and endpoint progression of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856, Sections 1–3]].
Its one-maximum comparison alone would not keep the marks
required here. A trit is a base three digit, numbering
the units digit as one. Entropies are in bits.

## 1. Cost of the records and occupations

For a word $W$ write $F(W)$ for its observations as one
piece. They concatenate. Given successive pieces, translate
the second levels by the first endpoint. Take the maximum
and minimum of the translated extrema with the first final
extrema. Add the translated occupation counts to the first
ones. Counting departures excludes the last point of the
first piece, so there is no duplication. For $j\ge0$
integral let $F_j(W)$ give the two observations separately
at a cut $j$ steps from the right end, clamping $j$ to
the word length. Empty pieces have their deterministic
observations.

Take independent $g_i$ with probabilities $2^{-g}$ at
positive integers $g$. Use
$$
 s_i=\sum_{b=1}^i g_b,\qquad
 W_p=1\,0^{g_p-1}\cdots 1\,0^{g_1-1},\qquad
 Y_p=\sum_{i=1}^p3^{i-1}2^{-s_i}.
$$
Here $W_p$ without a start denotes the random gap word.
The ones have positions $s_i$ from the right, counting
from one. For $p\ge1$ we have
$$
           \mathcal H(s_p,F(W_p))\ll\sqrt p\ln(2p).              \tag{3}
$$
At block ends the walk is a sum of independent centered
increments $2-g_i$ of variance two in reverse index order.
Within each block it rises one and then only drops. The
range $R_p$ of the full word therefore has second moment
$O(p)$ by the square-integrable martingale maximal inequality
at block ends. The total length and the two numbers of
strict records have entropy $O(\ln(2p))$, since each has
mean at most $2p$. Here an integer variable $U$ has
entropy at most $C+2\log_2(1+\mathbb E|U|)$ by comparison
with weights proportional to $(1+|u|)^{-2}$ and Jensen's
inequality. The endpoint is $2p-s_p$. Given those totals
the two lists of strict record dates have combined length
$R_p$, and at most $1+R_p$ occupation counts remain.
There are at most $(1+s_p)^{1+2R_p}$ choices. Taking
the expected logarithm proves (3) by Cauchy–Schwarz,
since $\mathbb E\ln^2(1+s_p)\ll\ln^2(2p)$ by the bounded
second moment of $s_p/p$.

## 2. An average over trits

For a law $q$ on three digits define
$$
 I(q)=\left|\sum_{b=0}^2 q_b e^{2\pi i b/3}\right|^2
       =\tfrac32\sum_{b=0}^2(q_b-1/3)^2\le1.
$$
Let $I_h(p)$ be the expected $I$ of the conditional
law of digit $h$ of $Y_p$ given $s_p,F(W_p)$ and the
lower $h-1$ trits. Invert two to reduce dyadic rationals
modulo powers of three. For integers $v\ge1$,
$$
                \sum_{11v<h\le12v}I_h(10v)\ll\sqrt v\ln(2v).
                                                                  \tag{4}
$$
Indeed put $l=\lceil s_p/\theta\rceil$ and
$Q=\lfloor2^{s_p}Y_p/3^l\rfloor$. Given $s_p,Q$ and
the first $l$ digits of $Y_p$ one recovers all gaps by
L13856, Section 2, since these data give the integer
$2^{s_p}Y_p$. Also $Q\le Y_p$ and $\mathbb E Y_p=p/3$
by $\mathbb E 2^{-g_i}=1/3$, so $\mathcal H(Q)\ll\ln(2p)$.
The entropy of the gaps equals $\mathbb E s_p$. Hence
by (3) and $\theta l\le s_p+\theta$,
$$
 \theta\mathbb E l-
   \mathcal H(Y_p\bmod3^l\mid s_p,F(W_p))
                               \ll\sqrt p\ln(2p).
$$
Apply the chain rule at fixed total and mark. The digit
deficit $\theta-\mathcal H(q)$ is at least $I(q)/3$
by the lower bound one on the second derivative of
$x\log_2 x$ for $0<x\le1$. This bounds the sum of
expected digit statistics restricted to $h\le l$.
For $p=10v$ the mean and variance of $s_p$ are both
$20v$. Since $12\theta<20$, Chebyshev gives
$\Pr(l<12v)\ll1/v$. Dropping the restriction for the
$v$ digits in (4) costs only $O(1)$.

## 3. One prescribed cut

Put $a_p=I_{p+1}(p)$. Define $A_p$ by replacing $F$ by
$F_j$ in this statistic and taking the supremum over
$j\ge0$. Then both sequences are nonincreasing and for
$1\le l<p$,
$$
 \begin{aligned}
 a_p&\le I_{p+1}(l)a_{p-l},\\
 A_p&\le a_{p-l}+I_{p+1}(l)A_{p-l}.                              \tag{5}
 \end{aligned}
$$
For the first inequality split off the rightmost $l$
gaps. Using primes on the independent left part gives
$$
             W_p=W'_{p-l}W_l,\qquad
             Y_p=Y_l+3^l2^{-s_l}Y'_{p-l}.
$$
Reveal each total and mark, and the lower $p$ digits
on the right and $p-l$ on the left. They determine the
original conditioning, including the carry. Digit $p+1$
is the sum of the next right digit and a unit times the
next left digit, translated by a known digit. Given the
separate data these digits are independent. Thus their
$I$ values multiply, since a unit permutes the two
nontrivial characters, which have equal modulus. Forgetting
extra data can only lower the expected $I$ by convexity.
Independence gives the first bound, hence monotonicity
of $a_p$ at $l=1$.

For the second bound fix $j$ and reveal $s_l$ first.
If $j\le s_l$ the cut is in the right part or at the
join. Reveal the entire right word, leaving an independent
**uncut** left observation with total and lower trits.
Its expected statistic is $a_{p-l}$, also an upper bound
after multiplication by the case probability.

If $j>s_l$, give the uncut right observations and lower
digits as in the first bound. The left cut index is now
$j-s_l$ with clamping. Reveal the corresponding two left
marks, left total, and lower digits. Concatenation recovers
the original two marks. On each fiber of the right
observations the left cut is fixed, so giving the left
data leaves the two next digits conditionally independent.
The expected left factor is at most $A_{p-l}$ for each
such fiber. Dropping the case restriction in the remaining
nonnegative right expectation bounds the contribution by
$I_{p+1}(l)A_{p-l}$. This proves (5). Revealing the
entire first inverse gap in both cases at $l=1$ leaves
a left statistic bounded by $A_{p-1}$, since the uncut
case is included at $j=0$. This proves monotonicity
of $A_p$ as well.

Average (5) with $l=10v$ over $11v\le p<12v$ and use
(4) and monotonicity. With $b_v=C\ln(2v)/\sqrt v$ we get
$$
             a_{12v}\le b_v a_v,\qquad
             A_{12v}\le a_v+b_v A_v.
$$
For every fixed $s$ iterate the first bound $s$ times
from $v=\lfloor p/12^s\rfloor$ for large $p$, using
$12^s v\le p$ and $a_v\le1$. This gives
$a_p\ll_s(\ln(2p)/\sqrt p)^s$. Applying the same iteration
to the second bound, every term involving $a$ is now
smaller than any inverse power, and the remaining term
has the same bound as before. Taking $s$ sufficiently
large gives $A_p\ll_H p^{-H}$ for every $H>0$.
Cauchy–Schwarz bounds the expected first-norm error from
a uniform next trit by $\sqrt{2A_p}$.

## 4. An integer interval and its endpoint

Fix $1\le k\le w/2$ and any prescribed cut $j$ from the
right. For a residue $b$ modulo three,
$$
 \left\| E_w\big((3[x\equiv b\bmod3]-1)
           \delta_{(F_j(W_k(x)),\,T^k x)}\big)\right\|_1
                         \ll_H k^{-H}+2^{k-w}.                   \tag{6}
$$
For a fixed word of length $k$ with $p$ ones, L13856 (5)
gives exactly the endpoint progression
$$
 Y_p<y\le Y_p+\lambda 2^w,\qquad
 y\equiv Y_p+\lambda b\bmod3^{p+1},\qquad
                       \lambda=3^p2^{-k}.
$$
Use the positions of the ones from the right and take
$Y_0=0$. Replacing the interval by $(0,\lambda 2^w]$
costs at most two points per word since $Y_p<3^p$.
This contributes $O(2^{k-w})$ overall. In the weighted
class sum with multiplier three, write each word with
fair weight $2^{-k}$. Its remaining endpoint measure
places $3\cdot2^{k-w}$ per progression point, hence has
mass at most $1+3\cdot2^{k-w}$.

For $p\ge1$ the fair words with $p$ ones are given by
the independent gap law weighted by $[s_p\le k]2^{s_p-k}$,
a factor at most one determined by the total. Prepend
$k-s_p$ zeros to the gap word. The clamped cut on $W_p$
and its length suffice even if the prescribed cut lies in
those zeros, whose two parts are then determined. Thus
the fixed-word observations are functions of the retained
data. Only digit $p+1$ of the progression residue depends
on $b$. Replacing digit $p+1$ of $Y_p$ by a fresh uniform
trit removes that dependence. For $p\ge k/4$ the cost
summed over $p$ is $O_H(k^{-H})$ by Section 3 applied
at a higher power. Smaller counts have exponentially
small fair mass by the binomial tail bound. Averaging
the three class comparisons gives (6).

## 5. The final site

Expand the law with initial weighting $E_B$, costing
$O(2^{-B})$ relative to uniform sampling. At width $w$
an even branch has weight $\tfrac12 E_{w-1}$ on its
image. The odd branch gives
$\tfrac12 E_{w+\theta-1}$ with multiplier
$3[y\equiv2\bmod3]$ and error $O(2^{-w})$, since the
class ends at $2^{w+\theta-1}+1/2$ before rounding.

Keep the prefix observations through each date, merging
with the next observations when there is no cut at the
join. Through the first $t$ expansions the new state has
at least $K$ steps left. Any $K$-step word contains at
most one internal cut for large $B$. Its observations
with that cut, together with its final site, determine
the required continuation by concatenation and deterministic
iteration. Thus (6) with $k=K$ removes the odd multiplier
in the full vector, including the final site.

Without the multiplier the prefix is fair, with width
$w_i=B-\gamma i+\theta S_i/2$. Stop a branch at the first
width below $\gamma R/2$, charging its fair mass since
the continuation has mass at most one. Such a prefix
requires $S_i\le-\gamma R/\theta$ for some $i\le t$
because $B-\gamma i\ge\gamma R$. Reflection and a
binomial tail bound give probability
$O(\exp(-c B^{2\epsilon}))$ for some $c>0$.
Before stopping, each odd image has width at least
$\gamma R/2$ and the rounding and trit errors are
uniformly smaller than every inverse power of $B$.
The branch weights at a given date sum to at most one,
so summing over $O(B)$ expansions proves (2).

After dropping the site, each remaining $K$-bit word
corresponds to one binary class modulo $2^K$ by the
parity bijection in L13856, Section 1. Thus the cost
of replacing the suffix by fair bits is $O(2^{K-w_t})$
on each retained prefix. Restoring discarded fair paths
proves (1).
