---
name: theory/g2_divergence/L16144_sparse_digit_visits
desc: |
  An explicit bound counts visits to sums of boundedly many
  signed powers in terms of odd departures when the base has
  an odd prime factor. In every base, sparse samples with a
  bounded number of intervening odd steps force periodicity.
tags: []
sources:
  - "J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Ann. of Math. 155 (2002), 807-836, Theorem 1.1."
id: L16144
statement: |
  Assume the Evertse-Schlickewei-Schmidt count in L611.
  For odd integers a>=3 and c take T(x)=x/2 on evens and
  (ax+c)/2 on odds, with all sites positive integers.
  Fix integers b>=2, Q,R>=1 and a nonempty finite set C of
  nonzero integers. Call x sparse if Qx is a sum of at most R
  terms u b^e with u in C and e>=0 integral. Set m=|C|,
  P=max |u|, d=m+4, B(k)=1+sum_(2<=h<k)
  h(h+1)4^((6h)^(3h)(dh+1)), N=1+m^2 B(2R).
  For integer l>=1 take G_l least positive with
  b^G_l>(2R+1)(2a)^l(P+Q|c|), M_l=RP b^(l+2R G_l).
  If b has an odd prime factor then for each integer W>=1
  at most D_W=(1+m N W B(2R+N W))^R starts admit N+1
  sparse sites starting at date zero with at most W odd
  departures between successive samples. In any interval
  of distinct sites with J odd departures there are at most
  D_W+N+NJ/(W+1) sparse sites. An escaping orbit has zero
  upper Banach density of sparse dates and o(J) sparse visits
  in any windows with J tending to infinity. For x>=M_N
  some T^t x, 0<=t<=N, is not sparse. With Q=1 and
  C={1,...,b-1}, the maximum number of nonzero base-b digits
  before log_b x steps is at least
  (1-o(1)) ln_3 x/(6 ln_4 x) as x tends to infinity, where
  ln_k is the kth iterated natural log.
  If b is a power of two put L=1+ceil((N-1)log_2(a+|c|)).
  Sparse sites throughout dates 0 through L and x>=M_L
  imply T^L x<=x/2. If all sites from x on are sparse,
  all are at most (a+|c|)^(N-1) max(x,(a+|c|)M_L).
  On escape, sparse visits have zero
  upper Banach density among odd sites in these bases.
  In every base, infinitely many sparse samples with bounded
  intervening odd counts force eventual periodicity. For
  b with an odd prime factor the window limit o(J) also holds
  for visits to any base-b recognizable set with X^o(1)
  elements through X. [map: positive shortcut ax+c]
status: proved
tier: 0
depends_on: [L611, L16143]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16144_sparse_digit_visits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16144_sparse_digit_visits/_proof|_proof]]: Compare an initial sparse representation with each observed
endpoint. Either a homogeneous ratio occurs or an additive
term fixes an initial exponent. Counting ratios bounds the
number of possible starts without bounding their heights.

[[theory/g2_divergence/L16144_sparse_digit_visits/evidence/_index|evidence/]]: Test exponent recovery from additive terms, distinct ratio
counts, a forced gap in a vanishing sum, and conversion of
repeated words into sparse sums.

***

**If the base has an odd factor greater than one, the number
of sparse visits on any segment of distinct sites is bounded
in terms of its odd departures, independently of its length.**

## Statement

Let $a\ge3$ and $c$ be odd integers. Iterate $T(x)=x/2$ for even
$x$ and $T(x)=(ax+c)/2$ for odd $x$. Require positive integer
sites throughout the segment or orbit under consideration.
Fix integers $b\ge2$, $R,Q\ge1$, and a nonempty finite set $C$
of nonzero integers. A site $x$ is sparse if
$$
 Qx=\sum_{\nu=1}^r u_\nu b^{e_\nu},
 \qquad 1\le r\le R,\quad u_\nu\in C,\quad e_\nu\in\mathbb Z_{\ge0}.
$$
Signs and repeated exponents are allowed. Assume the
Evertse–Schlickewei–Schmidt bound of L611. Put $m=|C|$,
$P=\max_{u\in C}|u|$, $d=m+4$, and
$$
 \begin{aligned}
 B(k)&=1+\sum_{h=2}^{k-1}h(h+1)4^{(6h)^{3h}(dh+1)},\\
 N&=1+m^2 B(2R),\\
 D_W&=\big(1+mNW B(2R+NW)\big)^R\qquad(W\ge1).
 \end{aligned}
$$
For integers $l\ge1$, take $G_l$ least positive with
$b^{G_l}>(2R+1)(2a)^l(P+Q|c|)$, and put
$M_l=RP b^{l+2R G_l}$.

**An odd prime factor of the base.** Suppose $b$ has one.
For each positive integer $W$, at most $D_W$ positive integers
$x$ admit dates
$$
           0=t_0<t_1<\cdots<t_N
$$
at which $T^{t_i}x$ is sparse, with at most $W$ odd sites at
dates $t_i\le t<t_{i+1}$ for each $i<N$. The sizes of the
time gaps are unrestricted.

In any finite interval $I$ of distinct orbit sites, count its
odd sites as $J(I)$ and its sparse sites as $S(I)$. Then
$$
            S(I)\le D_W+N+\frac{N J(I)}{W+1}.                 \tag{1}
$$
Hence $S(I)=o(J(I))$ as $J(I)\to\infty$, uniformly in these
intervals. Along an escaping orbit the sparse dates have upper
Banach density zero, meaning that the maximum proportion over
intervals of $n$ successive dates tends to zero. Both limiting
conclusions hold also for visits to a set whose canonical
base-$b$ numerals form a regular language with at most $X^{o(1)}$
elements of value at most $X$.

If $x\ge M_N$ then some $T^t x$ with $0\le t\le N$ is not
sparse. In particular, for $Q=1$, $C=\{1,\ldots,b-1\}$, and
fixed $a,c,b$, let $z_b(y)$ count nonzero base-$b$ digits.
Writing $\ln_k$ for the $k$-fold natural logarithm, we have
$$
       \max_{0\le t<\log_b x} z_b(T^t x)
         \ \ge\ (1-o(1))\frac{\ln_3 x}{6\ln_4 x}
                       \qquad(x\to\infty).                    \tag{2}
$$

**Powers of two.** For $b$ a power of two set
$L=1+\lceil(N-1)\log_2(a+|c|)\rceil$. If $x\ge M_L$ and all
sites through date $L$ inclusive are sparse, then
$T^L x\le x/2$. If every site from $x$ onward is sparse, every
one is at most $(a+|c|)^{N-1}\max(x,(a+|c|)M_L)$.
On escape the sparse sites have upper Banach
density zero in the sequence of odd sites.

**All bases.** If a positive orbit has an infinite increasing
sequence of sparse dates with bounded numbers of odd departures
between consecutive samples, the orbit is eventually periodic.

## What it says

For example, take $Q=1$, $C=\{-1,1\}$, and $b=10$. A window
can contain long runs of halvings. Even in that case (1) bounds
visits to sums of at most $R$ signed powers of ten using only
the number of odd sites. The exceptional count $D_W$ depends
only on $R$, $|C|$, and $W$.

## What it does not give

The count $D_W$ does not locate the exceptional starting values.
The separate size bound $M_N$ concerns consecutive visits. The
odd-site conclusion for powers of two gives no bound like (1)
on visits during a long run of halvings. No escape is assumed
to exist for $3x+1$.

## What was on file and what is new

[[theory/g1_tower/L612_low_low_hop_census/_index|L612]] counts
pairs of bounded mantissas at fixed separations of odd runs.
Here each endpoint may contain several unrelated powers with
cancellation, and the gaps in shortcut time are arbitrary.
[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_index|L16143]]
bounds occupation by leading digits in bases related to the
multiplier. The count (1) needs no such relation.

**Search scope.** The comparison uses the ledger and pages on
unit equations, bounded mantissas, positional sparsity, and
regular languages. The published input counts solutions of
a unit equation. It does not itself count orbit samples. No
claim of outside priority is made.

## Standing

Author-recorded under the stated input. A working argument on
signed powers supplied the ratio comparison, the use of gaps
between exponents, and the sampling questions. The card author
(GPT-6) derived the proof, comparing each later sample directly
with the first and recovering each initial exponent from a
ratio involving an additive term. This gives the explicit
exceptional count in (1). No independent verification record
is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]
imports the [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Evertse–Schlickewei–Schmidt count, Theorem 1.1]]
for nondegenerate solutions. The library records claims checked,
proof not verified. We use dimension $h$ and rank at most $dh$
to count ratios in both the sample and size estimates.
[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_index|L16143 (2)]]
gives the odd-site assertion and sampled periodicity for powers
of two without the unit equation input.

## How to verify

In the [proof](_proof.md) check the normalization of a minimal
vanishing sum, the choice of an additive term for each initial
digit, and the valuation that recovers the exponent.
The [[theory/g2_divergence/L16144_sparse_digit_visits/evidence/_index|finite checks]]
test these steps on signed representations.

## Roadmap

The bounds are proved under the stated count. Deciding whether
an exceptional start occurs after a prescribed sample date
would require more than a count of possible starts.
