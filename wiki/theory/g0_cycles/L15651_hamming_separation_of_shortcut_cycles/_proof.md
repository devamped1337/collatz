---
name: theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/_proof
desc: |
  Compare the information in synchronized odd departures with
  that needed to recover a difference of lifted sites. For the
  half-turn compare multiplicities of signed sums of marks.
tags: []
sources: []
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/_proof

***

We prove [L15651](_index.md). The proof uses
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]]
for the height and phase spacing. The all-lag statements
also use the [[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|strip bound]]
and the [[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_index|signed record bound]].
Unless indicated otherwise logs are binary. Write $\theta=\log 3$, $\omega=A/K$.
Suppose along a sequence with $K\to\infty$ and $X\le9m$
there is a nonzero lag $c\bmod A$ with Hamming distance
$o(A)$. We first show that only a half-turn can occur
infinitely often. We then use the tighter spread assumptions
to exclude that case.

## 1. An ordered sequence of dyadic multiples

List the odd departures $x_i$ in time order from $x_0=m$,
with shortcut dates $E_0=0$ and $E_{i+K}=E_i+A$ for all
integers $i$. Thus
$$
  2^{e_i}x_{i+1}=3x_i+1,\qquad e_i=E_{i+1}-E_i\ge1 .
$$
The $K$ odd sites in a lap are distinct by least period.
In particular $m\to\infty$ and $e_i=O(1)$ by the spread.
Multiplication gives
$$
 0<A\ln2-K\ln3=\sum_{i=0}^{K-1}\ln(1+1/(3x_i))
 \le K/(3m).
$$
Use [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
with $A,K$ to obtain $m\ll K^{98/19}$. We have
$0<\omega-\theta\ll1/m$ and $A\asymp K$.

We also need $K=o(m)$. Every shortcut site lies between
$m$ and $14m$ since an odd step is followed by halvings
until the next odd site. In $l=\lfloor\log m\rfloor$
shortcut steps the same log sum gives $l/\theta+O(1)$
odd departures by the bounded ratio of endpoints. A parity
word of length $l$ fixes its starting integer modulo $2^l$.
Indeed the difference of two starts with this word is
multiplied by $3^k/2^l$ for the same number $k$ of odd
steps. Each residue accounts for $O(1)$ sites. With
$p=1/\theta$ the number of possible words is at most
$2^{l H_2(p)+o(l)}$ by $\binom lk p^k(1-p)^{l-k}\le1$.
Binary entropy satisfies $H_2(p)<1$. This proves $K=o(m)$.

Sort all $2^b x_i$ for $b\in\mathbb Z$ and $0\le i<K$
as $Y_j$, $j\in\mathbb Z$, putting $Y_0=8m$. Denote the
corresponding factor $2^b$ by $H_j$ and call it the mark.
These representations are unique. Doubling translates
ranks by $K$. The bijection $Y_j\mapsto 3Y_j+H_j$
advances the odd part one departure and multiplies the
mark by $2^{e_i}$.

This bijection is increasing. Given $Y_i<Y_j$ only
$H_i>H_j$ needs checking. The ratio $H_i/H_j<9$ is then
$2,4$ or $8$. The gap is a positive integer multiple of
$H_j$, so ratios through four suffice by injectivity.
At eight a reversal would require a gap below
$7H_j/3$ that is an odd multiple of $H_j$, hence odd
sites $u,8u+1$. The next two odd sites from $8u+1$ are
$6u+1$ and
$9u+2$, both odd, contradicting $X\le9m$.

An increasing bijection of integer ranks is a translation.
Its $K$th power doubles $A$ times. Consequently
$$
 Y_{j+A}=3Y_j+H_j,\qquad Y_{j+K}=2Y_j,\qquad (A,K)=1.
$$
Coprimality follows because the odd sites form one orbit.
Write $j_i=iA\bmod K$ in $[0,K)$ and put
$f_i=(j_i+A-j_{i+1})/K$. Then
$$
 H_{j_i}=8\cdot 2^{E_i-\lfloor i\omega\rfloor},\qquad
 \log(Y_j/(8m))=j/K+O(K/m).                                  \tag{1}
$$
The first formula follows by lifting the orbit from $8m$.
For the second, each step by $A$ adds $\theta+O(1/m)$
to the logarithm instead of $\omega=\theta+O(1/m)$.
At most $K$ steps and a power of two reach any rank.
Fundamental ranks $0\le j<K$ have integral marks since
$8m\le Y_j<16m$ and $X\le9m$.

## 2. Matching odd dates

A match of odd date $E_i$ at shortcut lag $c$ means
$E_{i+r}=E_i+c$ for an integer $r$. For any $r$, (1) gives
$$
 h_r=rA-cK,\qquad H_{j_i+h_r}=2^{E_{i+r}-E_i-c}H_{j_i}.        \tag{2}
$$
Thus a match gives equal marks on the unwrapped ranks.
Fix a bounded number of translates, including the source,
each at Hamming distance $o(A)$ from the source. The parities
agree in all but $o(K)$ columns. On consecutive agreeing
columns the odd departures therefore occur simultaneously,
with the same gaps. This divides the odd dates, apart from
$o(K)$ exceptions, into runs with $o(K)$ breaks. All
offsets $h_r$ from the source and the order of the members
are constant on a run. They are $O(K)$ by (1) and the
spread, leaving a bounded number of choices per translate
since successive offsets differ by $A$.

For a given lag fix a recording offset $h=h_{r_*}$ with
$0<|h|<K$. We call the matches with offset $h$ pivot
matches. Write
$$
 F_i=Y_{j_i+h}-Y_{j_i},\qquad G_i=H_{j_i+h}-H_{j_i}.
$$
These are bounded by $O(m)$ and $O(1)$ respectively,
$2F_i,2G_i$ are integral and $F_i\ne0$. The recurrence is
$$
 2^{f_i}F_{i+1}=3F_i+G_i .                                  \tag{3}
$$
At a pivot $G_i=0$. On a run with offset $h+zA$, $z\ne0$
bounded, a match at $i-z$ gives
$H_{j_{i-z}}=H_{j_{i-z}+h+zA}$. The latter rank differs
from $j_i+h$ by a multiple of $K$, so
$$
 H_{j_i+h}=2^{(j_i-j_{i-z}-zA)/K} H_{j_{i-z}}.                \tag{4}
$$
Thus on a nonpivot run it suffices to give the source marks
to obtain $G_i$, up to $O(1)$ dates per end. At exceptional
or end dates we can give the bounded forcing $2G_i$ directly.

For a window of $n$ successive odd departures write
$Q_i=\sum_{k=0}^{i-1} f_k$ with indices relative to the
window start. Iterating (3) gives
$$
 2^{Q_n}F_n=3^n F_0+\sum_{i=0}^{n-1} W_i G_i,\qquad
 W_i=3^{n-1-i}2^{Q_i}.                                      \tag{5}
$$
The clocks and forcing determine $2F_n\bmod 3^n$.
Thus if the possible terminal values of $2F_n$ lie in an
interval shorter than $3^n$, they determine $F_n$ exactly
and then $F_0$. The same argument applies to $Y_{j_i}$
with forcing $H_{j_i}$.

## 3. The cost of the marks on a run

Pass to subsequences so that all finitely many normalized
offset choices in use have limits. For a configuration let
$w$ be the limiting span of its ranks divided by $K$.
Their odd sites have extreme ratio $2^{w+o(1)}$ by (1)
and equality of marks. With
$$
 f=\log 9-1-w=2\theta-1-w
$$
the smallest odd member is at most $m2^{1+f+o(1)}$.
We may use a smaller cap instead of 9 when available.

Reduce the rank of this member modulo $K$ to $k$ and set
$u=k/K$. Its reduced mark $B=H_k/2$ determines all the
unwrapped marks by the known powers of two. From (1),
$$
 1+u-f-o(1)\le \log B\le2+u+o(1).
$$
The phase advances by $\omega\bmod1$ and its clock is
$\lfloor u+\omega\rfloor$. If the clock is $a$, the next
reduced mark satisfies $B_{\rm next}\ge2^{1-a}B$ by
$e_i\ge1$. This uses the odd gap of the smallest member,
which stays the same member of the list along the run.

In any run with length tending to infinity, visits to any
interval of phases have relative frequency its length
plus $o(1)$, uniformly in the start and interval. Indeed
$\theta$ is irrational by unique factorization. Pigeonholing
multiples modulo one gives arbitrarily large reduced
denominators $b$ with $|\theta-a/b|\le b^{-2}$ for some $a$.
Fix such a $b$. For large $K$, any $b$ successive phases
are within $2/b$ of a translated grid of mesh $1/b$ in
some order. Count full blocks, then let $b$ grow. Thus
a negative $f$ forces bounded run length, since an integer
$\log B$ is impossible on a fixed open interval of phases.
All such runs together cost $o(K)$ exceptional dates.

Let $r=2-\theta$, $s=2\theta-3$. We bound the logarithm of
the possible mark lists per date, given the initial phase
interval and configuration. For $0\le f\le1$ only $2,4$
are possible and two requires $u\le f$, apart from a
vanishing fraction of phases near boundaries. Thus the
rate is at most $f$. A clock one starts at $u<r$ up to
$o(1)$ errors and pairs disjointly with the next clock two.
For $u<f-(\theta-1)$ both marks would be free in that
count, but $(4,2)$ is forbidden. This saves $r$ bits per
such pair. We have the upper rate
$$
 C(f)=f-r(f-\theta+1)_+\qquad(0\le f\le1).
$$

For $1<f<1+r$ put $d=f-1$. Now one is also allowed at
$u\le d$, always a clock one up to boundary errors. The
ordinary pairs $(2,2),(2,4),(4,4)$ and the unpaired twos
cost $r\theta+s$ bits per date. At an exceptional pair add
$(1,2),(1,4)$. If $u<\min(d,s)$, the predecessor has phase
$u+r\in[r,\theta-1)$ and is an unpaired clock two. These
triples are disjoint. A four at that predecessor forbids a
one, leaving eight triples, at extra cost $3-(1+\theta)=r$.
At the remaining exceptional pairs use all five choices.
The resulting upper rate is
$$
 C(f)=r\theta+s+r\min(d,s)+(d-s)_+\log(5/3).                  \tag{6}
$$

For clarity, a rate bound here counts bits in a description
of a uniformly chosen window start. For a window of $n$
dates a partition of its starting phase into $O(n)$ cells
determines the clocks, the powers in (4), the reductions to
fundamental ranks and all classifications just used. Indeed
at each date only boundedly many offsets occur and each
condition cuts the circle at boundedly many points. Widen
the boundary intervals by uniform $o(1)$ errors from (1)
and the limiting offsets, and give their marks literally.
For a fixed configuration the clocks and reductions are
exact on each cell, including endpoint conventions.

When the expected number of exceptional dates and breaks is
$o(n)$, their masks cost $o(n)$ bits in entropy, by summing
binary entropies and using concavity. The bounded choices per
run and bounded end losses cost $o(n)$ more. For each fixed
large threshold the runs below that length have expected
total length $o(n)$. On the rest the rates above hold up to
arbitrarily small errors by the grid argument. Conditional
on the masks, cells and choices, one can index the possible
lists with log count at most the sum of those costs. The
entropy of the total description is therefore at most the
expected sum of the applicable rates over dates plus $o(n)$.
For (3) only nonpivot dates need a rate. For the single-label
recurrence all dates do. The entropy facts used here follow
from the chain rule and the bound by log support size.

## 4. A lower rate for a fixed recording offset

Here $h$ may vary with the cycle but stays fixed over a lap.
Take $\nu=.192$. We show that the rate for the description
in (3), averaged over the lap with zero cost at pivot dates,
must be at least $\nu\theta+o(1)$. We use this only in the
cases where Section 3 applies at every nonpivot configuration
that occurs on long runs.

Put $\lambda=2^{1/K}$ and $V_i=\lambda^{-j_i} F_i$. Then
$$
 V_{i+1}=3\cdot2^{-\omega}V_i
     +\lambda^{-j_i}2^{-\omega}G_i,\qquad V_{i+1}-V_i=O(1).    \tag{7}
$$
Indeed $3\cdot 2^{-\omega}=1-O(1/m)<1$. For any fixed
$T_0$ only $o(K)$ dates have $|V_i|\le T_0$. On a pivot
run the first such date has bounded nonzero integer $2F_i$.
Its remaining pivot length is bounded, since (3) implies
divisibility by $2$ to at least that power. On a nonpivot
run (2) gives $H_{j_i+h+zA}=H_{j_i}$. Shifting a rank by
$A$ increases the mark by a factor of at least two. Thus
$G_i$ has fixed nonzero sign bounded away from zero in
absolute value. After multiplying (7) by that sign the
added term is at least a fixed positive constant. Inside
$[-T_0,T_0]$ the adjusted value increases by at least half
that constant, and above $T_0$ it remains above by
monotonicity of the affine update. There are $O_{T_0}(1)$
visits per run and $o(K)$ runs.

Let $T_0$ now grow sufficiently slowly to retain this
exceptional count. Tile the lap successively, skipping
an uncovered start with $T=|V_i|\le T_0$ and otherwise
taking $R=\lfloor T^\nu\rfloor$ dates. An incomplete final
block loses $o(K)$ dates since $T\ll m\ll K^{98/19}$
and $\nu<6/31$. In each complete block,
$$
 F_{i+l}=\lambda^{j_{i+l}}V_i+O(R),\qquad 0\le l\le R.
$$
These values are distinct. For $1\le a\le R$ use
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(b)]]
at denominator $a$ to get
$$
 \|a\omega\|_{\mathbb R/\mathbb Z}
 \ge \|a\theta\|_{\mathbb R/\mathbb Z}-O(R/m)
 \gg R^{-25/6}.
$$
Here $R^{31/6}=o(T)$ and $T=O(m)$. Thus the displayed
main terms differ by $\gg TR^{-25/6}$, whose ratio to
$R$ tends to infinity.

Discard blocks whose exceptional and break counts exceed
a slowly vanishing fraction of their length. Their total
length is $o(K)$ since the total count is $o(K)$. In each
remaining block take $n=\lceil\log_3(128T)\rceil$ and
choose a window start uniformly among the $R-n+1$ possible
starts. All $|F_{i+l}|\le3T$ for large $T$. Formula (5)
recovers the initial gap and hence the start within this
block. The description needs entropy at least
$\log(R-n+1)=(\nu\theta+o(1))n$. Its expected number
of breaks and exceptional dates is $o(n)$ since each date
enters at most $n$ windows. The same counting bounds the
expected total rate by $n$ times the block average plus
$o(n)$. All errors are uniform since $T_0\to\infty$,
$n=o(R)$ and the discarded fraction tends to zero. Weight
the block averages by their lengths to get the lower
rate $\nu\theta+o(1)$ over the lap.

## 5. Orders larger than two

Write $q$ for the order of the shortcut lag modulo $A$.
The distance at any multiple is at most the absolute
multiplier times the original distance by the triangle
inequality. Pass to a subsequence of diverging or fixed
order.

**Diverging order.** Choose an integer $N\to\infty$ with
$N^2<q$ and $N$ times the original distance fraction
tending to zero. Among the first $N+1$ multiples of
$-cK\bmod A$, starting at zero, two are within $A/N$ on
the circle. Replace $c$ by their multiplier difference
times $c$. The new order still diverges and the new
distance is $o(A)$. By coprimality there is now a nonzero
recording offset $h=r_*A-cK=o(K)$.

Take the 32 translates at lags $lc$, $0\le l<32$. The
unwrapped offsets on a synchronized run are $lh+z_lA$
with bounded $z_l$. A span of at least two among the $z_l$
implies $w\ge2\theta$ in the limit, hence negative $f$.
Outside $o(K)$ dates there are at most two consecutive
levels. For $l<j$ the lag $(j-l)c$ between these members
has recording offset $(j-l)h$. A nonpivot match means
$z_j\ne z_l$. There are at most $16^2$ such pairs per date.
For each pair, translating the reference dates by $lc$
is injective and misses only $o(K)$ odd dates. Averaging
over $\binom{32}2$ pairs gives a nonidentity lag with
nonpivot fraction at most $16/31+o(1)$. Use that lag
with its recording offset. Each nonpivot run has limiting
span at least $\theta$, hence cost at most $C(\theta-1)
=\theta-1$. This contradicts Section 4 since
$$
 (16/31)(\theta-1)<.192\theta .
$$

**Fixed order $q\ge3$.** Choose a bounded multiple of the
lag with $-cK\equiv A/q\bmod A$, possible by coprimality,
and take $h=A/q$. Consider all $q$ translates. Starting at
the least rank in each synchronized orbit, take shortcut
translation order. The rank offsets are
$A(k/q+z_k)$ for $0\le k<q$ with $z_0=0$ and
$z_k\in\{0,1\}$, since any larger level at positive index
would exceed the limiting span bound $2\theta$.
The same span and smallest member govern the rates at
each member. Counting whole orbits accounts for every
date outside $o(K)$ exceptions. Indeed the set of dates
where all translates are odd is invariant under the lag,
and a bounded multiple of the exceptional count covers
orbits meeting discarded dates.

If all $z_k=0$, only the return is nonpivot. The width is
$f=\theta-1+\theta/q$. For $q\ge4$ it is below one and
the average cost is at most $1/4$. For $q=3$ (6) gives
$C(4\theta/3-1)/3<.292$. If some level is one, let $k_*$
be its last index and set $x=k_*/q$. Then $f=\theta-1-\theta x$.
At most $k_*+2$ steps including the return are nonpivot.
As $k_*\ge1$ the average cost is at most
$$
 3x(\theta-1-\theta x)_+
 \le\frac{3(\theta-1)^2}{4\theta}<.163 .
$$
Thus the costs are below $.304<.192\theta$, contradicting
Section 4. This proves the nonhalf assertion.

## 6. The half-turn needs a large minimum

Here $A$ is even, $K$ is odd and $c=h=A/2$. The possible
matched offsets are odd multiples of $h$. Separation
$3h$ has limiting $f=\theta/2-1<0$, and larger ones
are impossible. Thus apart from $o(K)$ dates there are
just offsets $h,-h$, with equal counts up to $o(K)$
by the involution. Their common cost is at most
$$
 C_9=C(3\theta/2-1)<1.05121 .
$$
Pass to a subsequence with $\log_K m\to\beta$.
We have $1\le\beta\le98/19$. Use a uniform start on the
whole lap and $n=\lceil\log_3(512m)\rceil$. The expected
number of breaks and exceptional dates is $o(n)$. First
encode the source marks at all dates. The single-label
recurrence recovers the terminal $Y_{j_n}\in[8m,16m)$
and thus the start since all ranks are distinct on the lap.
The rate needed is $\theta/\beta+o(1)$ bits per date.

Next use the signed description of (5), which uses the
rate only at nonpivot dates. By (1) the gap at rank $j$ is
$$
 F(j)=Y_{j+h}-Y_j=M2^{j/K}+O(K),\qquad
 M=8m(2^{h/K}-1)\asymp m,\qquad 0\le j<K.                    \tag{8}
$$
All gaps lie in $(0,32m)$, so (5) recovers the initial
gap. Its multiplicity is $O(1+K^2/m)$ by the derivative
of the main term. Thus the description needs at least
$\log K-\log(O(1+K^2/m))$ bits. These two comparisons give
$$
 \theta/\beta\le C_9,\qquad
 \theta\min(1,\beta-1)/\beta\le C_9/2 .
$$
If $\beta\le2$ the second left side is at least
$\theta-C_9>C_9/2$. Hence $\beta\ge2\theta/C_9>3.015$.
This applies to every subsequential limit.

## 7. Scalar letters for the half-turn

For the all-lag conclusions take $S_0=8.16$ if
$\beta\le5.12$ and $S_0=8.08$ otherwise. The hypotheses
give $X/m\le S_0+o(1)$ in the applicable case. Keep the
windows of Section 6. We can retain $K^{1-o(1)}$ starts
with $o(n)$ breaks and exceptions and at most $n/2+o(n)$
nonpivot dates. Indeed the first condition holds outside
$o(K)$ windows by averaging. For each fixed $\eta>0$ a
positive fraction has at most $(1/2+\eta)n$ nonpivot dates
by the mean $n/2+o(n)$. Let $\eta$ tend to zero sufficiently
slowly. The number retained can still be taken at least
$K^{1-o(1)}$.

Fix one common choice of the masks, run offsets and phase
cell. Also restrict the initial ranks to one interval
of length at most $K/\ln K$. These choices cost $o(n)$
bits in log count, since a mask of weight $o(n)$ has
$2^{o(n)}$ possibilities and there are $O(\log K)$ rank
intervals. We may fix literal marks and forcings at
$o(n)$ additional positions, as specified below. Taking
a largest class still leaves $N=K^{1-o(1)}$ windows
since $n\asymp\log K$.

On a nonpivot run $H_{j_i-h}=H_{j_i}$. Put $H_i^*=H_{j_i}$.
Because $2h=A$, at a step followed by another date of this
run we have $H_{j_i+h}=2^{f_i}H_{i+1}^*$. In the sum of
(5) each interior $H_i^*$ therefore has coefficient
$$
 W_{i-1}2^{f_{i-1}}-W_i=2W_i .
$$
Fix the first and last source marks and the last target
mark of each run. Give the forcing at exceptional dates.
This suffices for the boundary terms, and pivot terms
vanish. Write $j_i-h=k_i+z_iK$ with $0\le k_i<K$,
and take $B_i=H_{k_i}/2$. We have $H_i^*=2^{1+z_i} B_i$.
Let $f'_i=(k_i+A-k_{i+1})/K$ be the smaller member's clock.
Then $z_{i+1}-z_i=f'_i-f_i$. The coefficient $2^{2+z_i}W_i$
of $B_i$ has ratio to its predecessor $2^{f'_{i-1}}/3$.
All coefficients are fixed by the phase cell.

In Section 3 the width is now $1+d$ for
$d=\log(S_0/4)-\theta/2$, with $s<d<2s<r$.
A clock one pairs with its successor. In the limiting
phase description, exceptional pairs start in $[0,d)$.
A start at $u\in[0,s)$ has an unpaired predecessor
of phase $u+r\in[r,\theta-1)$. These predecessors
exhaust the unpaired twos. If also $u<d-s$, the next
pair at phase $u+s$ is exceptional. Conversely each
exceptional pair with phase in $[s,d)$ occurs this way.
Thus group the predecessor with its pair and, when
indicated, the second pair. This partitions the dates
into ordinary pairs, triples and blocks of five. At run
ends and near each shifted phase boundary fix all letters
of any affected block literally. This costs $o(n)$ bits
by the uniform grid count and the $o(n)$ breaks. One may
equivalently use the exact clock boundaries
$2-\omega,\,2\omega-3$ in this partition, widening $d$
by $o(1)$ to account for the label error and the cap.

The pair marks are $(2,2),(2,4),(4,4)$. The longer blocks
start at two or four. Append one or two pairs $(b,c)$ with
$b\in\{1,2,4\}$, $c\in\{2,4\}$, $b\le c$ and previous
mark at most $2b$. These conditions follow from positivity
of the odd gaps. Inside these blocks the clock sequences
between entries are $(1)$, $(2,1)$ and $(2,1,2,1)$.
Consequently the sum in (5) is a fixed constant plus a
fixed linear combination of integer letters, each the dot
product of its marks with the corresponding weights below.

| Length | Weights | Alphabet size $q$ | Blocks per nonpivot date $u_q$ |
| ---: | --- | ---: | ---: |
| 2 | $(3,2)$ | 3 | $r-d$ |
| 3 | $(9,12,8)$ | 8 | $2s-d$ |
| 5 | $(81,108,72,96,64)$ | 30 | $d-s$ |

The last column follows by counting the start intervals.
In particular there are at most $u_q n/2+o(n)$ letters
of each kind. Pad with fixed dummy letters if necessary
to achieve lengths $u_q n/2+o(n)$.

## 8. A contradiction for each height range

The signed record of an ordered pair of words consists of
the coordinate differences of the integer letters. This
record determines the difference of the weighted sums in
(5). Subtract (5) for the two windows. The clocks agree,
and $3^n\ge512m$ exceeds the diameter of possible differences
of terminal gaps, which are integral because $h>0$.
Thus the signed record determines the terminal gap difference
by congruence and the initial gap difference by substitution.
In particular a zero record implies equal initial gaps.
By (8) the gaps are strictly increasing in fundamental rank
since $\beta>3$. All $N$ words are therefore distinct, and
a nonzero record forces one fixed nonzero initial difference.

Take $t=n/2$. Then $\log N=(2\theta/\beta)t+o(t)$.
Apply [[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_index|L15650]]
to get a lower bound for the largest nonzero signed record
multiplicity $\mu$. On the other hand apply
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|L15649]]
to (8) on the selected rank interval. Translate its
left endpoint to zero, absorbing a bounded positive factor
into $M$. Each representation of the record gives a
different ordered pair of ranks. Since $\log N\sim\log K$,
the two bounds compare as follows.

| $S_0$ | $\beta$ interval | $\liminf\log_N\mu>$ | $\limsup\log_N\mu\le$ |
| ---: | ---: | ---: | ---: |
| 8.16 | $[3.015,4.2]$ | .669039 | $2/3$ |
| 8.16 | $[4.2,4.8]$ | .396647 | .380 |
| 8.16 | $[4.8,5]$ | .304166 | .298 |
| 8.16 | $[5,5.05]$ | .280929 | .270 |
| 8.16 | $[5.05,5.08]$ | .266965 | .260 |
| 8.16 | $[5.08,5.10]$ | .257639 | .255 |
| 8.16 | $[5.10,5.11]$ | .252983 | .250 |
| 8.16 | $[5.11,5.12]$ | .248307 | .247 |
| 8.08 | $[5.12,5.14]$ | .253277 | .247 |
| 8.08 | $[5.14,5.15]$ | .248666 | .247 |
| 8.08 | $[5.15,98/19]$ | .245027 | .244 |

At a shared endpoint take any row for which the cap holds.
Every row is contradictory. This excludes the half-turn
under the stated caps. If the minimum normalized distance
had liminf zero, one could select a minimizing lag at each
period on a subsequence tending to zero and apply the proof.
This gives the claimed uniformity over lags.
