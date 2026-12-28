---
name: theory/g2_divergence/L16037_entropy_at_the_height_bound/_proof
desc: |
  Equality makes long pieces nearly additive in entropy.
  Replace some block numerators by uniform integers and
  compare the entropy of a continuation before and after
  the substitutions. A rank estimate separates the residues.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16037_entropy_at_the_height_bound/_proof

***

For [[theory/g2_divergence/L16037_entropy_at_the_height_bound/_index|L16037]]
we use binary logs. The only number theoretic input is the
finite-place rational Subspace Theorem in Section 4. We first
describe what $h=s$ implies for blocks of length proportional
to $m$. We then compare an observation of the continuation
with the same observation after random changes in the input.

## 1. Uniform dates and small information losses

Let $I$ be uniform on dates at distance at least $3m$ from
both ends of the list. Write $W(a,b)$ for the successive
parities from $I+a$ through $I+b-1$. Shifting the center by
any deterministic offset of magnitude at most $2m$ changes
its law by $O(m/N)$ in total variation. Thus all fixed
windows at these offsets converge uniformly to the indicated
marginals of $\mu$. Consistency in both directions follows
by dropping at most one boundary occurrence, giving a
stationary two-sided law. Denote its letters by $e_j$.

The first $l$ parities code the starting residue modulo $2^l$
bijectively. Adding $2^j$ preserves the first $j$ parities
and adds a power of three to the site at date $j$, toggling
its parity. This proves the assertion by lifting one bit
at a time. Consequently any $m$-window within the offsets
used here determines the starting site and hence $I$,
by the bound $1\le x_i\le 2^m$ and distinctness. Its entropy
is $\log N+o(1)$.

Use Shannon entropy $H$, mutual information $\mathcal I$,
and binary entropy $H_2$. Put
$$
 h_k=H_\mu(e_0\mid e_{-k},\ldots,e_{-1}).
$$
By the chain rule $h_k$ decreases to the entropy rate $h$.
For fixed $k$, each piece $V$ of length $r\le m$ in any
such window has
$$
 H(V)\le k+r h_k+o(m).
$$
Indeed, charge at most $k$ initial bits, then condition each
bit only on the preceding $k$. Continuity of finite entropy
and uniform window convergence give the error. Sending $k$
to infinity after $m$ gives the upper bound $rh+o(m)$.
For the full window this proves $s\le h$.

Henceforth assume $s=h$. In any partition of an $m$-window
into a bounded number of consecutive pieces, each piece of
length $r$ has entropy $rh+o(m)$. The sum of their entropies
exceeds their joint entropy by $o(m)$, since the upper bounds
already sum to $mh+o(m)$. Thus each piece has mutual information
$o(m)$ with all others together. Conditioning on a further
record of entropy $o(m)$ can change these entropy bounds
by at most $o(m)$.

We will use the following comparison twice. Let $V$ be such
a piece of length $r$ with $r/m$ bounded below by a positive
constant. Give any auxiliary information $Y$ with
$\mathcal I(V;Y)=o(m)$. Fix $v,k\ge1$. For $k\le j\le r-v$
let $P_j$ be the conditional law of the next $v$ letters
at offset $j$ in $V$, given $Y$ and the preceding $j$
letters of $V$. Let $Q_j$ condition only on the last $k$
of those letters, under the actual finite sample law.
For relative entropy $D$ in bits,
$$
 \frac1r\sum_{j=k}^{r-v}\mathbb E D(P_j\Vert Q_j)
                \le v(h_k-h)+o(1).                           \tag{1}
$$
Each summand is the difference of the two mean conditional
entropies, the shorter conditioning first. This first entropy
is at most $v h_k+o(1)$ by the chain rule. In the sum of the
second entropies each interior term in the chain rule for
$H(V\mid Y)$ occurs $v$ times, losing at most $O(v(k+v))$
at the boundaries. Since $H(V\mid Y)=rh+o(m)$ this proves
(1). The mean total variation error tends to zero as $k$
increases after $m$. Indeed relative entropy dominates
$2\|P-Q\|_{\rm TV}^2/\ln2$ by grouping outcomes according
to the sign of $P-Q$ and using the binary second derivative.
For fixed $v$ uniform continuity gives the same vanishing
mean error for entropy.

## 2. Where the next pair can be uncertain

Use height deficits $D_i=m-\log x_i\ge0$. They change by at
most one per step. Pass to a subsequential joint weak limit
of the parities about $I$ and $D_I/m$, writing it $(e,\mathcal D)$
with $0\le \mathcal D\le1$. Compactness follows from that of the
binary sequence space and the unit interval, extending the
finite words arbitrarily beyond their ends. The marginal of
$e$ is $\mu$.

Let $M_k$ and $M$ denote the $\mu$-conditional laws of
$(e_0,e_1)$ given the last $k$ letters of the past and
the whole past respectively. Each of their four coordinates
converges in mean square as $k\to\infty$ by projection onto
increasing subspaces of square integrable functions. Put
$$
 R=\Pr_\mu\{\max_w M(w)<1\}.
$$
We claim
$$
             H(M)=0\quad\text{almost surely on }\mathcal D>0 .        \tag{2}
$$

Fix $0<\delta<1/2$, $l=\lfloor\delta m/4\rfloor$, and
$A=\{D_I\ge\delta m\}$. On $A$ the word $W(l,m)$ determines
$I$, since $x_{I+l}\le2^{m-l}$ and its $m-l$ parities are
given. Thus
$$
 \Pr(A)H(W(0,l)\mid A)=o(m),
$$
where this entropy uses the law restricted to $A$. Indeed
on $A$ the entropy equals the mutual information with
$W(l,m)$, and the mean mutual information conditional on
the indicator of $A$ is at most the unconditional one plus
one bit.

Apply (1) to $V=W(0,l)$ with $Y$ this indicator and $v=2$.
The sum of $\mathbb E[1_A H(P_j)]$ is $o(m)$ by the last
display and the chain rule, with each letter charged at
most twice. For $j<l$, $D_{I+j}>2\delta m$ implies $A$.
Consequently the mean over $j$ of
$\mathbb E[1_{\{D_{I+j}>2\delta m\}} H(Q_j)]$ tends to zero
in the iterated limits. For fixed $k$ the conditional laws
$Q_j$ converge to the corresponding $M_k$ on every context
of positive limiting probability, uniformly in $j$. The
remaining contexts have vanishing total probability.
Recentering at $I+j$ and taking the lower limit on the open
condition $\mathcal D>2\delta$ therefore bounds
$\mathbb E[1_{\{\mathcal D>2\delta\}}H(M_k)]$ by an error tending to
zero with $k$. This uses only finite context events, which
are both open and closed. Send $k$ to infinity and then
$\delta$ to zero to obtain (2).

For fixed $0<\xi<1$ and $0<\eta<1/2$ put
$$
 d=\lfloor\eta m\rfloor,\qquad
 E=\{\max_{-d\le t\le0}D_{I+t}<\xi d\}.
$$
For every fixed finite context event $A'$ write $A'_t$
for its occurrence centered at $I+t$. Then
$$
 \liminf_{\eta\downarrow0}\liminf_{m\to\infty}
 \min_{-d\le t\le0}\Pr(E\cap A'_t)
          \ \ge\ \Pr(\mathcal D=0,\ e\in A').                       \tag{3}
$$
Indeed $D_{I+t}/m<\xi\eta/8$ gives $D_{I+t}<\xi d/4$ for
large $m$. If $E$ fails too, at least $\xi d/4$ dates in
the interval have deficit between $\xi d/3$ and $3\xi d/4$,
by the unit step bound. The probability of this many such
dates is at most
$$
 \frac{4(d+1)}{\xi d}
 \big(\Pr\{\xi\eta/4\le D_I/m\le \xi\eta\}+O(m/N)\big)
$$
for large $m$, by averaging their count. For fixed $\eta$ use
the closed interval to bound the upper limit, then let
$\eta\downarrow0$. The limiting mass of $0<\mathcal D\le\xi\eta$
vanishes. For the lower bound on the low deficit event with
$A'_t$, recenter and use the open condition
$\mathcal D<\xi\eta/8$. This proves (3) uniformly in the offset.

On $E$, for every subinterval of these last $d$ steps with
length $l$ and odd count $q$, we have
$$
                       |\theta q-l|\le 2\xi d                \tag{4}
$$
for large $m$. The endpoint logs differ by less than $\xi d$
and the total log correction from odd departures is
$O(d2^{-m+\xi d})$.

## 3. Reading a residue from the continuation

For a word of length $m$ with $J$ ones at positions
$0\le t_1<\cdots<t_J<m$ define its numerator
$$
                  P=\sum_{i=1}^J 2^{t_i}3^{J-i}.
$$
For $W(-m,0)$ we have $2^m x_I=3^J x_{I-m}+P$ by iteration.
Write $\langle z\rangle_M$ for the least nonnegative residue
modulo $M$, inverting any coprime denominator. Fix $b\le d$
positive and put
$$
 R_J(P)=\langle 2^{-m}P\rangle_{3^J},\qquad
 F(P)=\langle R_J(P)\rangle_{2^b}.
$$
The word $W(0,b)$ specifies $x_I$ modulo $2^b$. Also
$x_I<2\cdot3^J$ since $x_{I-m}\le2^m$ and
$P/(2^m3^J)<\sum_{i\ge1}3^{-i}<1$. Hence $J$ and one bit
for $\lfloor x_I/3^J\rfloor$ suffice to compute $F(P)$
from that word. Section 1 gives
$$
                       H(F(P))\le b h+o(m).                 \tag{5}
$$
At fixed $J$, knowing $F(P)$ and any integer translation
$T'$ leaves at most two possibilities for $F(P+T')$.
Indeed adding $R_J(T')$ to the inner residue can wrap at
most once modulo $3^J$. This holds for arbitrary integer
numerators in both directions.

Split the final $d$ letters of $W(-m,0)$ into $K$ consecutive
blocks with lengths differing by at most one. Number them
backwards from the endpoint. Let $d_i,k_i$ be their lengths
and odd counts, with partial sums $s_i,n_i$ from $s_0=n_0=0$.
The contribution to $P$ of the numerator $P_i$ of block $i$
is $u_i P_i$ with
$$
                 u_i=2^{m-s_i}3^{n_{i-1}}.
$$
Keep the counts and the initial $m-d$ letters fixed. Replace
each $P_i$ either by zero or by an independent uniform
integer $U_i$ from 0 through $2^{d_i}-1$. Call the latter
blocks active, of total length $a$, and write $P'$ for
the resulting numerator. No parity realization of these
replacement integers is required.

## 4. The projection after replacement

For fixed $K$ and $0<\tau<1/10$, choose $\xi$ sufficiently
small in terms of $K,\tau$. At fixed $\eta>0$ and for all
large $m$, if $a+\tau d\le b\le d$, the replacement law at
any fixed prefix and counts occurring on $E$ satisfies
$$
                        H(F(P'))\ge a-O(K\xi d+K).           \tag{6}
$$
We prove this using only (4) and the stated arithmetic input.

Suppose two lists have the same observation but different
inner residues, whose difference is $D$. Then $2^b\mid D$
and $0<|D|<3^J$. Take differences of replacement integers
in the same order, with both entries zero at inactive blocks.
Define
$$
 \Delta_i=2^{-s_i}3^{n_{i-1}}(U_i-U_i'),\qquad
 Z_i=D-\sum_{j<i}\Delta_j\quad(i\text{ inactive}),\qquad
 Z_*=D-\sum_j\Delta_j.
$$
The inner congruence gives
$$
 Z_*\in 2^{-d}3^J\mathbb Z,\qquad
 Z_i\in 2^{-s_{i-1}}3^{n_i}\mathbb Z .
$$
Indeed $Z_i$ has denominator dividing $2^{s_{i-1}}$ and
the remaining terms are divisible at three by $3^{n_i}$.
By (4), $|\Delta_i|\le2^{2\xi d}$. Thus every $Z$ differs
from $D$ by at most $K2^{2\xi d}$ and is nonzero for
large $m$ since $b\ge\tau d$.

If examples persist for unbounded $m$, keep the same active
positions and a rational subspace of least dimension $l$
containing examples for unbounded $m$, in the coordinates
$D,Z_i,Z_*$. Associate to these coordinates the intervals
$[0,0]$, $[s_{i-1},s_i]$, and $[d,d]$ respectively. On the
subspace, greedily take a basis of coordinate forms in order
of increasing left endpoints, $D$ first. Call it the early
basis. Take another by decreasing right endpoints, $Z_*$
first, the late basis. Both choices are fixed since the order
is fixed and both initial forms are nonzero. If $S$ is the
sum of the early left endpoints and $T'$ the sum of the
late right endpoints, then
$$
                         T'-S\ge d-a .
$$
For a cut $t$ inside $(0,d)$, the forms with left endpoint
at most $t$ and those with right endpoint at least $t$
together span the dual. Inside an inactive block both spans
contain its nonzero form. Their ranks therefore sum to at
least $l$, and at least $l+1$ on a set of length $d-a$.
The greedy bases count the two ranks at every cut. Integrating
their sum minus $l$ gives $T'-S$.

Evaluate the early basis at two and the late basis at three,
normalizing $|p|_p=1/p$. Their respective products of absolute
values are bounded by
$$
        2^{S-b},\qquad 2^{-T'-(\theta J-d)+O(K\xi d)}.
$$
Here $D$ saves $b$ bits at two. At three we use (4) to
replace $\theta n_i$ by $s_i$ and use $\theta J$ instead
of $d$ for $Z_*$. At infinity take $D$ and each other early
form minus $D$, another basis. Their product is at most
$2^{\theta J}(K2^{2\xi d})^{l-1}$. Since $l\le K+2$, the
combined product is at most
$$
 2^{a-b+O(K\xi d+K\log(2K))}\le 2^{-\tau d/2}
$$
for sufficiently small $\xi$ and large $m$.

Use the early coordinates as parameters. The three bases
are fixed rational forms in those parameters. Multiplying
by $2^d$ makes the parameters integers of size $2^{O(m)}$
and leaves the product unchanged. Dividing by their common
divisor can only decrease it, since for positive integer $g$
the product of $|g|_v$ over $\infty,2,3$ is at least one.
Thus for the primitive integer vector $y$ the product is
at most $\|y\|_\infty^{-\delta}$ for some fixed $\delta>0$,
since $d/m\to\eta>0$. In dimension $l\ge2$ the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem (1.1)]]
puts all such vectors in finitely many proper rational
subspaces. Indeed the finite local norms of $y$ are one
and its height is $\|y\|_\infty$, giving exactly that form
of the hypothesis. One proper subspace would contain
examples for unbounded $m$, contradicting minimality.
In dimension one the primitive parameters are $\pm1$
and the product is bounded away from zero.

Therefore each observation fixes the inner residue for
large $m$. Given the active integers earlier in block
index, reduction modulo $3^{n_i}$ determines $U_i$ modulo
$3^{k_i}$, since the coefficient after removing $3^{n_{i-1}}$
is a unit and the later terms vanish. The number of choices
is at most $1+2^{d_i}3^{-k_i}$, with log at most $1+2\xi d$
by (4). The active list has entropy $a$, so the conditional
entropy lost in the observation is at most $K(1+2\xi d)$.
This proves (6).

## 5. One substitution

Let $C$ record $1_E$, all block counts, and the count in
the initial prefix, so $H(C)=O_K(\log m)$. Write $p_E=\Pr(E)$
and use weighted entropies
$$
 H_*(X\mid Y)=p_E H(X\mid C,Y,E),
$$
taking zero when $p_E=0$. Here the right hand side uses
the law restricted to $E$. The chain rule holds with these
weights.

Consider any stage with some blocks already replaced by
zeros or independent uniforms, at fixed choices of their
types. For a block still present write $r=d_i$, $u=u_i$,
$Z=\langle P_i\rangle_{2^r}$, and write the current numerator
as $T_0+uP_i$. Given $C$, the digits of $Z$ read from low
to high encode the block parities bijectively on their
support, preserving prefixes. Indeed $Z$ is the starting
site multiplied by $-3^{k_i}$ modulo $2^r$. With $k_i$
fixed this odd multiplier and parity lifting give a bijection
of all length $r$ words with all residues, agreeing with
the formula for words of that count.

The block word $V$ has mutual information $o(m)$ with
$(C,T_0)$, since $T_0$ uses only the other pieces, $C$,
and independent randomness. This follows from Section 1
and $H(C)=o(m)$. In particular
$\mathcal I(Z;T_0\mid C)=o(m)$. Take a fresh uniform $U$
modulo $2^r$, independent of all previous data, and set
$$
             B=\langle U-Z\rangle_{2^r},\qquad
             G=F(T_0+uU).
$$
The difference $B$ is uniform independently of $(T_0,P_i,C)$.
On $E$, $P_i/2^r\le r2^{2\xi d}$ by applying (4) to each
suffix after a one in the numerator formula. Given $B$,
the quotient $\lfloor P_i/2^r\rfloor$ and one bit for
wrapping determine $U-P_i$. The translation observation
in Section 3 thus gives
$$
 H_*(F(T_0+uP_i))\ge H_*(G\mid B)-O(\xi d+\log m).           \tag{7}
$$

For each $0<\epsilon<1$ we claim there is $0<\lambda<1/4$
depending only on $\epsilon,\mu$ with
$$
 H_*(B\mid G)\ge(1-\lambda)H_*(U\mid G)
                +\lambda r(R-\epsilon)-o(m).                \tag{8}
$$
This holds for any fixed $K,\xi$ and sufficiently small
fixed $\eta$. The point is that we need no independence
of the whole original block from the rest of the word.

**A finite entropy bound.** Fix an integer $v>20/\epsilon$.
Choose $0<\sigma<1/4$ so that $\max_w M(w)\le1-3\sigma$
on a set of probability at least $R-\epsilon/10$. For
independent residues $D',E'$ modulo $2^v$, suppose every
class modulo four has $E'$-probability at most $1-\sigma$.
Then, for a common $\lambda$ as above, with subtraction
in this group,
$$
 H(D'-E')\ge(1-\lambda)H(D')+\lambda(v-2-\epsilon v/10).
                                                                    \tag{9}
$$
Mixing translates always gives $H(D'-E')\ge H(D')$.
Equality forces all translates of positive weight to agree
by strict concavity. The difference of two support points
of $E'$ in distinct classes modulo four generates a subgroup
of size at least $2^{v-2}$. Invariance under its translations
forces $H(D')\ge v-2$. Thus on the compact set with
$H(D')\le v-2-\epsilon v/10$ the gain has a strictly
positive minimum. Take $\lambda$ so small that $\lambda v$
is below this minimum. Above that threshold for $H(D')$,
monotonicity suffices.

**Conditional digit laws.** For each window of $v$ digits
starting at offset $j$ from the low end, write $U_j,Z_j,B_j$
for the digit groups, viewed as residues modulo $2^v$.
Reveal the history
$$
 \mathcal H_j=(C,G,U_{<j},Z_{<j}),
$$
where the subscript $<j$ gives all lower digits. It determines
the incoming borrow. The stronger history
$(C,T_0,U,Z_{<j})$ also determines $\mathcal H_j$. For
$j\ge k$ the lower $Z$ digits and $C$ give the preceding
$j$ letters of $V$, and conversely. Use (1) for
$Y=(C,T_0,U)$, legitimate since $U$ is fresh. The law
of $Z_j$ under the stronger history is therefore close on
average to the law obtained by applying the prefix bijection
to $Q_j$ from (1). This comparison law is a function of
$\mathcal H_j$ alone, since it uses only the last $k$
letters, the lower digits, and the count.

Given $\mathcal H_j$, compare $(U_j,Z_j)$ with the product
of its actual $U_j$ marginal and this comparison law for
$Z_j$. Conditional on the stronger history $U_j$ is fixed.
Averaging back gives a total variation error bounded by the
mean stronger-history error, by convexity. Hence the mean
error in the entropy of $B_j$, computed by subtracting the
two digit groups with the known borrow, tends to zero as
$k$ grows after $m$. This also holds after weighting each
history by $1_E$, without dividing by $p_E$.

For sufficiently large fixed $k$, the event
$\max_w M_k(w)\le1-2\sigma$ has probability at least
$R-\epsilon/5$ jointly with $\mathcal D=0$ in the limit of
Section 2, by (2) and mean square convergence. This event
uses just $k$ letters. The first two digits of the comparison
law correspond bijectively to its first two parity letters.
Uniform convergence on the positive-mass contexts and (3)
therefore ensure that for small enough $\eta$ and large
$m$, the histories inside $E$ on which the comparison law
passes the mod-four test in (9) have total probability at
least $R-3\epsilon/10$, uniformly in $k\le j\le r-v$.

**Adding the digit bounds.** Partition the digits into full
windows starting at offsets $j\ge k$ in one residue class
modulo $v$, discarding at most $k+2v$ digits. For each such
partition the sum of the weighted conditional entropies of
$B_j$ given $\mathcal H_j$ is at most $H_*(B\mid G)$, by
the chain rule since all earlier digits of $B$ are known.
For $U_j$ the corresponding sum is at least
$H_*(U\mid G,Z)-k-2v$, by revealing all of $Z$. Also
$$
 \mathcal I(U;Z\mid G,C)
 \le\mathcal I(U,G;Z\mid C)
 \le\mathcal I(T_0,U;Z\mid C)=o(m).
$$
This bounds the weighted information loss from revealing
$Z$ because $C$ includes $1_E$.

Average over all $v$ partitions so every eligible offset
is charged with weight $1/v$. Apply (9) on the good
histories and use monotonicity of the product comparison
elsewhere on $E$. Choose $k$ sufficiently large that the
mean entropy error above, after summation with weight $1/v$,
costs at most $\epsilon\lambda r/10$ for large $m$. This
is possible since the limiting bound in (1) is independent
of the block proportions. The extra term from (9) is at
least
$$
 \lambda\frac{r-k-v+1}{v}(v-2-\epsilon v/10)
                       \max(0,R-3\epsilon/10).
$$
Since $2/v<\epsilon/10$, the resulting inequality gives (8).

## 6. Combining the substitutions

Uniformity gives $H_*(B)=H_*(U)=p_E r$. Insert (8) in
$H_*(G\mid B)=H_*(G)+H_*(B\mid G)-H_*(B)$ and use
$H_*(U\mid G)=p_Er+H_*(G\mid U)-H_*(G)$. Given $U$ the
translation can be reversed at cost one bit, so
$H_*(G\mid U)\ge H_*(F(T_0))-1$ by independence of $U$.
Together with (7) this yields
$$
 \begin{aligned}
 H_*(F(T_0+uP_i))\ge {}&
 \lambda H_*(G)+(1-\lambda)H_*(F(T_0))\\
 &-\lambda r(p_E-R+\epsilon)-O(\xi d+\log m)-o(m).
 \end{aligned}                                                 \tag{10}
$$

Fix $\epsilon$ and the resulting $\lambda$. For
$0<\tau<\lambda/4$ take $b=\lceil(\lambda+2\tau)d\rceil$.
Iterate (10) over all $K$ blocks. The resulting weighted
sum of entropies is the average over fixed replacement
patterns chosen by activating each block independently
with probability $\lambda$. Their total active length $a$
has mean $\lambda d$ and variance at most
$\sum_i d_i^2\le d^2/K+O_K(1)$. Choose $K$ large enough
that for large $d$ the probability of $a>(\lambda+\tau)d$
is at most $\tau$ by the variance bound. The expected length
retained on the complementary event is at least
$(\lambda-\tau)d$, since $a\le d$.

On this event (6) applies after additionally giving the
initial prefix. The active integers are independent of
that prefix, $C$, and the original word. Hence the final
average is at least
$p_E(\lambda-\tau)d-O(K\xi d+K)$, using zero on discarded
patterns. Initially $H_*(F(P))\le H(F(P))$ by conditioning.
Use (5), sum the errors from (10), and divide by $d$ at
fixed $K,\xi,\eta$ to obtain
$$
 (\lambda+2\tau)h
 \ge (\lambda-\tau)p_E-\lambda(p_E-R+\epsilon)
                         -O(K\xi)-o(1).
$$
The net contribution of $p_E$ is at least $-\tau$. After
choosing $K$, take $\xi$ arbitrarily small as in Section 4,
then $\eta$ small enough for Section 5, and then $m$ large.
Let $\tau$ decrease to zero with $\epsilon,\lambda$ fixed.
This gives $h\ge R-\epsilon$ and hence $h\ge R$.

## 7. The two components

Let $q$ be the conditional probability of $e_0=1$ given the
whole past. Since
$$
 h=\mathbb E H_2(q)\le\Pr(0<q<1)\le R\le h,
$$
$q$ takes values only in $\{0,1/2,1\}$ and whenever the first
bit is determined, so is the pair, up to null sets. On that
event the next bit is therefore also determined at the next
date. By stationarity the event $\{q=1/2\}$ is invariant up
to null sets. It has probability $h=s$. As this event is
past measurable at every date, conditioning on it gives
independent fair bits by successive conditioning. On its
complement the next bit is determined by the past, giving
entropy rate zero if this complement has positive measure.

To compute the mean odd proportion, sum the log recurrence
over all $N$ departures. The final log differs from the
initial one by $O(m)$ since $x_N\le2^{m+1}$. The corrections
sum to $O(\log N)$ by the harmonic sum over distinct positive
inputs. Dividing by $N$ gives $\mu(e_0=1)=1/\theta=p$.
Therefore $p\le s/2+1-s$, or $s\le2(1-p)<1$. Both components
have positive weight. Their invariant event rules out
ergodicity, as required.
