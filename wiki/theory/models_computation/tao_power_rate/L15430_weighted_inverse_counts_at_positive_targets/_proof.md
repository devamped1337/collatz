---
name: theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof
desc: |
  A real height bound controls blocks of arbitrary length.
  The largest mass of a ternary residue controls runs of short
  blocks. Small changes of the weights detect parity patterns.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof

***

This proves the weighted estimates and count assertions of
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]. Use the largest-mass estimate in
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
and the finite profile construction of
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]].
The [pressure argument](pressure.md) treats the fixed and
moving targets and the estimate for graph distance.

## 1. Words at one address

Write $\log=\log_2$, $\theta=\log 3$, $r=1/\theta$.
Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. From
$Y\in\mathbb Z_3$ read bits $e_1,\ldots,e_n$ in inverse
order. Double on zero and take $(2Y-1)/3$ on one, always
requiring ternary integrality. Put
$$
 \begin{aligned}
 k_i&=\sum_{j\le i}e_j,\qquad a_i=i-\theta k_i,\qquad
 U_i=\tfrac13\sum_{j\le i}e_j 2^{-a_j},\\
 Y_i&=2^{a_i}(Y-U_i),\qquad
 A=\max_{0\le i\le n}(-a_i).
 \end{aligned}
$$
The state formula follows by induction with
$2^{a_i}=2^i/3^{k_i}$. We have $a_0=0$.
Admission from $Y$ is equivalent to $Y\equiv U_n\bmod 3^{k_n}$
by reduction to each prefix. If $Y=y$ is a positive integer,
all states on an admitted word are positive integers.
The odd predecessors are odd and $T(Y_i)=Y_{i-1}$,
so $2^{-a_i}\le y$ and $A\le\log y$.

At fixed length and count $k$, any positive integer lift
modulo $3^k$ realizes all admitted words. Distinct words
give distinct integer sources since the source determines
the forward trajectory. Hence the offsets are spaced by
at least $2^{-a_n}$. With a lift modulo $3^{k+1}$ the
residue of each intermediate state modulo three agrees as
well. These facts apply at any entering address.

Use the weights and functions
$$
 \begin{aligned}
 W_p&=(3p)^{k_n}(1-p)^{n-k_n},&
 \alpha(p)&=\max(0,\ln(3p)/\ln(3/2)),\\
 f(v)&=H_2(v)-\theta v,& I(v)&=1-H_2(v),\\
 L_p(v)&=v\log(2p)+(1-v)\log(2(1-p)).
 \end{aligned}
$$
Here $H_2$ is binary entropy in bits, and $L_p$ is the
tangent of $I$ at $p$.

## 2. A partition by heights

Fix an integer grid spacing $b\ge1$ and record the counts
on consecutive cells of length $b$ with a possible shorter
final cell. For $\sigma$ equal to zero or fixed in
$(0,1-\theta/2)$, use the heights $a_i-\sigma i$.
From the current last grid point $j$ take the last earlier
grid point $i$ whose height is at most that at $j$.
Remove $(i,j]$ and repeat at $i$. Stop at zero or when no
such $i$ exists. In the latter case set aside the whole
initial piece. The partition is fixed by the record.

For each removed block, renumbered from zero through $h$,
we have
$$
   \sigma h\le a_h\le\sigma h+b,\qquad
                a_s\ge \sigma s-b\quad(0\le s\le h).          \tag{1}
$$
All interior grid heights exceed the last and the first
grid step bounds the gain. Each bit changes tilted height
by at most one. The initial piece, if present, has
$a_h-\sigma h<0$ and every tilted height in it is at
least $a_h-\sigma h-b$.

For $\sigma=0$ the number of admitted words per piece,
including the initial one, is at most
$$
                       1+h2^{2b}/3 .                          \tag{2}
$$
Indeed $U_h2^{a_h}\le h2^{2b}/3$ by the relative height
bounds, so use spacing. In an ordinary block the frequency
$v=k_h/h$ is at most $r$. For $0<p\le1/2$ its weight
is at most one. At zero frequency the per-letter factor
is $1-p$. At $r$ it is $2p^r(1-p)^{1-r}\le1$ since this
increases up to $p=r$ and equals one at $1/2$. Interpolate
the logs. The initial piece, with $v>r$, weighs at most
$2^{-\alpha(p)a_h}$ by interpolation at $r$ and $1$.
This is at most $2^{\alpha(p)A}$.

## 3. A positive slope

Now take $0<\sigma<1-\theta/2$, $\rho=(1-\sigma)/\theta$,
and a fixed $P$ satisfying
$$
               1/2<P<\rho,\qquad
               L_P(\rho)\le\sigma I(\rho).                   \tag{3}
$$
Require $a_i\ge\sigma i$ at every date. No initial piece
occurs. The range $p\le1/2$ is already covered by the
zero-slope argument since $A=0$. For $1/2\le p\le P$,
(1) gives $v\le\rho$ on an ordinary block, hence
$$
           \log W_p=h L_p(v)-a_h\le hL_P(\rho)-a_h .
$$
This uses monotonicity first in $v$ and then in $p$.
In particular the maximum individual weight is at most one.

The offsets are $O_{b,\sigma}(1)$ by (1). All integer
sources for a common lift lie in an interval of length
$O_{b,\sigma}(2^{a_h})$. Let $d=\lfloor\sigma h\rfloor$.
In the first $d$ steps **forward** the count $j$ satisfies
$$
                  d-\theta j=a_h-a_{h-d}\le\sigma d+2b .
$$
The first $d$ parities run bijectively through all binary
words on any interval of $2^d$ consecutive integers. Indeed
two lifts of a residue modulo $2^t$ give opposite next
parities since the cleared coefficient after $t$ steps is odd.
For $d>0$ we have $j\ge\rho d-2b/\theta$. Apply
$\binom dj\le2^{d H_2(j/d)}$ and the tangent to $H_2$ at
$\rho>1/2$. Covering the source interval by full periods
gives at most
$$
                  O_{b,\sigma}((h+1)2^{a_h-dI(\rho)})
$$
words. This also holds for $d=0$. Thus a whole ordinary
block costs $O_{b,\sigma}(h+1)$ in weight. With strict
inequality in (3) there is an extra exponentially decreasing
factor uniform in $p$. If a family permits an initial
piece of bounded length instead, we can sum that piece
separately at bounded cost.

## 4. Testing patterns and variable probabilities

Write $W_{\mathbf v}=\prod_i(3v_i)^{e_i}(1-v_i)^{1-e_i}$
for prescribed biases. For a pattern of length $l$ let
$Z_{\mathbf v}$ be the sum of the indicators at all starts
where it fits, each centered by its own mean for independent
bits of biases $v_i$, with deterministic coefficients of
absolute value at most one. This also permits testing in
forward order by reversing all data. Use a scalar subscript
when the bias is constant.

Here is the zero-slope estimate needed for variable data.
Fix $0<a\le B\le1/2$ such that
$$
                       (3B)^r(1-a)^{1-r}\le1 .                \tag{4}
$$
Let $p_i\in[a,B]$, $v_i=p_i-\xi$ with $0\le\xi\le a/2$.
For some $c,C>0$ depending only on the interval and $l$,
uniformly over all addresses and coefficients,
$$
 \sum W_{\mathbf v}\exp(tZ_{\mathbf v}-C A)
         \le \exp(C t^2 n+o(n)),\qquad |t|\le c\xi.           \tag{5}
$$
To see the individual bounds, at proportion $w$ each
letter contributes on average at most
$$
        w\ln(3(B-\xi))+(1-w)\ln(1-a+\xi)
$$
to the log weight. At $w=0$ this is bounded away from
zero on the negative side. At $w=r$ it starts at most
zero and has derivative
$$
        -r/(B-\xi)+(1-r)/(1-a+\xi)\le 2(1-2r)<0
$$
in $\xi$. The internal twist in an ordinary block adds at
most $|t|$ per letter. Interpolation gives maximum one in
each such block for $c$ small. Interpolating instead
between $r$ and $1$ gives a bound $\exp(-C a_h)$ on the
initial piece with a sufficiently large positive $C$.
This cost is absorbed by $\exp(-C A)$ and (2) still bounds
its number of choices.

For constant $p_i=p\in[p_0,1/2]$, $p_0>0$, the same
assertion holds directly at $v_i=p$ with
$|t|\le c(1/2-p)$. Indeed the derivative of
$r\ln p+(1-r)\ln(1-p)$ in $p$ is bounded below by
a positive constant there. This proves the same slack at
$r$, while at zero one uses $1-p_0<1$.
In the positive-slope case of Section 3 with strict (3)
the individual and entire-block estimates there persist
for all sufficiently small $|t|$ independent of $p\in[1/2,P]$,
using their fixed exponential margins.

For any of these weights on a block of fixed count $k$,
the total over all words with the prescribed grid counts,
divided by $3^k$, is at most
$$
                        \exp(l^2t^2 h/2).                     \tag{6}
$$
After division, drop the count constraints. The sum is at
most the exponential moment of the centered internal twist
under independent bits. Reveal the bits one at a time.
Each conditional expectation increment has conditional
mean zero and absolute value at most $l$ because changing
a bit affects at most $l$ indicators. Its conditional
exponential moment is bounded by the chord estimate
$\cosh(tl)\le\exp(l^2t^2/2)$. Multiply over the $h$ bits.
This covers the untwisted bounds with $t=0$.

## 5. Summing at an address

For each of the preceding bounds discard the pattern terms
straddling block boundaries, at log cost $O_l(n/b+1)$.
Use a fixed grid record. Sum over any initial piece using
its bound in Sections 2 to 4. The weight penalty involving
$A$ has already paid for it. There remains a list of
ordinary blocks, each with maximum weight at most one,
normalized sum bounded by (6) and total weight admitted
from any entering address at most $C_{b,\sigma}(1+h)$.

For ordinary blocks of length below a fixed $K$ apply
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]].
The alphabet in each block consists of all words with its
prescribed grid counts before testing the entering address.
Use the strings $E,EO$ for bits zero and one respectively.
A block then has $h$ letters $E$ and $k\le K$ letters $O$.
No concatenation has adjacent $O$'s. Total formal length
is at most twice the binary length. Admission on a run
gives a single residue of the total offset. Thus the
largest-mass bound uses at each block precisely the larger
of its maximum weight and its sum divided by $3^k$.
For each $\epsilon>0$ its extra cost on a run of binary
length $m$ is at most
$$
                       2^{\epsilon m+C(K,\epsilon)} .
$$
The constant covers short runs as well by counting all
words and using the product of the maxima.

To treat unbounded lengths choose $\lceil1/\epsilon\rceil$
disjoint bands $[K,M)$ of integer lengths. Start with $K>1$.
In each band choose $M$ large enough that
$C(K,\epsilon)\le\epsilon M$ and
$C_{b,\sigma}(1+h)\le2^{\epsilon h}$ for $h\ge M$.
Choose the next $K$ after this $M$. In our list some
band contains blocks of total binary length at most
$\epsilon n$.

* Handle blocks of length at least $M$ separately using
  the polynomial bound on each admitted sum.
* In each run between them, replace the blocks in the
  selected band by individual prescribed letters and sum
  over their possible bit strings outside the run estimate.
  These letters cost at most a constant each with at most
  two choices, also bounding any internal twists in the
  replaced blocks absolutely.
* Apply the fixed-$K$ bound to the run including these
  singleton alphabets. The shorter blocks use (6) and
  the individual bound. There are at most $1+n/M$ runs.

Multiply by conditioning on the entering address at each
piece. The total natural log cost beyond $l^2t^2 n/2$
and the discarded terms is $O(\epsilon n)+o(n)$ for this
record, allowing polynomial factors. For fixed $b,\epsilon$
only finitely many bands were used. The grid records number
at most $(b+1)^{\lceil n/b\rceil}$. Send $n$ to infinity,
then $\epsilon$ to zero and $b$ to infinity. This proves (5),
the asserted constant-bias twists, and
$$
 \begin{aligned}
 \sum W_p 2^{-\alpha(p)A}&\le2^{o(n)}
                           &&(0<p\le1/2),\\
 \sum_{a_i\ge\sigma i\ \forall i} W_p&\le2^{o(n)}
                           &&(0<p\le P,\ \text{under (3)}).
 \end{aligned}                                                \tag{7}
$$
The errors are uniform in the indicated data. At positive
integer $y$ the first bound gives $\sum W_p\le y^{\alpha(p)}
2^{o(n)}$.

## 6. Many strict arrivals with a prescribed count

Write $p_*$ for the positive zero of $f$. Fix
$0\le\sigma<1-\theta/2$ and $\rho=(1-\sigma)/\theta$.
At any unit address, prescribe $p_i$ in a fixed compact
subinterval of $(0,\min(\rho,p_*))$ with integral sum $k$.
There are sets of words with
$$
          k_n=k,\qquad
          \log\#\text{words}=\sum_i f(p_i)+o(n),\qquad
          \sum_i|\Pr(e_i=1)-p_i|=o(n)                        \tag{8}
$$
for the uniform law on the set. We may require unit states,
a last bit one, at least two initial zeros, offset at most
any fixed $\eta>0$ and $a_i\ge\sigma i$ throughout. At
a positive integer $y$ we may also require
$Y_i>2^{\sigma i}y$ for $i>0$. The estimates are uniform in
the unit and profile.

First fix a large integer $m$. Put $\sigma'$ strictly between
$\sigma$ and the minimum of $1-\theta v$ on the compact
interval, taking $\sigma'<1$. Start with $B$ inverse zeros,
where $B$ is a sufficiently large integer depending on $m$
and the fixed data. On the remaining $n-B$ positions increase
each probability by the common amount
$\sum_{i\le B}p_i/(n-B)$, so their sum is $k$. Divide
these positions into lengths in $[m,2m]$, using a single
list. Round the cumulative probability sums down at each
boundary. Distribute the resulting adjustment within each
block equally among its positions. The new probabilities
$p_i'$ sum to an integer on each block and differ from
the original ones there by $O(B/n+1/m)$. For $m$ large
and then $n$ large they stay in a compact subinterval of
$(0,p_*)$ and satisfy $1-\theta p_i'>\sigma'$.

On a block of length $h$ and sum $j$ apply
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
to the reversed profile at an odd positive lift of the
entering unit modulo $3^{j+1}$. This supplies a set with
last inverse bit one, unit endpoint, count $j$ and binary
log size $\sum f(p_i')+o(h)$ on this block. The uniform
law has total marginal error $o(h)$. By Section 1 those
words are admitted at the given address and end at a unit.
Every intermediate state is a unit because from a multiple
of three only doubling is possible.

At each block take the same number of choices at every
entering unit. To do so choose an integer lower bound
$Q_h$ for the sizes at that block with the same log
asymptotic, using the uniformity in the cited result.
It is exponential in $h$ since $f$ is bounded below by
a positive constant on the compact interval used.
A uniform subset of that size has every marginal within
$1/h$ of the original with positive probability for large
$h$. Each sample mean has variance at most $1/Q_h$
by sampling without replacement, so sum the error
probabilities over $h$ positions. Select such subsets.
Then the uniform law on concatenations chooses the
individual blocks uniformly given the past. The size
estimates add and so do the bounds on marginal errors.

Each complete block has nonnegative gain at slope $\sigma'$.
Inside a block the loss at this slope is at most $2\theta m$.
Take $B$ so that $(1-\sigma')B\ge2\theta m+2$.
After the zeros we have $a_i\ge\sigma'i+2$, and
$U_n\le\sum_{i>B}2^{-\sigma'i}/3\le\min(1/2,\eta)$ by
increasing $B$ if necessary. This gives the strict inequalities
at every positive integer root by the state formula, including
the initial doublings. Taking $n$ large at fixed $m$ and
then increasing $m$ proves (8), since the first $B$ positions
cost $O(B)$ and $f$ is Lipschitz on the enlarged compact
interval. Equivalently choose $m$ tending to infinity
sufficiently slowly with $n$.

## 7. Exact frequency and pattern estimates

First take $p=k/n$ in any compact subset of $(0,1/2]$.
The weight per word in that row is $2^{-nf(p)}$.
At positive integer $y$ prime to three with $\ln y=o(n)$,
(7) gives an upper count $2^{nf(p)+o(n)}$. The same bound
holds at any address on words with $A=o(n)$ for a prescribed
sublinear allowance. For the matching lower bound use (8)
at a unit address with constant profile and $\sigma=0$,
which gives $A=0$. At an integer target these strict
arrivals come from odd sources prime to three and are first
visits. Thus the same rate holds for any intermediate
choice between these first visits and the full row.
At positive slope under (3) the analogous count on the
guarded family holds for $p$ in compact subsets of
$(0,P]\cap(0,p_*)$, with arbitrary unit address, using
the same lower construction.

Consider a prescribed sublinear allowance on $A$, including
$A\le\log y$ in the integer case. For $p=k/n\le1/2$ as
above, take $v=\min(p,1/2-\xi)$ with $\xi>0$ small.
Then
$$
 \ln W_v=-nf(p)\ln 2-nD(p\Vert v),\qquad
                  |Z_p-Z_v|\le l\xi n .
$$
Here $D(p\Vert v)=p\ln(p/v)+(1-p)\ln((1-p)/(1-v))$
is $O(\xi^2)$ uniformly by Taylor expansion. The second
bound follows by coupling independent bits using the same
uniform random numbers. Use the constant-bias version of
(5) with $t=\pm c\xi$. The number of words with
$|Z_p|\ge\eta n$ is at most
$$
       2^{nf(p)}\exp\big((-c\xi\eta+O(\xi^2))n+o(n)\big).
$$
Choose $\xi$ small at fixed $\eta>0$. On any set in this
row of size $2^{nf(p)+o(n)}$ the probability under uniform
sampling is exponentially small. Indicator coefficients
and a union bound over the $O(n^2)$ intervals prove the
simultaneous statement, since at most $l-1$ boundary
starts are lost per interval.

For the guarded family at $1/2\le p\le P$ with strict (3),
use the fixed twist margin from Section 4 at $p$ itself.
If equality holds in (3) and $p$ is close to $P$, one may
instead test at $v=\min(p,P-\xi)$, with $\xi$ small enough
that $P-\xi>1/2$. The derivative in $P$ of $L_P(\rho)$
is positive since $P<\rho$, so the exponential margin on
long blocks is at least a constant times $\xi$ in log per
letter. The same proof applies with $|t|=c'\xi$ for small
enough fixed $c'>0$. This yields the pattern result also
at equality.

Finally the weighted sum of $t^{k_n}$ is the sum of $W_p$
times $(1+t/3)^n$ for $p=t/(3+t)$. For $0<t\le3$ use
(7) at this fixed $p$ and (8) at count $\lfloor pn\rfloor$
to get $n$th root tending to $1+t/3$ at positive targets
prime to three with $\ln y=o(n)$, also for first visits
from sources prime to six. A target divisible by three
admits only the all-zero word at each length.

At any fixed $0<t<3$ the same weighted law gives
exponential pattern concentration around independent bias
$p=t/(3+t)$ without conditioning on a count. Indeed the
constant-bias twist at this $p$ allows a fixed nonzero
parameter of either sign, and the denominator for the
$W_p$ law has log $o(n)$. The argument needs $t<3$
for this concentration statement.
