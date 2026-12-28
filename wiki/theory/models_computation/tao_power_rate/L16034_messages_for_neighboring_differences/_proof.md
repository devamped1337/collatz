---
name: theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_proof
desc: |
  On survival, follow two candidate pairs through the
  same suffix. A small stopped difference of their gaps
  forces agreement on most parities and hence leaves
  few choices for the initial site.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_proof

***

For [[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_index|L16034]]
we prove (1) and the survival estimates used also in the
[proof of (2) to (4)](prediction.md). Use the notation
of the statement, including $a=(\log 3)/2$, $\gamma=1-a$
and binary logs.

## 1. Fair rows and comparison with marks

Writing $j_i=J_u(v+i)$, $t_i=T^u(v+i)$, we have
$$
 T^u(x+i)=3^{j_i}m+t_i .
$$
The common-bit calculation multiplies the initial
difference $2^u m$ by $3^e/2$ at a step of parity $e$.
The difference stays even until the cut. If $v+i<2^u$
then $0\le t_i<3^{j_i}$ since an input below $2k$
maps below $3^e k$ for integral $k$. When $v+1=2^u$
we have instead $(j_1,t_1)=(0,1)$. Call this case a
wrap. In particular at any cut simultaneous equality
of count and site depends only on the low word.

A row with odd initial slope in a fresh uniform binary
input always has odd slope in the unread quotient.
The next bit toggles the next parity. This gives the
permutation of length $l$ parity words by starting
residues modulo $2^l$, and independent fair parities
on each separate row. In
$$
 T^l z=3^{J_l(z)}2^{-l}z+E_l(z)
$$
the offset starts at zero and updates by
$E\mapsto(3^e E+e)/2$. It depends only on past parities,
so is nonnegative with mean $l/4$ for a fair row.

For two rows $3^{e_i}m+b_i$ with adjusted counts starting
at $e_i$, put the smaller exponent first and let
$d=e_2-e_1$, $q=b_2-3^d b_1$. On fair bits the lower
site is itself uniform on low residues, so the signed
gap is distributed as
$$
 G_t=d+J_t(3^d z+q)-J_t(z)
$$
with fair low bits of $z$. Use positive lifts at any
finite horizon. A move occurs when the parities differ,
known before the fresh bit. The gap moves by a fair
sign then and holds otherwise. Write $Q_t$ for the
number of moves and $H_t$ for the number of dates with
a move or nonzero gap before $t$. Put
$L(d,q)=\lim_t\mathbb E|G_t|$. We use
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Sections 1 and 4, (3) and (11)]]
in the following form for integral $q$.
$$
 \begin{aligned}
 0&\le L(d,q)-d\ll 1+\sqrt{\log(2+|q|/(1+3^d))},\\
 \max_{t\le4u}|Q_t-H_t/2|&=o_{\Pr}(u)
                  \qquad(d=O(\sqrt u)).                        \tag{5}
 \end{aligned}
$$
For the second assertion use scale $\sqrt u$, a fixed
power larger than two and a constant covering both
$d/\sqrt u$ and four. This is uniform in $q$. At any
deterministic time, the conditional limiting mean of
the absolute gap is the restarted distance, by odd
slopes. It averages to the original distance, since the
finite-horizon conditional means increase to it.

Write $L=L(0,1)$. The first move is forced, so $L\ge1$.
By the fair part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]],
for a distinct pair with $d=O(\sqrt l)$ and
$\log(2+|q|)=o(l)$, failure to agree in both count and
site at $l$ has probability asymptotic to
$\operatorname{erf}(L(d,q)/\sqrt l)$. Its constant agrees
with ours since the drift of $|G_t|$ is the indicator
of a move from zero. In particular
$$
       p_u=\Pr(A)\sim 2L/\sqrt{\pi u}.                         \tag{6}
$$
The same comparison bounds the probability of a mark
difference for **any** fixed neighboring prefix when
$u=o(B)$ by $O((|j_1-j_0|+\sqrt u)/\sqrt B)$.
Indeed the original starts stay above every defect for
$u+\lfloor(B-u)/2\rfloor$ dates for large $B$. The
$\lfloor(B-u)/2\rfloor$ bits after the cut are fair,
$|q|\le 2\cdot3^u$, and when $d>\sqrt B$ the bound
is trivial. Otherwise apply the fair estimate and (5).
This argument also covers a wrap.

We use the sharper
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|L15549, pairs, Section 1, first estimate]]
for $m$ uniform on $[2^w,2^{w+1})$ in the integers,
$0\le b_i<3^{e_i}$, $0\le e_i=o(w)$ and
$d=o(\sqrt w)$. Adding both directions gives
$$
 \Pr_m(f(3^{e_1}m+b_1)\ne f(3^{e_2}m+b_2))
 = (4V\sqrt{\gamma/\pi}+o(1))\,L(d,q)/\sqrt w.                  \tag{7}
$$
For identical maps this reads $0=0$. Uniformity of
these estimates on the used ranges follows by applying
them along every sequence in range.

## 2. Center, length, and sign on survival

Set $z_i=(j_i-u/2)/\sqrt u$. On $A$,
$$
 (z_0,z_1)\ \Longrightarrow\
 \left((C_0-\sigma D_0)/2,(C_0+\sigma D_0)/2\right),           \tag{8}
$$
where $C_0$ is normal of variance $1/2$ and mean zero,
$\Pr(D_0>t)=e^{-t^2}$ for $t\ge0$, and $\sigma$ is a
fair sign, all independent. The conditional second
moments of the $z_i$ are bounded. For this last assertion
divide the dates into blocks $[s,\min(2s,u))$ for powers
of two $s$, with the initial date separate. Survival
requires survival at $s$. Given the first $s$ bits,
the centered count increment on one row has second
moment at most $s/4$. On conditioning on $A$ its second
moment is thus at most $s p_s/(4p_u)\ll\sqrt{us}$.
Sum square roots by the triangle inequality.

Here are details giving the sign jointly with the center.
Realize the gap on a simple random walk using a fresh
sign at each move. At a hold use a second independent
walk for the increment of the count sum minus elapsed
time. At a move that centered sum stays fixed. Each
decision to use one walk or the other precedes the
fresh bit, so unused increments remain independent.
Label the lower input $x$ first throughout when taking
the signed difference.

Fix $0<\epsilon<1/10$. Put $t=\lfloor\epsilon u\rfloor$.
Given survival at $t$, the gap there divided by $\sqrt u$
is tight by the second moment just proved. Restart (5)
at $t$, first bounding that gap by $K\sqrt u$ and then
sending $K$ to infinity. The probability of survival at
$t$ and a discrepancy above $\epsilon u/4$ in the
post-$t$ clock is $o(u^{-1/2})$ by (6). If already
merged, there are no later moves. Consequently except
with probability $o(u^{-1/2})$ there are at most
$k=\lceil(1/2+\epsilon)u\rceil$ moves through date $u$.
If the gap is nonzero from $t$ through $u$, there are
at least $(1/2-\epsilon)u$ moves there after $t$,
up to rounding.

Fix a date $l$ independent of $u$. Consider the event
of departure from zero there and no return of the fresh
move walk to zero through its first $k$ steps, including
the departure. Continue the walks with unused signs if
necessary. Outside the clock exception this implies
survival at $u$ and no other departure after $l$ before
$u$. Thus for a fixed finite list of early dates these
events are disjoint there. Write $a_l$ for the probability
of the departure at $l$. The drift identity gives
$\sum_l a_l=L$.

For a simple walk $S$ from zero the probability of
strict avoidance given $S_k=s$ is $|s|/k$ by the
ballot count. Thus the event for $l$ has probability
$a_l\mathbb E|S_k|/k\sim a_l\sqrt{2/(\pi k)}$ when
$a_l>0$. Under this event $S_k/\sqrt k$ has a limit
with fair sign and magnitude of density $r e^{-r^2/2}$
on $r>0$. This follows by weighting the normal limit by
absolute value, with the second moment bounding tails.
The independent hold walk after $l$ at time $u-l-k$
has its ordinary normal limit after division by the
square root of that time.

In these two evaluations one may replace deterministic
times by the actual numbers of moves and holds from
$l$ to $u$, taking $u\to\infty$ and then $\epsilon$
to zero. Indeed the clock bounds put the times within
$3\epsilon u+O(1)$ except on the stated exceptional
set. For moves require avoidance only up to the start
of this deterministic window. That event has probability
$O(u^{-1/2})$ and later signs are fresh. The maximal
second moment bound on the window gives probability
$O(\epsilon/\eta^2)$ of a change above $\eta\sqrt u$
given that shorter avoidance, for fixed $\eta>0$.
For holds use independence from move avoidance and the
same inequality. The initial centered sum is bounded
by $l$. Dividing by $\sqrt u$ gives the law in (8) as
$\epsilon$ decreases to zero.

For completeness, the total fraction of survival
accounted for by dates through any fixed $l_0$ tends
to $\sum_{l\le l_0} a_l/(L\sqrt{1+2\epsilon})$ by (6).
Let $\epsilon$ decrease to zero and then $l_0$ tend to
infinity. This exhausts the mass, proving (8) for bounded
continuous tests.

## 3. A common test on four rows

First fix $u=U$. For constants $0<\delta<K$ restrict
to the event $S$ where there is no wrap,
$$
 \delta\sqrt u\le |j_1-j_0|\le K\sqrt u,\qquad
 |j_i-u/2|\le u^{2/3},\qquad E_u(v+i)\le u^4.                   \tag{9}
$$
The last two tests discard $O(u^{-3})$ by binomial
tails and the offset mean. By (6) and (8),
$\Pr(S)/p_u\to e^{-\delta^2}-e^{-K^2}$.

Give both counts and membership in $S$ for free.
Condition on $S$ and on $W=(M,C,j_0,j_1)$. Draw
$v,w$ independently from the conditional low-word law,
using the same fresh high word $m$ for both. The mean
squared difference of the two targets is at most twice
the conditional prediction error averaged on $S$.
This is the conditional variance identity given $W,m$
on $S$, since the original predictor is available there.

On a common fair suffix put the four rows in order
$v+1,v,w+1,w$, starting at the lifted sites with their
prefix counts. Write $H_i(s)$ for their total counts
after $s$ further dates, $D_s'=H_1(s)-H_2(s)$,
$D_s''=H_3(s)-H_4(s)$, and
$$
 K_s=D_s'-D_s'',\qquad c=(1,-1,-1,1).
$$
Thus $K_0=0$. This notation for the two gaps applies
only to this comparison. The next bit toggles all
four parities. Therefore $K_s$ is a martingale and
at each stopping time $\tau\le u$,
$$
 \mathbb E K_\tau^2
 =\mathbb E(Q_{12}+Q_{34}+Q_{13}+Q_{24}-Q_{14}-Q_{23})(\tau).
                                                               \tag{10}
$$
Here $Q_{ij}$ counts parity differences. The expression
in parentheses is nonnegative pathwise. At each date
it adds the square of $\sum_i c_i e_i$ for the four
parities $e_i$, by expanding and using $\sum_i c_i=0$.
Martingale orthogonality gives (10). It holds also at
a bounded time beyond $u$ if fair suffix bits are used
through that time.

Stop at $\tau\le u$ when either absolute within-pair
gap falls to at most $\delta\sqrt u/4$ or reaches
$K'\sqrt u$, with fixed $K'>K+1$. Stop at $u$ if
neither happens. We claim
$$
                   \mathbb E K_\tau^2=o(u)                     \tag{11}
$$
under the experiment on $S$. For the count target, the
squared-difference estimate above gives
$\mathbb E K_u^2=o(\sqrt u)/\Pr(S)=o(u)$. Indeed the
low $u$ bits of $m$ are fair. Stopping only decreases
the expectation of the square.

For marks it suffices to treat the mismatch indicator.
A signed prediction gives an unsigned one by taking its
absolute value, without increasing squared error.
The two indicators disagree on probability
$o(\sqrt{u/B})$ in the experiment on $S$. Given the two
words and the first $\tau$ bits of $m$, let $p_v,p_w$
be the remaining mismatch probabilities. Then
$\mathbb E|p_v-p_w|=o(\sqrt{u/B})$ by conditioning.
The unread quotient is uniform on its octave since
the stopping decision uses only the exposed bits.

To apply (7) put $l=u+\tau$. For each draw the new
low word is $v+2^u(m\bmod 2^\tau)$ or its counterpart
with $w$, still without a wrap at length $l$. The
lifted intercepts lie in the strict ranges of Section 1,
the exponents are at most $2u$, the within-pair gaps
at most $K'\sqrt u+1$, and the log height $B-l\sim B$.
The finite defects have not been reached by these dates.
Except with probability $o(1)$ all four offsets are
at most $(2u)^5$ and all counts within $l^{2/3}$ of
$l/2$. Indeed sum the offset and binomial bounds over
all deterministic lengths $u$ through $2u$ before
conditioning on $S$, then divide by $\Pr(S)$.
Both draws have the correct marginal law on $S$.

On this good event each within-pair intercept in (5)
satisfies
$$
 |q|\le 3^{e_{\max}}2^{-l}+(1+3^d)(2u)^5
$$
by subtracting the two affine formulas for consecutive
inputs. Here $e_{\max}$ is the greater count and the
first term is at most one for large $u$ since $a<1$.
Thus $L(d,q)=d+o(\sqrt u)$. The two gaps still have
the same sign since they started equal and the lower
barrier diverges. By (7), on the good event
$$
 \sqrt B\,|p_v-p_w|=4V\sqrt{\gamma/\pi}\,|K_\tau|+o(\sqrt u).
$$
The excluded event contributes $o(\sqrt u)$ to
$\mathbb E|K_\tau|$ by the upper barrier. Since $V>0$
this proves $\mathbb E|K_\tau|=o(\sqrt u)$, hence
(11) by the same barrier.

## 4. Recovering the site

For every pair of low words as above there is probability
at least $c_\delta>0$ that the first gap stays above
$\delta\sqrt u/2$ in magnitude through date $u$. It
suffices that an ordinary sign walk run for $u$ moves,
including unused signs, never falls by half the initial
lower bound in the initial orientation. Reflection and
the normal limit give the positive lower bound. By the
second moment maximal bound, either gap reaches its upper
barrier with probability at most $2/(K'-K)^2$. Choose
$K'$ so this is below $c_\delta/2$. By (11),
$\max_{s\le\tau}|K_s|=o_{\Pr}(\sqrt u)$. Thus outside an
additional event of probability $o(1)$ in the full
experiment, on the preceding good paths neither gap
hits the lower barrier and $\tau=u$.

On those paths $Q_{12},Q_{34}=u/2+o_{\Pr}(u)$ by (5)
since their gaps stay nonzero. Also
$Q_{14},Q_{23}\le u/2+o_{\Pr}(u)$. The clock bounds
are uniform given the low words since initial count
differences are at most $K\sqrt u$. By (10), (11),
and nonnegativity, the whole bracket is $o_{\Pr}(u)$.
In particular there is a deterministic $\eta_u\to0$
such that for all but $o(1)$ of the posterior draws
of the low-word pair and $W$,
$$
       \Pr_m(Q_{24}(u)\le\eta_u u)\ge c_\delta/4 .             \tag{12}
$$
Indeed take vanishing tolerances in the probability
bounds and apply Markov's inequality to the conditional
exceptional probability given the pair and $W$.

Fix $v,W$ and one suffix residue modulo $2^u$. The
fourth row's first $u$ parities after the cut determine
$t_0(w)$ since $j_0$ is given and $3^{j_0}<2^u$
on (9) for large $u$. There are at most
$\sum_{j\le\eta_u u}\binom uj=2^{o(u)}$ parity words
within the required distance of row two. Average over
residues. Each candidate site satisfying (12) appears
on at least $c_\delta/4$ of them. Thus their number
is at most $2^{o(u)}$ for fixed $v,W$. The exceptional
probability costs $o(u)$ bits since the site uses
$O(u)$ bits and the flag one bit. Conditional
independence of $w$ and $v$ now gives
$$
                 H(t_0(w)\mid W,S)=o(u).                      \tag{13}
$$
Here and below conditioning on $S$ means restricting
to that event.

For fixed $i,j_i,t_i$ the affine formula and (9)
restrict $v$ to an interval of length $u^4 2^u3^{-j_i}$.
Thus each record on $S$ has probability at most
$2^{-au+o(u)}$ even after division by $\Pr(S)$.
The entropy of the first record given $C,S$ is at
least $au-o(u)$. Giving both counts costs $O(\log u)$.
Subtracting (13) proves $H(M\mid C,S)\ge au-o(u)$.
This bounds log alphabet size below. For entropy,
$H(M\mid C)\ge\Pr(S)H(M\mid C,S)$. Let $\delta$ decrease
to zero and $K$ tend to infinity in (9). This gives
the lower bound of (1) for fixed $u$.

## 5. The late observables

Suppose $f$ marks a visit to one. We use the following
specific steps of
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_proof|L16009, Sections 3 and 4]].
On our octave, outside an exceptional set of probability
$o(B^{-1/2})$, either the two lifted rows agree from a
common odd count at most $B/8$ and their visiting labels
agree, or each visiting row first arrives at odd count
$h=N/2+o(B)$. Indeed use the early date
$\lfloor\eta B\rfloor$ of Section 4 with $\eta<1/8$.
On absence of merger there, the minimizing date $p'$
in that argument satisfies
$|p'-B/\gamma|+|2J_{p'}-p'|\ll A_0\sqrt B$ and every
finite arrival date lies between $p'$ and $p'+\sqrt B$.
This gives both bounds on $h$. As there, first take
$B\to\infty$ then $A_0\to\infty$ in the scaled exceptional
probabilities, or choose $A_0$ tending to infinity
sufficiently slowly.

The identity $R^{J_t(y)}(y)=2^tT^t y$ follows by
induction, using homogeneity of $R$ under doubling.
The length bit $b_i=2+L_i-L_{i+1}$ vanishes after
arrival, and $V_i=b_i(x)-b_i(x+1)$. On a miss every
odd part is at least $33$ by Section 3 of L16009.
On a visit the same is true before arrival except
for at most a fixed number of steps, since each odd
part below $33$ visits one in boundedly many steps.
At odd part $z$, the growth factor is $3+1/z$.
Thus for $h$ as above, taking $h=N$ on a miss,
$$
 0\le \log(R^N(y)/y)-N\log 3-(N-h)(2-\log 3)
       \le N\log(100/99)+O(1).
$$
We have $\log(100/99)<1/32$ by the geometric bound
$(1+1/99)^{32}\le1/(1-32/99)<2$, and $\gamma>1/5$
since $3^5<2^8$. Therefore $|D_N|/N$ is below $1/16$
on equal labels and above $1/8$ on different labels for
large $B$, allowing for floors and the negligible
starting log ratio. In the early merger case $D_N=0$.
A prediction with the stated error thus recovers the
mismatch at threshold $3/32$ except with probability
$o(B^{-1/2})$ by the mean square bound.

By the six-product test in Section 3 of L16009, at
any starting index $k$ from $\lceil3N/4\rceil$ through
$N-10$ the word $|V_i V_{i+2}|$, $k\le i\le k+5$,
avoids $11$ and $00000$ exactly on a mismatch, outside
the same exceptional set. Indeed visits have produced
zero rows there and misses have the required live
words. After early merger all differences vanish.
Choose $k$ uniformly on this interval. The needed six
product indices or eight individual indices are at most
$N-3$ and have bounded probability ratios to the original
index law for all
large $B$. Use the same message to predict all of them,
rounding each answer to the nearest member of
$\{-1,0,1\}$. Each rounding error costs at least $1/4$
in squared loss, so the sum of the failure probabilities
is $o(B^{-1/2})$. The index $k$ can use new independent
coins. This reduces all three targets to the unsigned
lower bound.

## 6. Construction and varying cuts

Off $A$ send a null symbol and predict zero. The
finite defects are avoided up to $u$ and the late
differences vanish since the lifted rows agree by
their common odd count at most $u$. Give the wrap a
separate symbol. Otherwise send both records on $A$.
They compute every target, including the late ones,
by the lift identity in Section 5 since $\lfloor
B/8\rfloor>u$ eventually. In the mark experiment
the decoder may use the true mark table.

Keep the count and offset restrictions of (9) without
the gap restriction. The possible first records number
at most $2^{au+o(u)}$. Given the first and $j_1$,
the remaining site satisfies
$$
 |t_1-3^{j_1-j_0}t_0|
 \le 3^{j_1}2^{-u}+(1+3^{j_1-j_0})u^4=2^{o(u)}
$$
as an upper bound, by the affine formula. Thus both
records together have range at most $2^{au+o(u)}$.

For entropy, sending the entire word on the exceptions
costs $O(u^{-3})u$ in weighted entropy, plus at most a
constant for all flags. This gives entropy at most
$au p_u+o(\sqrt u)$. For the alphabet bound return
zero on these exceptions. The count loss is then
$O(u^{-3}u^2)=o(\sqrt u)$. For the other targets
the magnitudes are bounded, including $D_N/N$ by
the range of growth factors. If $B\le u^3$ their
loss is $O(u^{-3})=o(B^{-1/2})$. If $B>u^3$, expose
$\lfloor B/16\rfloor$ more bits. On simultaneous
agreement the targets vanish since the total date is
below $\lfloor B/8\rfloor$ and the paths avoid every
defect through it. By the fair survival estimate of
Section 1, failure costs $O(u/\sqrt B)$ for each fixed
exceptional word since $d\le u$ and $\log(2+|q|)=O(u)$.
The weighted loss is again $o(B^{-1/2})$.

Finally consider the uniform random cut. The upper
bounds apply uniformly over its support by the
fixed-cut result along arbitrary sequences. If the
averaged normalized error tends to zero, then outside
a fraction $o(1)$ of cuts the normalized error tends
uniformly to zero by Markov's inequality with vanishing
tolerance. Here normalize by $\sqrt u$ for counts,
$B^{-1/2}$ otherwise. On those retained cuts the
fixed-cut lower bounds hold uniformly, or there would
be a contradicting sequence. The omitted cuts have
average contribution $o(\sqrt U)$ to $\mathbb E[u\mathbf1_A]$
by (6). The greatest retained cut is $2U-o(U)$. This
proves both parts of (1).
