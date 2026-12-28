---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/samples
desc: |
  Count low-cost winners and tiled sites in arbitrarily
  translated samples with rational step. Include a coordinate
  for the sample index and use two bases on each subspace.
tags: []
sources: []
created: 2026-12-26T08:54:43Z
updated: 2026-12-26T08:54:43Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/samples

***

Here we extend the two counts of the [claim](_index.md).
Use binary logs and the notation of the [extraction](counts.md)
and [projection proof](projection.md). Keep $c$ and
$\sigma=0.073074$ from those estimates.

## Uniform form

Fix $B>0$, $C\ge0$ and a finite set of primes. Call a rational
supported if all primes in its reduced numerator and denominator
belong to that set. For $m\ge1$ let $Q\ge1$ be a supported rational
with numerator at most $2^{Bm}$. Require either $Q$ integral or
$v_2(Q)\le C$. For every real $b$ and $\xi>0$ form the sample
$$
 \{x\in\mathbb N: |x-b-Qn|\le 2^{\xi m}
                        \text{ for some } 1\le n\le 2^m,\ n\in\mathbb N\}.
$$
There are $\xi,\delta>0$ and an integer $K>0$ such that the counts
of distinct starts $x_0$ in this sample in the two tests of the
[extraction](counts.md) are $O(2^{\sigma m})$. Thus in the first
test the next $Km$ levels cost at most $\delta m$, and the second
test requires $Km$ pair steps from $x_0=48w-5$. The constants may
depend on the fixed parameters. The same sample contains
$O(2^{\sigma m})$ odd sites from all the tiled cycles together. No
restriction on the size of the translation is needed.

In particular every interval of $Y$ consecutive integers contains
$O(Y^\sigma)$ odd sites on the union of all tiled cycles. The same
bound holds in any exact positive integral progression of $Y$ terms
and supported step at most $Y^B$, and the winner estimate with total
cost $D$ over disjoint circles and $I$ finite segments becomes
$O(Y^\sigma+D+I\log(2Y))$ in such samples.

## Revised extraction

First use $x_0=\lfloor b+Qn\rfloor$, changing the translation to
handle each fixed integer shift at the end. Define $N(K,\delta,m)$
by taking the maximum over all such floor samples, replacing the
cutoff $x_0\le2^m$ by sample membership. The maximum exists since
the possible counts are integers between zero and $2^m$. The family
includes every interval of $2^m$ consecutive integers by taking
$Q=1$. Take the same infimum $\alpha$ of upper exponents. Assume
$\alpha>0$.

Let $L_j=3^j2^{-h_j}$ in the level or individual odd-step clock. At
a first crossing $QL_j\le2^{-\nu m}$ through $Hm$ level or pair
steps, use pair boundaries for the second count. For fixed $j,h_j$
and fixed number of pairs when relevant,
$$
       x_j=L_jx_0+\sum_{i<j}\frac{c_i L_j}{3 L_i}.
$$
Every $L_i$ in this sum exceeds $L_j$, since inside a pair the
prefixes $1$ and $12$ have positive log gain. The diameter of the
images is at most $2^{(1-\nu)m}+O_H(m)$. The first crossing can lose
at most seven bits in one step, so $h_j=O_{B,H}(m)$, leaving
polynomially many groups. Each lies in a sample of step one on
$2^{m'}$ consecutive integers, $m'=\lceil(1-\nu/2)m\rceil$. At the
smaller scale the remaining budget and horizon suffice as soon as
$K>H+K'+1$ and $\delta<(1-\nu/2)\delta'$, where $K',\delta'$ are the
smaller-scale parameters with upper exponent times $1-\nu/2$ below
$\alpha$. The same smaller-scale injection and diagonal choice as in
the [extraction](counts.md) remove all crossings with strict
exponent saving at each fixed $H,\nu$. Here and below the pair test
uses the injective pair map at boundaries only.

Keep the original trimming and interpolation in the
[extraction](counts.md), now for $F$ the common limit of
$\log(QL_j)/m$. The lower bound is again zero, while $F(0)$ can lie
anywhere in $[0,B]$. The slope bound $\beta=(2\log 3-3)/3$ is
unchanged. For
$$
   W_j=\frac{x_j}{Q L_j}=\frac bQ+n+O(1/Q)
                         +\sum_{i<j}\frac{c_i}{3QL_i}
$$
the sum is $O(2^{o(m)})$ on every compact scaled interval. Only
signed comparisons whose coefficients sum to zero are used in the
[projection proof](projection.md). This cancels the
unrestricted translation exactly.

## A possibly fixed initial prefix

Pass to a limit $\rho=\lim v_2(Q)/m$ and put $a=\max(\rho,0)$. Use
$g(t)=\inf_{v\ge t}F(v)$ and $g_0=g(a)$. Start the first window at
the first $t\ge a$ with $F(t)\le g(t)+\eta$. Then $g(t_1)=g_0$. The
windows and mesh in the [projection proof](projection.md) give (1)
there with $G=g(t_8+u)-g_0$. Use the same freezing as in the
[extraction](counts.md) and the same energy estimates. Also freeze
the positions, sizes and numerators of all switches through a fixed
compact interval containing $a$ and an additional unit of scaled
time. This costs $o(m)$ bits.

In every signed comparison with signs summing to zero let $U_i$ be
the signed sum of the states at $j_i$, set $X_i=U_i/(Q L_{j_i})$ and
use one extra coordinate $X_*$ equal to the same signed sum of the
indices $n$. It is integral. The bounds in (2) of the
[projection proof](projection.md) hold and
$$
       |X_i-X_*|\le 2^{-m g_0+o(m)}.                       \tag{A}
$$
If $a=0$, this follows from the formula for $W_j$ and $g_0\le F(0)$.
If $a>0$, eventually $Q$ is integral. All initial sites differ by
multiples of $2^l$ for $l=v_2(Q)$. Their steps agree until the
signed duration first reaches $l-4$. Indeed at a common duration
$h<l-4$ their sites still agree modulo $2^{l-h}$, by the difference
equation with the common prefix. Direct gaps are at most four and
are forced. Switches are fixed as above. This threshold is reached
by scaled time $a+o(1)$ since the signed clock differs from the
interpolation clock by $o(m)$ and the overshoot is bounded. The
normalized increments before that cut cancel exactly, including the
common rounding error. Every later increment up to observation has
exponent at most $-g_0+o(1)$ by continuity. This proves (A) even for
an observation just before the cut.

## Two choices of bases

For seven vanishing residues place $\ast$ first followed by their
indices in order. Write $l$ for the last index now. In normalized
binary logarithms, a coordinate form at two and the product of the
coordinate forms at the odd primes have respective upper bounds
$-H_i+o(1)$ and $P_i+o(1)$, with
$$
 H_*=P_*=0,\qquad H_i=t_i+u-\rho,\qquad
 P_i=t_i+F(t_i)-\rho.
$$
Use two, three and the fixed primes in the support of $Q$. Indeed
$X_i=2^{h_{j_i}}U_i/(Q3^{j_i})$, $2^{B_i}\mid U_i$,
and $\log(Q3^{j_i})/m=t_i+F(t_i)+o(1)$. The signs of the valuations
of the odd part of $Q$ are unrestricted. At infinity every forward
difference to a later coordinate costs at most $-C_i+o(1)$ with
$C_*=g_0$, $C_i=g(t_i)$ for ordinary indices, and the last
coordinate costs one. For all coordinates the product of these
bounds using consecutive differences has normalized log at most
$$
 1-g_0+\sum_{i\ne *}(F(t_i)-u)-\sum_{i\ne *,l}g(t_i)+o(1)
                      \le 1+G-7u+7\eta+o(1).
$$
This has strictly negative upper limit.

Suppose all coordinates are nonzero on an infinite subsequence.
Restrict their linear forms to a rational subspace of smallest
dimension $r$ containing infinitely many comparison vectors, using
$\ast$ and the seven observed indices only.
Greedily choose basis $I$ from right to left and $J$ from left to
right. The omitted indices of $I$ pair bijectively with strictly
later omitted indices of $J$. In fact each inclusive prefix through
$i$ and suffix from $i$ have ranks summing to at least $r+1$ since
their spans share the nonzero coordinate at $i$. Thus the number of
omissions of $I$ from $i$ onward is at most the number of omissions
of $J$ strictly after $i$. Pair them in decreasing order.

Use $I$ at two, $J$ at all odd places, and the consecutive
differences along $I$ followed by its last coordinate at infinity.
The last index is retained in $I$. Omitting $i$ and its mate $j>i$
raises the upper exponent by at most
$$
                      H_i+C_i-P_j+o(1)\le o(1).
$$
Indeed $t_j\ge t_i+u$ and $F(t_j)\ge g(t_i)$ at an ordinary $i$. At
$\ast$ use $t_j\ge a\ge\rho$ and $F(t_j)\ge g_0$. In the $I$ basis
these are fixed rational forms. Clearing the common denominator by
the numerator of $Q$ times $3^{\max j_i}$ preserves the product over
all these places and gives integer height at most $2^{O(m)}$. Thus
for $r\ge2$ the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] contradicts minimality. For $r=1$ the
product formula contradicts strict negativity after allowing the
fixed coefficients in the forms.

Some coordinate must vanish. If it is $X_*$, (A) at the first
observed index gives $|U_i|\le2^{m(\beta u+\eta)+o(m)}$ since at
most one window was skipped. Hence that observed coordinate is zero
too. Use $U_i=QL_{j_i}X_i$ and the same $F$ in the propagation. All
propagation and multiplicity bounds of the
[projection proof](projection.md) now apply. Equal full symbols
force equality at an actual observed site. This implies equality of
starts by injectivity at the common date. The second test uses pair
boundaries, and fixing $j_i,h_{j_i}$ fixes both pair counts by the
two independent duration and length vectors. Therefore the two
graphs and energy argument give $\alpha\le4c/7$ as before.

Take $\xi>0$ with $4c/7+2\xi<\sigma$. Choose fixed $K,\delta$ giving
the two upper exponents below $\sigma-\xi$. A sample with error at
most $2^{\xi m}$ is covered by $O(2^{\xi m})$ fixed integer
translates of the floor sample, so this proves the uniform form. The
total-cost estimate follows by the same window argument, with
$m=\lceil\log Y\rceil$. A noninitial odd site of a tiled cycle is
the image of its block's start by $1$ or $12$. These maps have odd
numerators in their slopes and are injective. For a prefix with $j$
odd steps and duration $h$, the preimage of the sample has radius
multiplied by $2^h/3^j\le1$. Split $n$ into its classes modulo
$3^j$. Each class gives a sample of step $2^hQ$ on extending the
index range to $2^m$ positions. This step is still integral or has
binary valuation at most $C+3$. Allow two among the fixed primes and
$B+3$ as height exponent. These uniformly bounded changes give the
odd-site estimate. It is enough throughout to take the smallest
$\xi$ and $\delta$ and the largest $K$ over the finitely many
choices required.

In particular any set of $N$ distinct odd sites on tiled cycles must
have diameter $\gg N^{1/\sigma}$ as $N$ tends to infinity,
regardless of where it lies. More generally for each $s>\sigma$,
$$
 \sup_{u\in\mathbb R}\sum_x (1+|x-u|)^{-s}<\infty
$$
over all such sites. Sum the interval bound on concentric dyadic
scales. Neither consequence excludes an individual orbit.
