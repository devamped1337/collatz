---
name: theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_proof
desc: |
  Two successive partitions control arbitrary changes of
  frequency inside a word. Parity counts on a short prefix
  suffice in the first range. Four-point counts on several
  windows give two further ranges.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_proof

***

For [[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_index|L15432]] use
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|the largest-mass estimate of L14301]]
at a fixed bound on the odd count in each entry. We use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
only for ranges 2 and 3, in the
[four-point estimate](four_point.md). Range 3 also uses
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|the order-six inequality of L14098]]
with the planes of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]].

## 1. Notation and numerical choices

All logs are binary except $\ln$. Write $\theta=\log 3$,
$r=1/\theta$ and
$$
 \begin{aligned}
 z(v)&=1-\theta v,& I(v)&=1-H_2(v),\\
 L_p(v)&=v\log(2p)+(1-v)\log(2(1-p)),&
 m(v)&=\min(I(v),z(v)),\\
 C_p(v)&=L_p(v)-m(v),& f(v)&=H_2(v)-\theta v .
 \end{aligned}
$$
Here $H_2$ is binary entropy. The tangent to $I$ at $p$
is $L_p$. Use one row of the table.

| Range | $P$ | $\rho$ | $t$ | $\nu$ |
| --- | --- | --- | --- | --- |
| 1 | $0.50616$ | $0.539$ | $0.523$ | $2.1549$ |
| 2 | $0.509712$ | $0.5427$ | $0.52913$ | $0.7902$ |
| 3 | $0.51111$ | $0.543$ | $0.53077097$ | $1.13037$ |

Put $\sigma=z(\rho)$, $G=L_P(\rho)$, and $K=G/\sigma$.
In range 1 take $c=1$, $R=I$, and $M=(1+\nu)L_t'$.
In ranges 2 and 3 take $q=7,6$ respectively,
$c=(1+1/q)/3$, and
$$
 \begin{aligned}
 V(w)&=\big((1+w^4)^q+3(2w^2)^q\big)^{1/q},\\
 d_w(v)&=v\log w+(1+2/q-\log V(w))/4,\\
 R(v)&=I(v)/6+(2/3)\max_{w\in\{1,w_1,w_2\}}d_w(v).
 \end{aligned}
$$

In range 2 use $w_1=1.11130$, $w_2=1.33497$, and
$M=(1/6+\nu)L_t'+(2/3)\log w_1$.
In range 3 use $w_1=1.11864$, $w_2=1.52$, $M=0.33844$.
In this range replace $V(1.52)$ by $6.37675795$ in $d_{1.52}$
using the order-six inequality.

The following inequalities suffice, with $\Delta=2\cdot10^{-7}$.
$$
 \begin{aligned}
 0<G&<\sigma/2,\qquad 2\sigma<c,\qquad
                M>\nu L_P',\\
 R(v)+\nu m(v)&\ge c K+\nu G+M(v-\rho)+\Delta
                                      &&(0\le v\le r),\\
 I(r)&\ge K+\nu G+M(r-\rho)+\Delta.
 \end{aligned}                                                \tag{1}
$$
For the two branches of the minimum use $I(v)\ge L_x(v)$
throughout the left side, with $x=t$ on the $I$ branch and
$x=0.631$ on the $z$ branch. In ranges 2 and 3 use $w_1$
on the $I$ branch and $w_2$ on the $z$ branch.
Check the resulting affine
inequalities at $0,r$ and use $x=0.631$ in the last line.
The [rational checks](evidence/_index.md) bound the slack
before subtracting $\Delta$ below by $6\cdot10^{-6}$ in
range 1, $3\cdot10^{-7}$ in range 2, and $3\cdot10^{-6}$
in range 3. They use
$$
 \ln x=2\sum_{j=0}^{29}\frac{u^{2j+1}}{2j+1}+E,\quad
 u=\frac{x-1}{x+1},\qquad
 |E|\le\frac{2|u|^{61}}{61(1-u^2)}
$$
after reduction by powers of two to $1\le x\le2$.
This follows by integration of the geometric series.

Read inverse bits from a ternary address $Y$, doubling
on zero and applying $(2Y-1)/3$ on one. Each result must
remain ternary integral. Write $k_i$ for the count through
$i$, $a_i=i-\theta k_i$, and $U_i$ for the offset. Then
$$
 U_i=\tfrac13\sum_{j=1}^i e_j2^{-a_j},\qquad
 Y_i=2^{a_i}(Y-U_i).
$$
Here $2^{a_i}$ denotes the rational $2^i3^{-k_i}$.
Admissibility through $n$ is equivalent to
$Y\equiv U_n\bmod3^{k_n}$ by reduction to each prefix.
A common positive integer lift of $Y$ realizes every word
of that count. Each allowed odd inverse of a positive
integer is positive and odd. Its forward shortcut step
recovers the preceding integer. Thus at fixed count and
length the sources are distinct integers, and the offsets
are spaced by at least $2^{-a_n}$.

We prove the following estimate uniformly for
$1/2\le p\le P$ and every $Y$. Sum over words with
$a_i\ge\sigma i$ for all $i\le n$. Give each word weight
$$
             W_p=(3p)^{k_n}(1-p)^{n-k_n}.
$$
Its log is $n(L_p(v)-z(v))$ at frequency $v=k_n/n$.
For any fixed binary pattern of length $l$ let $Z_p$
sum the indicators of its occurrences minus their means
under independent bits of bias $p$, with arbitrary
deterministic coefficients in $[-1,1]$. Use only starts
where the whole pattern fits. For $|u|\le10^{-9}$,
$$
               \sum W_p e^{uZ_p}\le \exp(O_l(u^2 n)+o(n)).
                                                               \tag{2}
$$
The error is uniform in the coefficients and $u$.

## 2. Two partitions

Fix a grid of spacing $b$ with a possible shorter final cell
and prescribe the count in each cell. Work back from the
right endpoint $j$ of the remaining word in inverse order.
Take the last earlier grid point $i$ with $a_i\le a_j$,
remove $(i,j]$, and continue at $i$. Zero qualifies by the
height bound. Call the pieces inner blocks. In each one
$$
        0\le a_j-a_i\le b,\qquad a_s\ge a_i-b\quad(i\le s\le j).
                                                               \tag{3}
$$
Indeed every intermediate grid height exceeds $a_j$, so
the first grid step from $i$ bounds the gain. Each bit
changes height by at most one. Every inner frequency is at
most $r$. In forward order within each inner block, every
prefix has gain at most $2b$ by (3).

Now start again at $n$, using only inner boundaries.
Let $\tau=10^{-8}$. At the current endpoint $j$ remove
a nonempty suffix of whole inner blocks with
$$
                      \sum h(C_p(v)+\tau)\le0
$$
if one exists, where $h,v$ are individual block lengths and
frequencies. Use a fixed choice, and keep the removed blocks
as separate entries. If no such suffix exists, take the last
earlier inner boundary $i$ with
$a_i-\sigma i\le a_j-\sigma j$ and remove $(i,j]$ as a
single outer entry. Again zero qualifies. Continue to zero.
Both partitions use only the grid record and the parameters.

For an outer entry of length $N=j-i$, its gain $A=a_j-a_i$
satisfies
$$
                    \sigma N\le A\le\sigma N+b.               \tag{4}
$$
The upper bound uses that the end of the first inner block
has tilted height at least that at $j$, and (3). Every
relative height inside the entry is at least $-b$, since
inner boundary heights are nondecreasing. For every proper
nonempty forward prefix of whole inner blocks we have
$$
         \bar v>\rho,\qquad
         \overline m\le L_P(\bar v)+\tau.                     \tag{5}
$$
The bars are length averages. The tilted heights at
intervening boundaries strictly exceed the final one,
which gives the first inequality. The suffix test failed
at $p$, and $L_p(\bar v)\le L_P(\bar v)$ because
$p\le P<\rho$. This proves the second.

## 3. Long entries

Assign the factor $2^{h(C_p(v)+\tau)}$ to a separate inner
entry and one to an outer entry. The product over the list
is at most one. Keep only the pattern terms internal to each
entry for now.

At a fixed incoming address use the common integer lift in
Section 1. Sources for an entry of length $N$ and gain $A$
lie in an interval of length at most $N2^{A+b}/3$, by the
offset formula and the lower bound $-b$ on relative heights.
A separate inner entry therefore has at most $1+N2^{2b}/3$
words. Each weighs at most its assigned factor including
the internal twist, since $m\le z$ and $|u|/\ln 2<\tau$.

For an outer entry let $N_0$ count the possible words,
with all prescribed grid counts. Read them forwards from
the integer sources and use the inner blocks as cells.
We show
$$
        \log N_0\le (\sigma-G-\sigma\cdot10^{-7})N+O(N/b)+o_b(N).
                                                               \tag{6}
$$
In range 1 take the first $\lfloor\sigma N\rfloor$
forward steps. The interval of sources meets $O_b(N+1)$
periods of the parity word of this length by (4). In each
period the first parities run bijectively through the words,
by lifting one bit at a time. For each whole cell of length
$h$ the count permits at most $2^{h(1-I(v))}$ choices.
A possible final fragment of length $d$ has frequency at
least $r-2b/(\theta d)$ by (3). Its cost is at most
$(d+1)2^{d(1-I(r))+O(b)}$ by the tangent bound for $I$.

In ranges 2 and 3 apply [the four-point estimate](four_point.md),
using (3), (4), and the forward prefix inequality in (5).
The interval bound above is $2^{\sigma N+o_b(N)}$.
In that estimate charge $c$ per short letter and one per
long letter. In range 1 charge one throughout, calling
whole cells short and any final fragment long. In all
ranges write $D$ for the total charge, $L$ for the actual
length observed. In ranges 2 and 3 take $\epsilon$ arbitrarily
small, then the auxiliary $\delta<\epsilon$ of that estimate.
Thus
$$
 \begin{aligned}
 D&=\sigma N+O(\epsilon N+1),\qquad L\ge D,\\
 \log N_0&\le D-\sum_{\rm short} h R(v)
                 -\sum_{\rm long}h I(r)+O(\epsilon N+N/b)+o(N).
 \end{aligned}                                                \tag{7}
$$
Here $h$ is the observed length in each term. The constants
of $O(\epsilon N+N/b)$ are absolute. Only range 3 needs
$O(N/b)$, since at most $1+N/b$ inner blocks incur a
constant loss each. In range 1
take $\epsilon=0$.

For the averages in (5) replace each observed long cell or
fragment by frequency $r$ and $m(r)=0$. In ranges 2 and 3 a whole
long cell has frequency $r+O(b/h)$, with $m(v)=O(b/h)$.
There are at most $1/\delta$ such cells. For a fragment,
apply (5) to the preceding whole cells and then append this
virtual cell. It has frequency $r>\rho$ and $L_P(r)>0$,
so it respects both inequalities, even if there were no
preceding cells. Thus the new averages satisfy (5) with
$o(1)$ errors and a weak first inequality.

Sum (1). The two savings in (7) together are at least
$$
 KD + L\big(\Delta-\nu\tau
         +(M-\nu L_P')(\bar v-\rho)\big)-o(N)
 \ \ge\ KD+10^{-7} L-o(N).
$$
Here we used affinity of $L_P$ and $G=L_P(\rho)$.
Take the upper limit as $N$ grows before sending $\epsilon$
to zero. This proves (6) uniformly at fixed $b$.
The individual log weight without a twist is at most
$(G-\sigma)N$ since (4) gives $v\le\rho$ and $p\ge1/2$.
The twist adds at most $10^{-9}N/\ln2$, less than
$\sigma\,10^{-7} N$. Take $b$ large enough to absorb
the term $O(N/b)$ in the remaining margin.
Thus a long outer entry has at most subexponential cost,
uniformly in the incoming address.

## 4. Combining entries

For each entry the alphabet consists of all words with its
prescribed grid counts, before imposing the address. Use
$W_p$ times the internal twist as weight. In the estimate
of [[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
replace a bit by $E$ or $EO$. There are no adjacent $O$'s.
Every word in an entry has the same counts, and the total
formal length on each run is at most twice its binary length.
The run has a single required residue of the offset.

In a separate inner entry the larger of the maximum weight
and the sum divided by $3^{hv}$ is at most the assigned
factor. Before the twist the log bounds are $h(L_p(v)-z(v))$
and $h(L_p(v)-I(v))$, using the binomial count. In an outer
entry the maximum is at most one. Dropping the prescribed
counts after division by the power of three bounds the
normalized sum by the moment of the internal twist under
independent bits. It is at most $\exp(C_l u^2 h)$.
Indeed reveal the bits one at a time in the centered sum.
Each conditional expectation increment is centered and has
absolute value at most $l$. Its conditional exponential
moment is bounded by $\cosh(ul)\le\exp(u^2l^2/2)$ by the
chord bound. Multiply these bounds.

Fix the count cap $B$ and $\eta>0$. The cost beyond the product
of the maxima on a run of binary length $d$ is at most
$2^{\eta d+C(B,\eta)}$, enlarging the constant for short
runs. Choose $\lceil1/\eta\rceil$ disjoint bands of integer
lengths $[B,M')$. For each, choose $M'$ after $B$ so
$C(B,\eta)\le\eta M'$ and every entry of length $h\ge M'$
costs at most $2^{\eta h}$ times its assigned factor by
Section 3. Choose the next $B$ larger than this $M'$.

At least one band accounts for at most $\eta n$ letters
in this list. Handle entries at least $M'$ separately.
In each intervening run replace entries in the band by
prescribed individual letters, summing over their patterns
outside the run estimate. For $d'$ replaced letters the
cost relative to the assigned factors is $2^{O(d')}$.
There are at most $2^{d'}$ choices, their twists can be
bounded absolutely, and every assigned factor is at least
$2^{-O(h)}$. Entries below $B$ remain whole. Multiply the
bounds for the at most $1+n/M'$ runs and the separate
long entries by conditioning on the incoming address.
Only the product of assigned factors over the full list
needs to be at most one.

The log cost beyond $O_l(u^2 n)$ is therefore
$O(\eta n)+O_{b,\eta}(1)$ per list. Restore the pattern
starts across entry boundaries at log cost $O_l(n/b+1)$.
There are at most $(b+1)^{\lceil n/b\rceil}$ grid records.
Let $n$ grow, then let $\eta$ decrease to zero and $b$ grow.
This proves (2).

## 5. Counts at the prescribed frequency

Take a compact range of $p=k/n$ in $(0,P]$. At $p\ge1/2$
use (2). Each word with $k$ ones weighs $2^{-nf(p)}$.
Consequently the guarded words at any address number at most
$2^{nf(p)+o(n)}$. For fixed $\eta>0$ those with
$|Z_p|\ge\eta n$ number at most
$2^{nf(p)-c_\eta n}$ for all large $n$, with $c_\eta>0$
also depending on the pattern. Indeed apply (2) at both
signs of a sufficiently small fixed $u$. For $p<1/2$ the
same conclusions follow from the zero-slope estimate in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] and its shifted pattern test.
The count upper bound also holds if $p$ is fixed and the
actual proportion is within $\eta$ of $p$, after adding
$O_p(\eta n)$ to the exponent. This uses the affine formula
for the log weight at bias $p$ and sums over counts.

At a unit the strict lower construction of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|the proof of L15430]] applies.
We have $P<\rho$ and $f(P)>0$, the latter already from
$H_2(P)\ge2(1-P)$ by concavity. That construction gives
$2^{nf(p)+o(n)}$ words, all intermediate addresses units,
last bit one, offset at most any fixed positive bound.
For an ordinary positive target $y$ prime to three it gives
$Y_i>2^{\sigma i}y$ for $i>0$. This implies the guard by
the offset formula. In particular it includes only first
arrivals in forward order, from sources prime to six.
The upper bounds apply to the whole guarded family.
Thus even after restriction to any subfamily of the same
exponential size, the probability of a fixed deviation is
exponentially small under the uniform law. Taking indicators
of intervals as coefficients and summing over $O(n^2)$
intervals gives the simultaneous test on intervals of
length at least any fixed positive fraction of $n$.

## 6. Binary dimensions and finite discrepancies

For $0<u\le P$, the tilted height $a_i-\sigma i$ tends
to infinity on a path of limiting frequency $u$.
Cut at its minimum over all dates including zero.
The suffix is guarded at the new address and still has
frequency tending to $u$. Partition by the finite prefix
and the date from which the suffix frequencies lie within
$\eta$ of $u$. Each part has upper box dimension at most
$f(u)+O_u(\eta)$ by Section 5. Here the distance of words
with common prefix of length $m$ and differing next bit
is $2^{-m}$. Use packing dimension in the equivalent form
of the infimum over countable covers of the supremum of the
upper box dimensions. Let $\eta$ decrease to zero to get
the upper bound on both packing and Hausdorff dimensions.
The lower Hausdorff bound, even under the unit and offset
restrictions, is
[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]].

For a finite list with $|k_i-ui|\le D_n=o(n)$ throughout,
a minimum occurs by time $\theta D_n/(z(u)-\sigma)$ since
the height at zero is zero. Thus the prefix costs $2^{o(n)}$
choices. The suffix of length $n-o(n)$ has frequency
$u+o(1)$. Section 5 proves the same upper exponent uniformly
over addresses. For $u=0$ the binary count bound with
exponent zero follows directly from the binomial bound.

For any $1/2<u<r$ one also obtains a strict improvement
over $z(u)$ in both binary dimensions. Choose
$u<\rho'<r$, $\sigma'=z(\rho')$. Take $p>1/2$ so close
to $1/2$ that
$$
  p<u,\qquad L_p(\rho')<\sigma'I(\rho'),\qquad L_p(u)>0 .
$$
Indeed $L_{1/2}$ vanishes and the derivative in $p$ at
$1/2$ is positive at $u$. Use the positive-slope estimate
of [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] with $\sigma'$ and $p$
on the same cut. The upper dimension bound is
$z(u)-L_p(u)$.

At every address paths with $\limsup k_i/i\ge r$ have
binary Hausdorff dimension zero. For each $\eta>0$ they
have infinitely many record dates of $\eta i-a_i$.
At a record $n$,
$$
            U_n2^{a_n}\le n 2^{\eta n}/3.
$$
By spacing this gives at most $1+n2^{\eta n}/3$ words
at each count. Sum the costs of length-$n$ cylinders to
any power above $\eta$ for all $n$ beyond a growing cutoff.
Then take $\eta$ to zero.

When a true limit $u\ge r$ exists, packing dimension is
zero as well. For fixed $u$ partition by the date from
which $|k_i-ui|\le\eta i$. Then for earlier $i\le n$
past that date,
$$
        a_n-a_i\le z(u)(n-i)+2\theta\eta n\le2\theta\eta n.
$$
Earlier terms from the finite prefix change the bound by
a constant. Now spacing works at every large $n$ with
$2\theta\eta$ in place of $\eta$. Even allowing all such
limits costs only a finite cover at each $\eta$ by rounding
$u$ upwards within $\eta$. At a positive integer address,
$u>r$ would force $2^{-a_i}$ to grow without bound, whereas
$2^{-a_i}\le Y$ by $Y=U_i+2^{-a_i}Y_i$ and $Y_i\ge1$.

## 7. Passing to the real offset

Fix a single root and any subset $S$ of the words with
a common limiting frequency $0\le u<r$. The offset
$\pi=U_\infty$ is finite. Take $0<\eta<z(u)/\theta$ and
again partition by the date beyond which
$|k_i-ui|\le\eta i$. On one part put $s=z(u)-\theta\eta$.
For all sufficiently large $n$ a length-$n$ cylinder has
image diameter $O(2^{-sn})$ by the geometric tail bound.
Conversely a real interval of this length meets images
of at most
$$
                   O\big((n+1)2^{2\theta\eta n}\big)
$$
such cylinders. Extend by the tail and apply the spacing
$2^{-(z(u)+\theta\eta)n}$ separately at each count.

Consequently for any subset $D$ of this part and dimension
$d$ meaning either Hausdorff or upper box,
$$
      s\,d(\pi D)\le d(D)\le s\,d(\pi D)+2\theta\eta .
$$
For the first bound replace binary covers by image covers.
For the second take real intervals at the indicated scales,
rounding lengths up by at most a constant factor. Replace each
by the meeting cylinders. In the Hausdorff sums an exponent
on the cylinders above $s\,d(\pi D)+2\theta\eta$ absorbs the
polynomial factor and leaves an exponent above $d(\pi D)$
on the interval lengths. The same counts at a common scale
give the box inequalities. Apply the box inequalities on each
piece of a countable cover, pulling real covers back by
intersection with the given part for the second bound.
This gives both inequalities for packing dimension. Use
countable stability and take $\eta$ to zero to obtain
$$
                  \dim\pi S=\dim S/z(u)
$$
for Hausdorff and packing dimensions. In particular for
$0<u\le P$ the exact value on the sets in Section 6 is
$f(u)/z(u)$, with or without the stated restrictions.

## 8. A section defined by an upper bound at every date

Fix $0<u\le1/2$ and a ternary unit. The closure of real
offsets of finite words satisfying $k_i\le ui$ throughout
equals the image of all infinite words under this condition.
Zero padding gives inclusion one way, truncation the other,
since the infinite word set is compact and $2^{-a_i}\le
2^{-z(u)i}$ gives uniform convergence.

For an infinite word use the last date $i$ with $a_i\le H$.
Then $H-1<a_i\le H$ and $H-1<i\le H/z(u)$.
The remaining tail is $O_u((H+1)2^{-H})$ by summing
$2^{-H}$ until $H/z(u)$ and then the geometric bound.
For $v=k_i/i\le u$,
$$
 \frac{-\log W_u}{a_i}
   =\frac{-\log(1-u)+v\log((1-u)/(3u))}{z(v)}
   \le \frac{f(u)}{z(u)}.
$$
Indeed the derivative in $v$ has the sign of
$\log((1-u)/(3u))-\theta\log(1-u)$, decreasing to zero
for $0<u\le1/2$ since $\theta u<1$. Use the zero-slope
estimate of [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] at bias $u$
and sum over the possible lengths. At scale $2^{-H}$ the
number of covering intervals is at most
$2^{H f(u)/z(u)+o(H)}$ uniformly in the unit.

For the lower bound fix a large integer $m$ and put
$d=\lceil m/u\rceil$. At every unit
[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives at least $Q=2^{d(f(u)-o(1))}$ length-$d$ blocks with
$m$ ones staying at units, uniformly, as $m\to\infty$.
Start with $d$ zeros and continue indefinitely by uniform
choice from those blocks at the current address. This
respects the condition since the initial allowance $ud$
covers even $m$ immediate ones and each block adds
nonnegative net allowance.

After $j$ blocks each cylinder has mass at most $Q^{-j}$.
Its multiplier is $w=2^{-d}2^{-j(d-\theta m)}$.
Distinct offsets are spaced by at least $w$, while
all tails are $O_{m,u}(w)$ by a geometric sum over blocks.
Thus every interval of length $w$ has mass
$O_{m,u}(Q^{-j})$. Consecutive scales have a fixed ratio,
so every interval of length $t\le1$ has mass
$O_{m,u}(t^{\log Q/(d-\theta m)})$. Summing over covers
gives this exponent as a Hausdorff lower bound and a
uniform lower bound for the covering exponent. Send
$m$ to infinity to conclude. For $1/2<u<r$ the section
contains the one at $1/2$, of dimension one, and is
uniformly bounded by the geometric sum.
