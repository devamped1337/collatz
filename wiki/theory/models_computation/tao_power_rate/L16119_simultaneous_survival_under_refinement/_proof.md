---
name: theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/_proof
desc: |
  Compare four move counts before the two pairs approach.
  Bound a stopped product over short blocks, then control
  three classes and reversals after stopping.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/_proof

***

Use the [statement's notation](_index.md). Choose
$i$ uniform among integers $0\le i<2^h$ independently
of $x=x_b$. The child edge starts at $2^h x+i$.
Run both its rows for $h$ dates, keeping their odd counts.
Thereafter date $t$ means $t$ steps for the parent rows
$x,x+1$ and $h+t$ for the children. The first $m$ low
bits of $x$ are independent and fair. Continue with extra
fair bits when useful. Only the first $m$ enter (1).

## 1. Pair estimates

A row with count $a$ at date $t$ is an integer affine
function of the unread quotient with slope $3^a$.
Indeed the first $t$ parities are fixed by the prefix
and the next is a fresh fair bit within each row.
A pair agrees when site and count agree, a permanent
condition decided by the prefix. Call other pairs live.
With counts differing by $g\ge0$ the two sites in
descending count order have form $3^g y+I,y$. The
integer $I$ is determined by the prefix. Set
$$
 Z=\sqrt{|I|/(1+3^g)} .
$$
Write $D$ locally for the signed count difference and
$L$ for the limiting expected absolute difference under
fresh continuation from the pair's current state.

The fair estimates used are
$$
 \begin{aligned}
 &g\le L\le g+C\sqrt{\ln(2+Z)},\qquad
 \mathbb E(Z'\mid\text{prefix})\le\rho Z+1,\quad \rho<1,\\
 &\Pr(\text{live after }n\mid\text{prefix})
 \ll \frac{1+g+\sqrt{\ln(2+Z)}}{\sqrt n}.
 \end{aligned}                                                   \tag{3}
$$
The first line is [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406 §1 (3)–(4)]]
with integral intercept, and the second follows from
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
The lower site's odd slope gives the uniform residues
needed there. Positive lifts can be used at every finite
horizon. For the initial neighbors the two-sided bound in
L14135 gives survival $\asymp n^{-1/2}$.

Each signed difference is a martingale with increments
bounded by one. The process $L$ is also a martingale by
conditioning its defining limit on the two next bits.
It is zero on agreement and at least one while live.
Indeed at a live count tie with $I\ne0$ the parity
streams first differ after $v_2(I)$ holds. Then the
absolute gap is one and its mean cannot decrease.
For an initially nonnegative difference, its expected
negative part at any later date is at most $(L-g)/2$,
by centering. If $Z\le h^{60}$ and $n\ge h$ for large
$h$, (3) gives survival $O(L/\sqrt n)$ on a live state.
First spend $C_1\ln h$ steps to bound the mean offset
$Z$, then apply (3) using $\mathbb E g\le L$.

## 2. Cross comparisons

Take $h$ large. Stop at the first date $t\ge0$ when
any row count differs from half its own elapsed time
by more than $h/16$. Denote this time by $\tau$.
Before it, every child leads every parent by
$3h/8\le g\le5h/8$.

For all six pairs the mean $Z$ is bounded at date zero.
Within the children this follows by contraction over
their first $h$ bits. For a child from $2^h x+i+e$
with $e=0,1$ and count $a$, its site is
$3^a(x+(i+e)/2^h)+U$, where $0\le U<3^a$ by the
affine formula. Comparison with $x$ or $x+1$ gives
the required bound. By (3) the means stay bounded.
All these offsets stay below $h^{60}$ through date
$h^2$ except with probability $O(h^{-58})$.

Call a step a move for a comparison if its two parities
differ. We claim that except with probability $O(h^{-50})$,
for every integer $0\le t<h^2$ before $\tau$, each
parent-child comparison and each $1\le k\le2\sqrt h$,
the number of moves in any first $s\le k$ steps from
$t$ differs from $s/2$ by at most $k^{3/4}\ln h$.
The bound is simultaneous, with no survival conditioning.

To see it, put $l=h+t$. A child parity word with ones
at $0\le j_1<\cdots<j_a<l$ gives an additive offset
$U$ in the site, where
$$
 2^l U=\sum_{r=1}^a3^{a-r}2^{j_r}.
$$
At fixed $a$ this integer determines the word by
successively reading the smallest binary valuation and
subtracting its term. Each word has mass $2^{-l}$,
also for the right child. The update $U\mapsto(3^eU+e)/2$
on parity $e$ gives $\mathbb E U=l/4$. Thus $U\le h^{60}$
for both children through date $h^2$ outside probability
$O(h^{-56})$. At fixed counts with the indicated lead,
$$
 2^l I\equiv 2^l U\pmod {3^g}.
$$
Both the child input term and the subtracted parent term
are multiples of $3^g$. Since $3^g<2^l$ by $3^5<2^8$,
the unconditioned mass with these counts, this $I$,
and $U\le h^{60}$ is $O(h^{60}/3^g)$ by counting the
possible integers $2^l U$.

Group the possible intercepts by counts and
$\lfloor I/3^g\rfloor$. Only polynomially many groups
are needed with $Z\le h^{60}$. For each prefix the
parent site is uniform modulo $2^k$ on continuation,
and the other site is $3^g$ times it plus $I$.
A uniform average over the $3^g$ consecutive integers
in the group thus gives two independent uniform sites
modulo $2^k$ up to total variation $O(2^k/3^g)$.
Parity coding is bijective because the next unread
bit has odd coefficient. For independent sites the
move indicators are independent fair bits. A union
bound over $s$ and a binomial exponential bound give
exception probability at most
$$
 2k\exp(-2\sqrt k\,\ln^2 h)+O(2^k/3^g)
$$
under this uniform average. The atom bound just proved
costs only a polynomial factor to return to the actual
prefix measure. Summing over groups, dates, lengths,
and pairs proves the claim. The restrictions on $U,Z$
used for the atom estimate need only hold at the start
of the block.

## 3. The stopped product

Write $S_t$ for both designated pairs live. For their
distances $L_1,L_2$ put
$$
 p(t)=\Pr(S_t,\tau>t),\qquad
 Q(t)=\mathbb E[\mathbf1_{\{\tau>t\}} L_1(t)L_2(t)].
$$
We have $Q(0)=O(1)$ by the martingale property over
the first $h$ child bits, and
$p(t)\ll(h(t+1))^{-1/2}$ by keeping only child survival
through the independent prefix and parent survival to
$t$.

On a deterministic block $[t,t+k]\subset[0,h^2]$ with
$1\le k\le2\sqrt h$ we show
$$
 Q(t+k)\le Q(t)+C p(t)k^{3/4}(\ln h)^2+O(h^{-35}).              \tag{4}
$$
Keep $S_t,\tau>t$, known at the start, and stop at
$\min(t+k,\tau)$. Killing the product on exit can
only decrease its expectation. Its change in mean
before killing is the expected product of the two
martingale increments. Split the block at the first
tie of counts within either designated pair, including
a possible initial tie, or at the stop if earlier.
The two mixed terms have expectation zero by conditioning
at the split.

On the first piece orient each signed gap to be initially
nonnegative. Until and including the split each absolute
gap is this signed gap, since a unit step cannot skip zero.
For a zero-length piece there is nothing to estimate.
By (3) replacing each $L$ increment by the corresponding
signed gap increment has error $O(\sqrt{\ln h})$ at good
endpoints. The conditional second moment of each stopped
signed increment is at most $k$ by summing its one-step
variances. Thus in the expected product the replacement
costs $O(\sqrt{k\ln h}+\ln h)$ per retained start, apart
from the integrated exceptional error below.

The expected product of the two signed increments is
the expected sum of simultaneous one-step products,
since the decision to take each step is predictable.
For parities $a,b,c,d$ in the two orientations,
$$
 2(a-b)(c-d)=
 \mathbf1_{a\ne d}+\mathbf1_{b\ne c}
 -\mathbf1_{a\ne c}-\mathbf1_{b\ne d}.
$$
The terms equal to half the elapsed length cancel.
Section 2 bounds the remaining sum by $O(k^{3/4}\ln h)$
even at the random split.

If there is a second piece, one pair starts it tied.
When its $Z\le h^{60}$ the conditional second moment of
its stopped signed increment is $O(\sqrt{k\ln h})$.
Indeed a step contributes at most its live probability,
so sum (3) from the tie, allowing one for the first step.
The other pair costs at most $k$. For either pair the
absolute gap changes by at most the magnitude of the
signed increment. Returning to $L$ adds $O(\ln h)$ to
each second-moment bound up to constant factors on
good paths. Cauchy–Schwarz now gives a product cost
$O(k^{3/4}(\ln h)^2)$.

In these estimates apply conditional moment bounds
without restricting future bits. On the event of good
offsets use the endpoint estimates and majorize the
nonnegative squared increments by their unrestricted
versions. The tie offset check is made at the split.
All omitted exceptional terms are bounded after
integration. Indeed through date $h^2$, counts are
$O(h^2)$, and the intercept formula gives
$Z\le2^{O(h^2)}$ deterministically. Thus (3) bounds
each $L$ by $O(h^2)$. Even a product costs at most
$O(h^4)$ on the union of the exceptional events of
Section 2. This proves (4).

## 4. Summation and exit

For dyadic $a\ge1$ divide $[a,2a]$ into blocks of
length $\lfloor a^{1/4}\rfloor$, with a possible shorter
last block. Truncate at any date up to $h^2$. By (4)
and monotonicity of $p$, the increase over that part
is at most
$$
 C(\ln h)^2 a^{1-1/16}p(a)+O(h^{-32}).
$$
For $a\le h$ the first terms sum to
$O(h^{-1/16}(\ln h)^2)$ by the independent prefix
bound. The step from zero fits this estimate too.

For $a\ge h$ and $2a\le h^2$, the last consequence of
(3) bounds survival to $2a$ by the smaller of the two
pair bounds from $a$, hence by their geometric mean.
Cauchy–Schwarz and the offset exception give
$$
 p(2a)\le C\sqrt{p(a)Q(a)/a}+O(h^{-40}).
$$
Write $M=1+\max_{0\le t\le h^2}Q(t)$. Then $a p(a)\ll M$
on dyadic dates. This follows by induction starting at
$a\le2h$, since if $a p(a)\le C_2 M$ the next bound
has coefficient at most $2C\sqrt{C_2}+1$.
All remaining increases of $Q$ sum to
$O(M h^{-1/16}(\ln h)^2)$. Absorbing gives $M=O(1)$
and, by monotonicity, $p(t)\ll1/(1+t)$ through $h^2$.

Set $v=\min(\tau,h^2)$. Then
$$
 \Pr(S_v)\ll h^{-2}.                                            \tag{5}
$$
Indeed child deviations at date zero above $h/32$
cost $O(e^{-ch})$. For a first exit in $(a,2a]$ with
$a$ dyadic and $S_\tau$ true, there must be a block
$(s,2s]$ for dyadic $s\le a$ or the initial $[0,1]$
with $s=1$ on which a centered increment exceeds
$c_0 h(s/a)^{1/4}$ in magnitude at some prefix.
Otherwise the geometric sum, for small $c_0$, excludes
exit. Keep survival without exit through the block
start. For one row the fair maximal bound over $s$
steps is $2\exp(-2z^2/s)$ at threshold $z$, by stopping
the exponential martingale on either side. Thus the cost
for this $a$ is at most
$$
 \sum_{s\le a\ {\rm dyadic}}\frac C s
    \exp(-c h^2/\sqrt{as})
 \ll a^{-1}\exp(-c' h^2/a).
$$
Cut the last block at $h^2$. This includes the first
step by its own bound. Summing over $a$ and adding
$p(h^2)$ proves (5). If $m\le4h^2$, survival at $m$
costs at most $p(\min(m,h^2))+\Pr(S_v)\ll1/m$.

## 5. Continuing after the stop

Take $m>4h^2$. The initial child exception costs
$O(e^{-ch}/\sqrt m)$ by independence of parent survival.
If any pair has $Z>h^{60}$ at $v$, restarting the parent
at $v$ costs $O(h^2/\sqrt m)$ by the deterministic bounds
and (3). Multiply by the offset exception probability.
On the remaining event the count range at $v$ is $O(h)$
and the child counts exceed both parent counts by at
least $h/4$, allowing a unit overshoot at exit.

Run to $r=\lfloor m/2\rfloor$. Given the prefix at $v$,
three or more distinct states at $r$ cost
$O((h/\sqrt m)^3)$. Indeed use the site of least count
as fresh variable and subtract that count from all four.
Each remaining site has form $3^a y+c$ with $a=O(h)$
and $|c|\le(1+3^a)h^{120}$. Apply
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552 §1 (3)]]
to the four possible triples. This bound is $O(h^2/m)$.

With two classes at $r$ and both pairs live, a parent
and a child have reversed their count order by the full
absolute parent gap, allowing gap zero. Each designated
pair uses both classes. Charge the parent gap on this
event to the sum of the four reversed positive parts.
Their conditional expected sum given the retained prefix
at $v$ is $O(1)$. First wait $\lfloor h/16\rfloor$ further
steps. Every cross gap is still positive in the initial
orientation and all mean offsets are bounded by contraction.
Now use the negative-part estimate following (3). The
parent offset at $r$ also has bounded conditional mean.
Thus (3) for parent survival over the last $m-r$ dates
costs $O(1/\sqrt m)$ after integration over the middle
segment. Multiplication by (5) gives (1). For bounded
$h$ the single parent bound suffices.

## 6. Consequences

By the single-pair estimate,
$\mathbb E W\asymp\sum_{t<H}(m+t)^{-1/2}\asymp w$.
For $H\le m$ summing (1) gives
$\mathbb E W^2\ll H/\sqrt m+H^2/m$. For $H>m$
split at $m,2m,4m,\ldots$. The initial block has
second-moment norm $O(\sqrt m)$. Each subsequent block
starting at $a$ has length at most $a\le m+a$ and
norm $O(\sqrt a)$ by the short-window result. The
triangle inequality gives total norm $O(\sqrt H)$.
In both cases $\mathbb E W^2\ge\max(\mathbb E W,
(\mathbb E W)^2)$. Cauchy–Schwarz and Markov give (2).

Every site through the two specified dates is at least
$2^{b-m}$. Thus both changes in the label test require
survival, and averaging the child edge exactly gives
$2^{-h}F_h$. Division by the stated lower bound for
$\Pr(D)$ and summation of $h^{-2}$ from $K$ through
$H$ give the conditional estimate. For the product test,
$R^{J_t(y)}y=2^t T^t y$ by the shortcut update.
Agreement makes all later lifted values agree starting
at the common odd count, which is at most the shortcut
date. Since $3y\le R(y)\le4y$, the $b_i$ are binary.
The absolute product is therefore bounded by the joint
survival indicator.
