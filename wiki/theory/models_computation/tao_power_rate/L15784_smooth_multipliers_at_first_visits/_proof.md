---
name: theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_proof
desc: |
  Restore exact parity counts before testing a clock
  difference on two fresh starts. On one ray, delay the
  comparison until the remaining scales separate.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_proof

***

For [[theory/models_computation/tao_power_rate/L15784_smooth_multipliers_at_first_visits/_index|L15784]]
use binary logarithms. Write $\theta=\log 3$,
$\gamma=1-\theta/2$, $q=4/3$, $X=2^N$ and
$M_t=t-2J_t$. At the first visit to $y$ write $M_y(x)$
for this clock, with a target subscript in place of a
date. We assume the finite-place rational Subspace Theorem
at $\infty,2,3$ as in L14174, L14401 and L15783.
We use these results and all other inputs below at
the standing specified on the claim page.

## 1. Which pairs can contribute?

At a first visit at time $t$,
$$
 D_y(x)=\frac{x}{y}2^{-M_y(x)}q^{-J_t(x)}.
$$
In the quotient by $q^{\mathbb Z}$, three equals four.
Thus every allowed multiplier has a representative
$(y/z)2^K$, unique since $2^a=q^b$ forces $a=b=0$ for
integers $a,b$. In an exact match the ratio $x/w$ has
zero valuation at every prime above three. Write
$$
 x=2^i3^r u,\quad w=2^j3^s u,\quad
 \min(i,j)=\min(r,s)=0,\quad g=r-s,
$$
with $u=\gcd(x,w)$ and nonnegative exponents.
The initial $i,j$ halvings cannot hit the odd targets.
Disjointness excludes $g=0$, since then the remaining
starts coincide. Cancelling the initial halvings gives
the exact matching condition
$$
 K=-2g+M_y(3^r u)-M_z(3^s u).                              \tag{1}
$$

Let $D$ consist of the positive integers $a$ with
$2^{l/16}T^la\ge a$ for every integer $l\ge0$. It consists
of odd integers, and every path enters it by its earliest
tilted minimum. Stop both reduced starts at first entry
into $D\cup\{y,z\}$. Write $v_1,v_2$ for the sites
and $C_1,C_2$ for the clocks there. Strictness persists
after the initial halvings. It rules out an earlier site
in $D$, and disjointness rules out $z$ in the first path
before $y$. The second path cannot visit $y$ before $z$.
Thus we need only bound the event
$$
 v_1=y,\quad v_2\ne y,\quad v_2\in P(z),\qquad
 C_1-C_2=K+2g+M_z(v_2),                                    \tag{2}
$$
where $P(z)$ denotes the visitors to $z$. The term $M_z(v_2)$
is a fixed function on that set. Neither deadline is needed.

## 2. A comparison preserving exact counts

Take $u$ uniform on the integers in $[2^B,2^{B+1})$,
$B$ a large integer, with $|g|\le 10\log B$. Write
$a_1=3^r,a_2=3^s$. We compare any test of the two stopped
sites and clocks with values in $[0,1]$ to tests on new
starts. Use 30 equally spaced cuts in $[bB,2bB]$ rounded
to even integers inside the interval, with $b=1/1000$.
At cut $n$ take one uniform positive representative $W$
modulo $2^n$ and an independent uniform real $U\in[1,2)$.
Form
$$
 H_i=J_n(a_iW),\quad A_i=2^{B-n}a_i3^{H_i},\quad
 X_i'=\lfloor A_iU\rfloor.                                  \tag{3}
$$
Start afresh at these two integers and add $n-2H_i$
to their stopped clocks. If $F$ is the original expectation
and $F_n'$ the expectation after this replacement, we claim
$$
 F\le\sum_n F_n'+O(B^{-2}).                                 \tag{4}
$$
The fixed factor from summing over cuts will be harmless.

**Resampling.** At each cut partition the octave of $u$
into consecutive bins of integer length
$L=\lceil2^{\gamma n+2n^{.8}}\rceil$. Draw independent
uniform real shifts on the respective $[0,L)$ at all
cuts, independently of $u$, even for incomplete bins.
Charge the union of incomplete last bins as an exception
of exponentially small probability. Set each rotated test
to zero on its own incomplete bin. In a full bin add the
shift modulo $L$ within the bin to obtain $u'$. Conditional
on the original point in a full bin, $u'$ is uniform on
its bin. Use the actual counts $h_i=J_n(a_i u)$ for now
and the new sites $\lfloor a_i3^{h_i}2^{-n}u'\rfloor$.

Let $m=\lfloor bB/200\rfloor$. Early stops in the original
paths through $n+m$ or in the new paths through $m$ cost
exponentially little, uniformly in $y,z$. Indeed
$\#(D\cap[1,V])\ll V^{.99}$ by the argument of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
On $[2^l,2^{l+1})$ the $l$ parities have the fair law,
since each extra bit of the starting integer toggles
the next parity by an odd slope. The affine formula gives
$T^l a\le 3\cdot 3^{J_l(a)}$ there, by summing the
geometrically weighted additive terms. For large $l$
membership requires $J_l>.57l$, whose probability is
at most $\exp(-2(.07)^2l)\le 2^{-.01l}$.
For either path with initial scale $A$ and duration $t$,
all sites are below $2^{t+1}A$ and each has fewer than
$2^{t+1}$ predecessors through $t$. For the original
progression take $A=2^B a_i$ and divide this count by
$2^B$. For the new paths sum over the $n+1$ possible
counts in one row, dropping the count condition.
The unconditional rotated point on full bins has uniform
length weights, so each floor costs at most $1/A$ with
$A=2^{B-n}a_i3^{h_i}$. In both cases
$\log A\ge .998B$, $t\le .003B$, and the polynomial
factors leave exponential decay.

**Simultaneous failure.** Conditional on the first $n$
low bits, the site $T^n(a_i u)$ equals
$a_i3^{h_i}2^{-n}u+U_i$ with a known offset $U_i\ge0$.
The fair marginal satisfies $\mathbb E U_i=n/4$,
since the mean slope of each next step is one and
its mean additive term is $1/4$. Except at cost smaller
than every inverse power of $B$, at every cut we have
$U_i\le 2^{n^{.7}}$ and $|h_i-n/2|\le n^{.7}$ by Markov
and the binomial tail.

Condition also on all shifts. The displacement to the
new site is among the floors and ceilings of
$$
             a_i3^{h_i}2^{-n}v-U_i
$$
for $v$ the shift or the shift minus $L$. Test all
candidates on the full original octave without conditioning
on the bin or the wrap.
Each integer displacement $I$ satisfies
$\log(2+|I|)=O(n^{.8})$ under these bounds.
The next $m$ bits of the old site are uniform since
the unread integer has odd slope $a_i3^{h_i}$.
For each $I\ne0$, the probability of failure to agree
in both site and added count after $m$ steps is
$O(B^{-.1})$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at gap zero. This event depends only on those $m$ bits.
One may lift both sites to positive integers by a common
multiple of $2^m$, since equality with equal counts is
unchanged. Zero displacement already agrees.

At each cut take the event that its offset and count
bounds hold but some candidate fails in either row.
Its conditional probability is $O(B^{-.1})$, and the
event is known by the next cut. Thus all 30 such events
occur with probability $O(B^{-3})$. Including the discarded
exceptions, with probability $1-O(B^{-3})$ at least one
cut preserves both stopped records after adding the
clock corrections. Bound the test by summing the rotated
tests over all cuts on that event, then drop the event.

**Restoring the period law.** For each cut replace the
pair of counts jointly with its bin by the product
of the count law in (3) and the bin law. Here the
independence is from the bin only. For any fixed count
pair let $f$ be its indicator on the input period $2^n$.
By [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]],
proof (8), the normalized Fourier coefficients satisfy
$$
  \sum_{0<|k|/2^n\le2^{-\gamma n-n^{.8}}}
                  |\widehat f(k)|^2\ll n^{-8}.
$$
Use least absolute residues. Both exponents of three
are below $n^{.65}$ and the intercepts are zero.
Average $f$ over $M=\lfloor2^{\gamma n+1.5n^{.8}}\rfloor$
consecutive integer shifts. Against any bounded test of
the bin of absolute value at most one this changes the
mean by $O(M/L+L2^{-B})$, by counting boundary points.
Outside the displayed band and zero, the averaging
multiplier is $O(2^{-.5n^{.8}})$ by the geometric sum.
Parseval therefore bounds the normalized second norm
about the period mean by $O(n^{-4})$. The octave consists
of full periods. Cauchy-Schwarz and summation over at
most $(n+1)^2$ pairs give error $O(B^{-2})$. A rotated
test averaged within its bin is precisely such a bin
test for each count pair. The bin weights equal the
real length weights up to the discarded end. This proves
(4) without selecting a cut according to its outcome.

## 3. The two savings

For (2) at the new starts put $g'=g+H_1-H_2$.
If $g'=0$, then $A_1=A_2$, so the identical new
starts have the same stopped label. This gives zero.
No such deletion based only on counts was made on the
original paths. In the period experiment, agreement in
site and adjusted count implies $g'=0$. L14135 with
gap $|g|$ and intercept zero therefore gives
$$
                \Pr(g'\ne0)\ll(1+|g|)/\sqrt B.
$$
The order of the rows in this application can be reversed
because one of $r,s$ is zero.

Apart from a superpolynomially small binomial tail,
$|H_i-n/2|\le\sqrt B\log B$. Then $w_*=\min_i\log A_i$
is comparable to $B$ and
$|\log(A_1/A_2)|=\theta |g'|\le w_*^{.60}$.
For each such count pair with $g'\ne0$ apply the
continuous distinct-label bound of
[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_index|L15783]]
to the fresh common $U$. Require distinct labels and
the new clock difference
$$
                       K+2g'+M_z(v_2).
$$
This follows from (2) after subtracting the two
corrections. It is a prescribed partial function of
the second label, as allowed there. The stop set is
the same in both rows with at most two added sites.
Thus the conditional cost is $O(B^{-1/2})$ uniformly.
Multiplying by the surviving mass and using (4) bounds
the probability of (2) by $O((1+|g|)/B)$.

Put $L_*=\max(2^i3^r,2^j3^s)$. In each dyadic range
$2^k\le L_*<2^{k+1}$ there are $O((k+1)^2)$ tuples,
since only the two exponent differences are free.
Each allows at most $X/L_*$ values of $u$. The rays with
$L_*>N^3$ cost $O(XN^{-3}\log^2 N)$ in total.
For the others discard $u<2^{\lceil N/2\rceil}$ at
total cost $O(2^{N/2}(1+\log N)^3)$ and enlarge a last
partial octave. The bound applies since $|g|\le10\log B$
for large $N$. Summing octave lengths and then the
convergent series $\sum(1+|g|)/L_*$ gives $O(X/N)$
pairs uniformly in $K$.

For the size of the strict list apply
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
with modulus one, empty prime set, $\alpha=\epsilon=1/2$,
zero prefix length and imbalance, window $(-1,1)$.
With $L=\log(X/y)\ge N/2$ the resulting times are at
most $L/\gamma+\sqrt L<5N$ for large $N$. This gives
$\gg X/y$ strict entries. Each covered entry contributes
at least one ordered pair, even with reuse, proving
the upper coverage bound.

## 4. Strictness as a label

For the lower bound fix $y,z$. Temporarily omit deadlines.
Define
$$
 Z_y=\{a\in P(y):2^{i/16}T^ia\ge a
                    \text{ for }0\le i\le t_y(a)\}.
$$
A strict visit to $y$ is equivalent to first entering
$Z_y$ at $y$. Indeed on a visit, any earlier such site
precludes strictness, and on a failure of strictness
the earliest tilted minimum up to the visit occurs
earlier and belongs to $Z_y$. A nonvisitor cannot enter.
The use of the earliest minimum covers equalities.

We have $\#(Z_y\cap[1,V])\ll_y V^{.99}$. On a large
octave $[2^l,2^{l+1})$ a visit by $l$ would have tilted
value at most $2^{l/16}y<2^l$. For a later visit the
date $l$ test gives the same count bound as for $D$
in Section 2.

For $R\ge y$ test first entry into $Z_y\cap[1,R]$
at $y$. This is a finite mark, invariant under $T$
off that finite set. It accepts every strict visitor.
On a false positive the first entry into $Z_y$ is
some $a>R$. This entry is strict. Indeed the earliest
minimum through the visit to $y$ belongs to $Z_y$,
and any prior entry into $Z_y$ would give a tilted
value no larger than that minimum. Thus the first
entry realizes the earliest minimum.

By the paper's uniform upper estimate for strict
arrivals below a cutoff in Part IV, also used in
L15783 Section 1, at most $O(V/a)$ starts through $V$
reach $a$ strictly. Hence the error on a uniform
octave is at most
$$
                O\left(\sum_{a\in Z_y,\ a>R}1/a\right)
                   = O_y(R^{-.01}).
$$
By L14130 the finite mark has a limiting mass, the same
on initial segments and octaves by subtraction. Sending
$R$ to infinity gives a limiting mass $\sigma_y$ for
strict visits. It is positive by L14134. We will use
the approximation only after restarting.

## 5. A lower bound on a single ray

Use $x$ uniform in $[2^B,2^{B+1})$ for $B=N-3$ and
$w=3x$, so both are below $X$. Start with adjusted
counts $0,1$ respectively. Put
$$
 n=\lfloor(B-B^{.90})/\gamma\rfloor,\qquad
 r_0=\lfloor B^{.84}\rfloor .
$$
We use the paper's pair cutoff lemma as in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]],
proof Sections 2 and 3. In the lemma on running a
pair to the cutoff in Part II, take starting height
$B$, count offset one, intercept zero and both fixed
bounds one. Its track 1 starts at $3x$ with count one
and track 2 at $x$ with count zero. Track 1 is upper at
a tie. We spell out the comparison we use.

For any deterministic $0\le m\le n$, the expectation
of a $[0,1]$ test of both sites, adjusted counts and
future paths from $m+r_0$ changes by $O(B^{-.68})$
under the following replacement. Run the two paths
for $m$ steps on common fair low bits. Write $p_i$
for the resulting adjusted counts, $g_m=|p_1-p_2|$.
In order of increasing count the sites have relation
$Y,3^{g_m}Y+I_m$, with the tie order of the pair lemma.
Require at each $j\le m$ that each count increase is
within $B^{.54}$ of $j/2$ and
$|I_j|/(1+3^{g_j})\le B^{20}$. Give zero contribution
on failure. Retain the counts and replace $Y$ by a
fresh uniform integer on the octave of log height
$$
 v=B-m+\theta\min(p_1,p_2)=B-\gamma m+O(B^{.54}).
$$
Continue both paths including the delay $r_0$.

On the original inputs, except at cost $o(B^{-1/2})$,
both log heights at all $0\le i\le n+r_0$ are at least
$$
                         B-\gamma i-O(B^{.84}).                \tag{5}
$$
Indeed in the comparison the lower-count input has log height
at least $v$ and the higher-count input at least $v-1$ for large $B$,
by the intercept bound. Each step loses at most one bit.
Test for failure of the claimed bound at $m+r_0$, using
$m=0,r_0,2r_0,\ldots$ through $n$ and including $n$.
The sum of errors is $O(B^{.16-.68})$. Between tests
work backwards from the next one using $T(a)\le 2a$.

At $m=n$ restore the original order $x,3x$. Test for a
strict visit to $y$ from the delayed site of track 2
and a visit to $z$ from that of track 1. Require
both total arrival dates to be at most
$B/\gamma+B^{.85}$ and the absolute difference of
total clocks at most $C\sqrt B$ for a fixed large $C$.
These are tests from $n+r_0$ since the recorded counts
include the known initial offsets. On (5) neither target
could have been hit earlier. Also every earlier strict
inequality holds since, for $i\le n+r_0$,
$$
 (\gamma-1/16)(B/\gamma-i)\gg B^{.90}
                  \gg B^{.85}+B^{.84}+\log y.
$$
Both deadlines follow from $1/\gamma<5$.

**Enough separated histories.** On fair bits the signed
gap of adjusted counts starts at one and is a martingale
with increments of absolute value at most one. Each next
parity is fair conditional on the common low bits.
Once sites and counts agree, the increments vanish.
By L14135 the probability of no such agreement at $j$
is $O(1/\sqrt{j+1})$. Orthogonality of increments gives
$$
 \mathbb E g_n\ge1,\qquad
 \mathbb E g_n^2\ll\sqrt B,\qquad
 \Pr(g_n>0)\ll B^{-1/2}.
$$
Thus gaps below $c_1\sqrt B$ contribute $O(c_1)$ to
the mean, and gaps above $C_1\sqrt B$ contribute
$O(1/C_1)$. For suitable fixed positive $c_1,C_1$,
the intervening range has mass $\gg B^{-1/2}$.
The good-history restrictions cost $O(B^{-9})$ by
the marginal binomial tails and the bounded expectation
of $\sqrt{|I_j|/(1+3^{g_j})}$ in the cutoff lemma.
Keep only these good histories in the indicated range
for a lower bound.

**The delayed tests on a retained history.** Now
$v=B^{.90}+O(B^{.54})$ and $g_n\asymp\sqrt B$.
Replace $I_n$ by an independent uniform integer $R'$
in $[0,3^{g_n})$. With $R'$ fixed the two upper inputs
differ by a shift of log size $O(\sqrt B+\log B)$.
By L14135 at gap zero, their sites and added counts
agree after $r_0$ steps except with probability $o(1)$.
Indeed the stride in $Y$ is odd, the incomplete period
costs $O(2^{r_0-v})$, and a zero shift costs nothing.
The delayed test is therefore preserved at cost $o(1)$
uniformly on each retained history.

The pair $(Y,3^{g_n}Y+R')$ has the law of the floors
of $(2^v U,2^v3^{g_n}U)$ for one uniform real $U$
on $[1,2)$ up to $O(2^{-v})$ from endpoint cells.
Here $g_n/\sqrt v\to\infty$ and $g_n\le2v^{.6}$.
The separated scales lemma in Part II, as used in
L14401 Section 3, applies with translation zero
to the finite mark in Section 4 and the visit indicator
for $z$, in either row order. Their centered product
has mean $o(1)$ for each fixed $R$. Each floor marginal
differs from uniform on its octave by vanishing error.
Taking $R$ large after the height limit gives probability
$\sigma_y d(z)+o(1)$ for strict and ordinary visits from
the two fresh starts. Here $d(z)>0$ is the visitor density
of [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
The approximation of the strict mark uses only its
fresh marginal. The limits are uniform over retained
histories by the displayed scale bounds.

On a fresh marginal at log height $h=v$ or
$v+\theta g_n$, visitors to its fixed target $a$ have
time $t'=h/\gamma+O_{\Pr}(\sqrt h)$ by the summed error
and bounded periodic profile of L14158, subtracting
initial segments. The correction $D_a$ lies in a fixed
compact subset of $(0,1]$ there. Thus
$t'-\theta J_{t'}=h+O_a(1)$ gives
$M_{t'}=O_{\Pr}(\sqrt h)$. Both marginal statements
bound the absolute exceptional probability on joint
visits without assuming independence of the clocks.

In particular $n+t'\le B/\gamma+B^{.85}$ off probability
$o(1)$ on visits since $h=B-\gamma n+O(B^{.54})$.
The fresh starts cannot hit the fixed targets through
$r_0=o(v)$, and strictness from the fresh first start
implies strictness from the delayed site. The prefix
contribution to the clock difference at $n$ has absolute
value at most $2(g_n+1)$. The remaining clocks are
$o_{\Pr}(\sqrt B)$, so choosing $C>2C_1+2$ suffices.
The conditional cost of these restrictions tends to zero.
Consequently the delayed test has probability bounded
below by a fixed positive number on each retained history.

Averaging and paying the cutoff and (5) errors gives
$\gg_{y,z} X/\sqrt N$ admissible starts on this ray.
By (1) their indices satisfy $|K|\le 2+C\sqrt B$.
A single index therefore covers $\gg_{y,z} X/N$
distinct first entries. The first list has at most $X$
entries. This proves the lower bound.

## 6. The terminal one

If $y$ reaches one, a visitor $x$ first reaches one
at time $t_y(x)+t_1(y)$, since the orbit of one
contains no other odd site. For large $N$ the added
time fits the second deadline for every first entry.
Taking $w=x$ gives $K=-M_1(y)$ by clock addition.
If $y$ misses one, the visitor sets are disjoint,
so the upper bound tends to zero for this fixed $y$.
Finally every positive integer reaches an odd integer,
and a single odd departure takes a multiple of three
to a site prime to three. Removing subsequent factors
of two preserves this property.
