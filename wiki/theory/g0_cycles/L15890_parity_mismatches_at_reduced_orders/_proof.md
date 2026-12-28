---
name: theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_proof
desc: |
  Use a repeating phase clock on the odd departures. Compare
  the cost of recording synchronized sites with the information
  needed to recover gaps on one turn of that clock.
tags: []
sources: []
created: 2026-12-27T02:33:04Z
updated: 2026-12-27T02:33:04Z
---

# theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/_proof

***

We prove [L15890](_index.md) using L14700 for the height
and spacing bounds and L15528 for large-gap multiplicities.
Suppose $H(c)=o(A)$ at a
nonzero lag modulo $A$. We exclude reduced orders tending to
infinity, then each fixed order at least three. At order two
we derive the height restriction. All logs without a base are
binary, $\theta=\log 3$, and $H_2$ denotes binary entropy.
Pass to subsequences to take limits of the finitely many
bounded parameters in each argument.

## 1. Odd departures on a repeating clock

Write $x_i$ for the odd sites in time order from $x_0=m$,
at shortcut dates $E_i$ with $E_0=0$, $E_{i+K}=E_i+A$.
Hence $e_i=E_{i+1}-E_i\ge1$ and $2^{e_i}x_{i+1}=3x_i+1$.
There are $K$ distinct odd sites, so $m\to\infty$ by bounded
spread. Write $g=(A,K)$, $a_0=A/g$, $k=K/g$ and
$\omega=a_0/k$. Multiplying the odd steps gives
$$
 0<a_0\ln2-k\ln3
 =g^{-1}\sum_{i=0}^{K-1}\ln(1+1/(3x_i))\le k/(3m).
$$
Thus $0<\omega-\theta\ll 1/m$. By
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
at $a_0,k$, on its stated inputs, $m\ll k^{98/19}$.
In particular $k\to\infty$.

Every shortcut site lies in $[m,16m]$ eventually. Between
odd sites the maximum is at most $(3X+1)/2$. In any
$l=\lfloor\log m\rfloor$ steps, summing the same logarithmic
corrections and using the bounded ratio of endpoints gives
$l/\theta+O(1)$ odd departures. Two starts with the same
parities for these steps differ by a multiple of $2^l$,
since their difference is multiplied by $3^j/2^l$ with $j$
the number of odd steps. Each word thus accounts for $O(1)$
starts. With $p=1/\theta$, use
$\binom lj p^j(1-p)^{l-j}\le1$ to bound the number of words
by $2^{l H_2(p)+o(l)}$. Since $H_2(p)<1$, we have $K=o(m)$
and can take limits
$$
 1<\rho=\lim\log_K m\le\eta=\lim\log_k m\le98/19.
$$

Let $j_i=i a_0\bmod k$ in $[0,k)$, $u_i=j_i/k$ and
$f_i=\lfloor u_i+\omega\rfloor$. Define a mark $B_i$ and
a label $Y_i$ by
$$
 B_i=8\cdot2^{E_i-\lfloor i\omega\rfloor},\qquad
 Y_i=B_i x_i,\qquad 2^{f_i}Y_{i+1}=3Y_i+B_i.
$$
For $0\le i<K$ the log sum from date zero gives
$\log(Y_i/(8m))=u_i+O(K/m)$. Thus, periodically,
$$
 Y_i=8m2^{u_i}+O(K).                                         \tag{1}
$$
The marks range over a bounded set of powers of two. The
labels are distinct on the lap by their odd parts. Every
$k$ consecutive odd dates have all $k$ phases once, though
a phase occurs $g$ times on the lap. We need no ordering
of the labels by phase on the lap.

## 2. Gaps and the recording offset

At a matched odd date for lag $c$ write $E_{i+r}=E_i+c$.
For any integer $r$, put $h_r=r a_0-ck$. Multiply
$Y_{i+r},B_{i+r}$ by $2^{\lfloor u_i+h_r/k\rfloor}$ to
obtain the unwrapped label and mark. The latter equals
$2^{E_{i+r}-E_i-c} B_i$, so at a match the marks agree.
Then $h_r/k$ is bounded, by the bounded marks and the
unwrapping formula. Only boundedly many $r$ can occur.

Choose a recording index $r_*$ fixed over the lap with
$h=h_{r_*}=O(k)$ and call its matches pivots. Denote the
associated unwrapped label and mark by $Y'_i,B'_i$. Put
$F_i=Y'_i-Y_i$, $G_i=B'_i-B_i$. The unwrapped
target uses the same clock as the source, since
$$
 \lfloor u_{i+1}+h/k\rfloor-\lfloor u_i+h/k\rfloor
 =f_{i+r_*}-f_i .
$$
Thus
$$
 2^{f_i}F_{i+1}=3F_i+G_i,\qquad
 F_i=8m(2^{h/k}-1)2^{u_i}+O(K).                              \tag{2}
$$
The approximation follows from (1). A common bounded
power of two clears all denominators. Also $F_i\ne0$.
Equality of odd parts would give $K\mid r_*$ and then
equality of marks would give $A\mid c$.

At a pivot $G_i=0$. On a run of matches of type $r_*+z$
with $z\ne0$ we have
$$
 B'_i/B_i=2^{E_{i+r_*}-E_{i+r_*+z}},\qquad
 B'_i=2^{(j_i-j_{i-z}-za_0)/k} B_{i-z}.                       \tag{3}
$$
The second identity needs the match at $i-z$ and follows
by comparing the unwrappings there and at $i$, both of
the mark at $i+r_*$. The first gives $G_i$ fixed strict
sign and magnitude bounded below on this run. The second
lets us recover the forcing from the marks by a linear
map determined by the clock, except at boundedly many
dates near run ends.

Over $n$ dates from a given start, renumbering locally,
set $Q_t=\sum_{i<t}f_i$ starting at $i=0$. Then
$$
 2^{Q_n}F_n=3^nF_0+\sum_{i=0}^{n-1}3^{n-1-i}2^{Q_i}G_i.       \tag{4}
$$
After clearing denominators, clocks and forcing determine
the final gap modulo $3^n$. If the possible scaled final
values lie in an interval shorter than $3^n$, this gives
the exact final gap and then the initial one. The same
holds for the difference of two such recurrences with
common clocks, and for the single label with forcing $B_i$.

## 3. The cost on synchronized runs

Take a fixed number of translates including the source,
each at distance $o(A)$ from it. Only $o(K)$ columns
disagree in parity. Cutting at these columns leaves runs
of odd departures with common successive gaps, apart from
$o(K)$ exceptions and breaks. Each translate has constant
odd index offset $r$ on a run and a corresponding constant
offset $h_r$ using its own lag. We call this list of offsets
a configuration. Each translate has boundedly many choices
after subtracting a known reference index. All coordinate
changes between members on the run are thus known once the
configuration and the reductions of phases are specified.

Let $w$ be the limiting span of these offsets divided by
$k$. Choose a member of minimum offset with fixed tie
breaking. Its odd site differs from the smallest by a
factor $1+o(1)$ by (1) and equality of unwrapped marks.
The ratio from it to a maximum-offset site is $2^{w+o(1)}$.
At odd spread cap $S_0$ put
$$
 f=\log S_0-1-w.
$$
Here $S_0=6\sqrt3$, so $f=3\theta/2-w$. The chosen
member has odd site between $m$ and $m2^{1+f+o(1)}$.
At its own phase $u$, its mark divided by two, say $B$,
satisfies
$$
 1+u-f-o(1)\le\log B\le2+u+o(1).
$$
It determines all other marks in the column by the known
powers of two. At its clock $a=\lfloor u+\omega\rfloor$
the next such mark satisfies $B_{\rm next}\ge2^{1-a}B$,
since the next odd departure is at least one step later.

On growing runs phases are uniformly distributed with
$o(1)$ discrepancy for intervals, uniformly in the start.
Indeed pigeonholing multiples of the irrational $\theta$
gives reduced approximations $p/b$ with error at most
$b^{-2}$ and arbitrarily large $b$. Fix one. For large
$K$ every block of $b$ consecutive phases is within $2/b$
of a translated grid of mesh $1/b$ in some order. Count
full blocks and then let $b$ grow. Thus $f<0$ forces bounded
run length, since some open interval admits no integral
$\log B$. These runs have total length $o(K)$. Phase
intervals shrinking to a boundary also cost $o(K)$ dates.

Write $r=2-\theta$, $s=2\theta-3$ in the rate formulas.
We bound the log number of possible mark lists per date,
with errors tending to zero on growing runs.

**Widths from zero to one.** Apart from boundary losses
$B$ is two or four, and two requires $u\le f$. This costs
at most $f$ bits per date. A clock one starts at $u<r$
in the limit and pairs disjointly with its successor, a
clock two. For $u<f-(\theta-1)$ both marks would be free,
but $(4,2)$ is forbidden. The three choices save $r$ bits
per such pair. The cost is at most
$$
 C(f)=f-r(f-\theta+1)_+,\qquad 0\le f\le1.                 \tag{5}
$$

**Widths from one to $1+r$.** For $1<f<1+r$ put $v=f-1$.
Now a one is also possible at $u\le v$, a clock one. The
ordinary pairs $(2,2),(2,4),(4,4)$ and unpaired clock twos
cost $r\theta+s$ per date. At a possible one add $(1,2)$
and $(1,4)$. For $u<\min(v,s)$ the predecessor has phase
$u+r\in[r,\theta-1)$ in the limit, an unpaired clock two.
These triples are disjoint. A four at the predecessor
forbids a one, leaving eight triples, hence extra cost
$3-(1+\theta)=r$. Elsewhere the increase for an exceptional
pair is $\log(5/3)$. This gives
$$
 C(f)=r\theta+s+r\min(v,s)+(v-s)_+\log(5/3).                 \tag{6}
$$
The two bounds agree at one and increase with $f$. Their
nontrivial alphabets have sizes $2,3,5,8$.

**Crude bound for any width here.** Use the original mark
$B_i$ of any member. It belongs to $\{1,2,4,8\}$ outside
boundary errors by (1). One requires
$u_i\le3\theta/2-2+o(1)$, strictly below $r$ eventually.
A clock-one pair has at most $3+3+2+1=9$ choices by
monotonicity, since the second mark cannot be one. Each
remaining single has at most three. The rate is at most
$\theta$.

**Window descriptions.** In a window of $n\to\infty$ odd
dates, partition the initial phase into $O(n)$ cells,
including endpoint conventions. At each date there are
boundedly many possible offsets and cuts for clocks,
unwrapping, mark choices and their groupings. Use exact
clock cuts and allow shrinking neighborhoods for limiting
tests, wide enough to absorb their uniform errors. Record
boundary and end letters literally, along with bounded
forcing values where (3) would need unavailable letters.

For a uniform start with $o(n)$ expected breaks and
exceptions, their masks cost $o(n)$ bits of entropy by
concavity of $H_2$. The phase cell costs $O(\log n)$.
The bounded choices of configuration per run and literal
values per exception cost $o(n)$ more. For any fixed
length cutoff shorter runs have expected total length
$o(n)$. On the rest the rate errors are arbitrarily small
as the cutoff grows. Conditional on these data, the log
support size is at most the sum of the applicable costs
over dates up to $o(n)$ in expectation. This bounds the
description entropy by the chain rule. Recording all
marks pays for every run. For the forcing, pivot runs
are free and each remaining letter gives a vector of
marks. With the other data fixed, the forcing vector
is affine linear in these vectors by (3).

## 4. Three lower bounds on cost

Let $C_0,C_1$ be limiting average upper costs per date
for recording all source marks and for recording the
forcing, respectively, as in Section 3. Use a uniform
start over the lap. For $n=\lceil\log_3(Cm)\rceil$ with
$C$ a sufficiently large constant, (4) recovers the initial
label from all marks and clocks, hence the date by (1)
and distinct odd parts. The entropy is at least $\log K$.
Thus
$$
 \theta/\rho\le C_0.                                        \tag{7}
$$

Set $V_i=2^{-u_i}F_i$. By (2),
$$
 V_{i+1}=\lambda V_i+2^{-\omega-u_i}G_i,\qquad
 \lambda=3\cdot2^{-\omega}=1-O(1/m)<1.                       \tag{8}
$$
In particular $V_{i+1}-V_i=O(1)$.

**A known gap scale.** Suppose $|h|/k$ is bounded below,
or $h\ne0$ and $m/(kK)\to\infty$. Set $M=m|h|/k$ and
$\tau=\lim\log_k M$. In either case $M/K\to\infty$, so
$|F_i|\asymp M$ by (2). On each block of $k$ consecutive
dates take $Z$ equal to $V$ at the first date. Then
$$
 F_i=Z2^{u_i}+O(k),\qquad |Z|\asymp M                       \tag{9}
$$
throughout that block by (8). If $\tau>1$ then
$$
 C_1\ge\theta\min(1,\tau-1)/\tau.                            \tag{10}
$$
Indeed take $n=\lceil\log_3(CM)\rceil$ with $C$ large
enough even for terminal differences in (4). Partition
the lap into blocks of $k$ dates. Condition the uniform
start on its block, allowing the window to cross the end.
The forcing and clocks recover the initial gap. In the
block a given gap occurs $O(1+k^2/M)$ times by (9),
since the main term has derivative of magnitude $\gg M$
in the phase and phases have spacing $1/k$. Thus the
conditional entropy of the description is at least
$\log k-\log(O(1+k^2/M))$. Its average over blocks is
bounded above by the unconditional entropy. Division by
$n$ gives (10). No uniform bound on the exceptional
fraction in each block was used.

**An unknown gap scale.** Even without (9), we have
$$
 C_1\ge\nu\theta,\qquad \nu=.192.                             \tag{11}
$$
We first show $|V_i|\le T_0$ on only $o(K)$ dates for
each fixed $T_0$. On a pivot run the first such date has
a bounded nonzero scaled integer gap. By (2) this integer
is divisible by two to at least the remaining number of
pivot steps. On a nonpivot run, after a fixed sign change
the additive term of (8) is at least a positive constant
by (3). Within $[-T_0,T_0]$ the adjusted value increases
by at least half that constant for large $m$. Above $T_0$
it remains above by monotonicity. Each run thus contributes
$O_{T_0}(1)$ small dates. This proves the assertion since
there are $o(K)$ runs and exceptional dates.

Let $T_0$ grow sufficiently slowly to retain this conclusion.
Tile the lap successively, skipping an uncovered start with
$T=|V_i|\le T_0$ and otherwise taking $R=\lfloor T^\nu\rfloor$
dates. A final incomplete block loses $o(K)$ dates since
$T\ll m\ll k^{98/19}$ and $\nu<6/31$. For $0\le l\le R$,
$$
 F_{i+l}=V_i2^{u_{i+l}}+O(R).
$$
These gaps are distinct for large $T$. Indeed for $1\le b\le R$,
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(b)]]
at denominator $b$ gives
$$
 \|b\omega\|_{\mathbb R/\mathbb Z}
 \ge \|b\theta\|_{\mathbb R/\mathbb Z}-O(R/m)\gg R^{-25/6}
$$
since $R^{31/6}=o(T)$ and $T=O(m)$. Thus distinct main
terms differ by $\gg TR^{-25/6}$, whose ratio to $R$
tends to infinity.

Discard blocks with more than a slowly vanishing fraction
of breaks and exceptions. Their total length is $o(K)$
by the total count. In each retained block use
$n=\lceil\log_3(CT)\rceil$ with $C$ large, since all
terminal gaps have magnitude at most $3T$. For a uniform
start among the $R-n+1$ windows inside the block, (4)
recovers its date within the block. The entropy is at
least $\log(R-n+1)=(\nu\theta+o(1))n$. Each date enters
at most $n$ windows, giving $o(n)$ expected breaks and
exceptions and bounding the expected cost by $n$ times
the block average plus $o(n)$. The errors are uniform
since $T_0\to\infty$ and $n=o(R)$. Weight by the block
lengths to get (11). This last argument needs only the
small-date conclusion, bounded increments, the clock,
and the window descriptions.

## 5. Large gaps force a repeated difference

Suppose (9) holds with $\tau>3$ and a finite list of
alphabet sizes $q$ for the forcing code. We give the
sphere estimate in a form that also allows other costs
and radii. Select windows of the length used in (10)
with total log alphabet size at most $(C_1+\xi)n$.
For fixed $\xi>0$ these have positive lower proportion
by the expectation bound and Markov's inequality. All
but a vanishing fraction of starts have $o(n)$ breaks
and exceptions. Let $\xi$ decrease sufficiently slowly
that a fraction $k^{-o(1)}$ survives both tests.

Some block of $k$ dates retains at least this fraction.
Subdivide its starting phases into $O(\ln k)$ arcs of
length at most $1/\ln k$ without wrapping. Keep one arc
and fix the phase cell, masks, configurations, letter
positions, and literal data. There are $2^{o(n)}$ choices,
by the binomial bound on masks with $o(n)$ marked places.
After passing to limits for each count divided by $n$,
fix the letters of zero limiting proportion too. There
remain $N=k^{1-o(1)}$ starts. Their gaps are strictly
monotone in phase, reversing sign if necessary, by (9)
since $M/k$ dominates $k$. The remaining words are
distinct by (4). Write $n_q=u_q n+o(n)$ for the number
of letters of size $q$, so $\sum_q u_q\log q\le C_1$ and
$$
 R=\lim(\log N)/n=\theta/\tau.
$$

For an ordered pair, record the two letters at each unequal
position and a blank at each equal one. The record determines
the difference of the two forcing vectors by linearity.
Formula (4) then gives the initial gap difference, since
the cleared terminal differences lie in an interval shorter
than $3^n$. Every nonblank record therefore gives a single
nonzero difference. Write $\mu$ for the largest number of
ordered pairs giving any one such record.

Fix $0<x<1/2$ and put
$$
 \begin{aligned}
 B_q(x)&=H_2(x)+x\log(q-1),\qquad
 \ell_q=2x-qx^2/(q-1),\\
 D&=\sum_q u_q(\log q-B_q(x)),\qquad
 E=\sum_q u_q(1+\ell_q)\log q .
 \end{aligned}
$$
Then
$$
 D<R\quad\Longrightarrow\quad
 \mu\ge k^{2-E/R-o(1)}.                                      \tag{12}
$$

To prove this, group letters of each size $q$ into one
block of length $l=n_q$. In this block let
$V_i=\binom li(q-1)^i$, $a=\lfloor lx\rfloor$ and take
as kernel $W_q$ the number of common centers at distance
$a$ from the two words times $q^l/V_a^2$. It depends only
on their distance $i$. Its row mean is one by counting
through the centers, and its diagonal is $q^l/V_a$.
It is a positive semidefinite Gram matrix of sphere
indicators. So is
$$
 (L_q-i)W_q(i),\qquad L_q=2a-qa^2/(l(q-1)).
$$
Indeed encode each word by concatenating the coordinate
unit vectors of its letters. For each center subtract
the vector assigning $1-a/l$ to its letter in each
coordinate and $a/(l(q-1))$ to each other letter.
On its sphere the inner product with that center vector
before subtraction equals the center vector's squared
norm $l-L_q$. The centered inner product is thus
$L_q-i$. Set the vectors to zero off the sphere and
sum their Gram matrices over centers with the same scale.

The tensor product $W$ of the first kernels has constant
row sum $P=\prod_q q^{n_q}$ and is positive semidefinite.
Projecting the code indicator onto constants shows its
quadratic form is at least $N^2$. By the binomial estimate
$\log V_a=l B_q(x)+o(l)$, the diagonal contributes
$N2^{Dn+o(n)}=o(N^2)$. Write $Z_0$ for the off-diagonal
mass. Under the distribution on distinct ordered code
pairs proportional to $W$, each distance $i_q$ has
expectation at most $L_q+o(n)$. Tensor the centered
kernel in this block with the first kernels in the others
and remove its diagonal at cost $o(nN^2)$ to see this.

In a shell of fixed distances $(i_q)$ there are
$V=\prod_q\binom{n_q}{i_q}(q-1)^{i_q}$ partners of each
ambient word. Its common weight is at most $P/V$ by the
row sum. At most $V\prod_q q^{i_q}$ records are possible.
Thus the shell probability is at most
$\mu P\prod_q q^{i_q}/Z_0$. Taking logs and averaging,
the shell entropy is $O(\log n)$ since there are only
polynomially many shells. Hence
$$
 2\log N\le\log Z_0+o(n)
 \le\log\mu+\log P+\sum_q L_q\log q+o(n),
$$
which proves (12).

For $C_1\le.354$ and $q\in\{2,3,5,8\}$ take $x=.05$.
The [rational comparisons](evidence/_index.md) give
$$
 D\le.354\max_q(1-B_q(x)/\log q)<19\theta/98\le R,\qquad
 E\le.354(1+2x)<4R/3.
$$
This forces more than $k^{2/3}$ representations of one
nonzero gap difference. Translate the arc indices by the
least rank $j_0$ in it and multiply the gaps by $k^3/Z$
from (9). The new labels have leading coefficient
$k^3 2^{j_0/k}$ with uniform error $O(k)$, since
$|Z|/k^3\to\infty$. Fill any missing indices through
$k/10$ by model values. Now
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
at $\delta=0$ bounds the multiplicity by $k^{1/2+o(1)}$,
a contradiction.

## 6. Diverging reduced order

Let $d$ be the additive order of $c$ modulo $a_0$. Suppose
$d\to\infty$. Take $L\to\infty$ so slowly that $L^2<d$
and $LH(c)/A\to0$. The first $L+1$ multiples of $-ck$
modulo $a_0$, starting with zero, are distinct since
$(k,a_0)=1$. Two are within $a_0/L$ on the circle.
Replace $c$ by their multiplier difference times $c$.
Its order still diverges and its distance is $o(A)$ by
the triangle inequality. There is now a recording offset
$h$ with $0<|h|=o(k)$.

Synchronize $N=1000$ translates at lags $lc$, $0\le l<N$.
On a run their offsets have the form $lh+z_l a_0$ for
bounded integers $z_l$. A span of two or more among the
$z_l$ gives limiting $w\ge2\theta$ and negative width.
Thus except at $o(K)$ dates there are at most two adjacent
levels. Let $t$ be the limiting fraction with both levels.
Their cost is at most
$$
 C=C(\theta/2)<.707.
$$
A configuration with two levels has at most $N^2/4$ pairs
on different levels. Each fixed translation of the reference
odd dates is injective and misses only $o(K)$ odd dates.
Averaging over $\binom N2$ pairs therefore gives a pair
$l<j$ with limiting nonpivot fraction
$$
 p\le Nt/(2(N-1))
$$
at lag $(j-l)c$ and recording offset $(j-l)h$. This
offset is still nonzero and $o(k)$. The translated runs
remain runs up to $o(K)$ breaks since common odd gaps
are preserved. The original configuration can be used
from this new reference by subtracting its offset.

Nonpivot matches cost at most $C$ each at the rate scale,
so (11) implies $pC\ge.192\theta$. Charging the whole
configuration even on pivots, (7) gives
$$
 \theta/\rho\le C_0=tC+(1-t)\theta<.831,\qquad \rho>1.90 .
$$
Indeed $t\ge(1998/1000)(.192\theta)/C$.

If $\eta\le2.3$, change the recording offset to the more
frequent of the two cross-level orientations. Its magnitude
is asymptotic to $a_0$ and $\tau=\eta$. At least $p/2$ of
the dates now cost nothing, all in two-level configurations.
Thus $C_1\le C_0-pC/2<.679$. But (10) gives at least
$\min(\theta-.831,\theta/2.3)>.679$ using (7) and
$\rho\le\eta$.

If $\eta>2.3$, then $\rho(1-1/\eta)>1$, so $m/(kK)\to\infty$.
Keep the small recording offset. Now $\tau\ge\eta-1>1.3$
and $C_1\le pC<.354$. Through $\tau=3$ the lower bound
(10) is at least $.3\theta/1.3>.354$. Above three the
nonpivot runs use only binary singles and ternary pairs
by (5), so Section 5 gives the contradiction.

## 7. Fixed reduced order at least three

For fixed $d\ge3$ replace $c$ by a positive multiple of
multiplier at most $d$ so that $-ck\equiv a_0/d\bmod a_0$.
This is possible since $-ck$ has order $d$. The new lag
has the same reduced order and distance $o(A)$. Take
$h=a_0/d$, so $\tau=\eta$. Synchronize $1000d+1$ consecutive
translates. We impose no equality of the first and last sites.

Subtract the minimum offset on each run and use units of
$a_0$. The residues are $j/d$, with $j$ advancing by one
modulo $d$. On growing runs the span in these units is
at most $3/2$ by Section 3. Only levels $j/d+z$ with
$z=0,1$ occur. A step between successive translates is
a pivot when its increment is $1/d$.

If all $z=0$, the width is $\theta(1/2+1/d)\le5\theta/6$,
so the rate is at most $C(5\theta/6)<1.010$. Exactly
$1000$ steps wrap, the only nonpivots. Otherwise let $b$
be the largest residue index at level one. The width
is $\theta(1/2-b/d)$. For $b=0$ each interior occurrence
of residue zero has exactly one nonpivot among its two
incident steps, whichever level it uses. All nonpivots
touch this residue. There are at most $1002$ nonpivots
including endpoints and the cost on each is at most
$C(\theta/2)<.707$. For $b\ge1$ a nonpivot must start at
the last residue or one of $0,\ldots,b$. There are at
most $1000(b+2)$ such steps, each costing at most the
width by (5). Their cost averaged over all steps is at most
$$
 3(b/d)\theta(1/2-b/d)\le3\theta/16<.298 .
$$

Thus $C_0\le1.010$, and averaging nonpivot costs over
all steps gives at most $.337$ in every configuration.
Translate each step to its own source as in Section 6.
After averaging over the lap some fixed step index gives
$C_1\le.337$. For $\eta\le2$ the lower bound (10) is
at least $\theta-1.010$ by (7), and for $2<\eta\le3$
it is at least $\theta/3$. Both exceed $.337$. Above
three apply Section 5 with alphabets from (5) and (6).
This excludes every fixed order at least three. Any
failure of the uniform minimum in (a) would give either
this case or Section 6 along a subsequence.

## 8. Reduced order two

The possible offsets on growing runs are $\pm a_0/2$
and $\pm3a_0/2$ by Section 3. The outer two have width
zero and rate zero by (5). The inner two have width
$\theta$, so the smaller member has odd site at most
$(6+o(1))m$. Its mark divided by two lies in $\{1,2,4\}$
outside vanishing boundary intervals, and one requires
phase $u\le\theta-1+o(1)$.

Group these marks in disjoint blocks of 32 along the run.
For the limiting rotation, all clock and admissibility
changes occur at initial phases $-j\theta\bmod1$,
$-1\le j\le31$. Indeed the phase at date $l$ is
$\{u+l\theta\}$, and the threshold $\theta-1$ there
gives the cut for $j=l-1$. Discard blocks meeting shrinking
boundary neighborhoods as in Section 3. The bounded end
loss per run also has vanishing rate.

In each open cell start with a count of one at each allowed
mark exponent $i\in\{0,1,2\}$, suppressing zero above the
threshold. After clock $a$, the count at an allowed next
exponent $j$ is the sum of counts with $i<j+a$. This is
exactly the constraint $B_{\rm next}\ge2^{1-a}B$.
The [finite enumeration](evidence/_index.md) gives
maximum final total $12546934905<2^{32(1.049)}$ over
the 33 cells. Thus each inner orientation costs at most
$1.049$ per date.

Pick the more frequent inner orientation as pivot, with
either choice in a tie. This uses no involution of actual
sites. We have $C_0\le1.049$, $C_1\le1.049/2$, and
$\tau=\eta$. If $\eta\le2$, (7) and (10) give
$C_1\ge\theta-1.049>1.049/2$. Otherwise (10) yields
$\eta\ge2\theta/1.049>3.02$. Taking the subsequence
realizing the lower limit gives (b).
