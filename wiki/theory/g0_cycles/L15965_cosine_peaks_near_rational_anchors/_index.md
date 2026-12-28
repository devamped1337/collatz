---
name: theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors
desc: |
  A rational approximation of high precision at one cut limits
  collisions across every rotation of the selected
  necklaces. At 190537 ones and length 301994 the
  maximum count is at most 88 under the stated test.
tags: []
sources:
  - "M. Ddamulira, F. Luca and M. Rakotomalala, arXiv 1707.07229v1, §2, Theorem 2"
id: L15965
statement: |
  Use binary logs. For p>1 ones in S bits, p log 3<S<7p/4,
  set q=S-p, T=3^p, D=2^S-T, omega=T/D. Use j_i ones before i,
  N=sum_(w_i=1) 2^i 3^(p-1-j_i), Q=D/gcd(D,N), u_i=3^j_i/2^i
  mod D. Count marked words by N mod D in C(r). For
  A=S(p+1)(floor(p 2^S/(3D))+3), ell=4 ceil(log(100AS)),
  sum prod_(i<S) cos^(2ell)(pi u_i (N-r)/D) in P(r).
  (a) On every subset F, C<=P<C+1/2 and sum P<=2|F|.
  For positive rationals c of numerator and denominator <=2^h
  with no distinct ratio in 2^Z 3^Z, select primitive necklaces
  with some mark satisfying |N/D-omega c|<=delta<1/2.
  Include all rotations, pooling all centers and run counts.
  For positive integer widths a,b put K=max(3^a,2^(a+b)),
  L=2K 2^(2h). If ||v omega||>L delta for 1<=v<=L then
  max C <= (1+floor(p/a))(1+floor(q/b)) and Q>K.
  (b) Using Matveev via L591(A.1), take h=ceil(sqrt(S) log S),
  d=ceil(sqrt(S) log^3 S), delta=2^-d. Uniformly max P and
  max C are O(S/log^4 S), Q>2^(c0 sqrt(S) log^2 S) for some
  absolute c0>0 eventually. At fixed p over all such lengths
  sum Q^-632 once per selected necklace is
  2^(-Omega(sqrt(p) log^2 p)) or smaller.
  (c) With the same input and scales, for omega>=S^-R at fixed
  R>0, center one has binom(S,p) exp(-O(d+log S)) or more
  primitive anchors starting in one with >=2 cyclic one-runs.
  For m^5>S^3 and m=o(S), among B primitive marks with m runs,
  at least B exp(-o(m log B/S)) anchor there. At least
  2^Omega(h) centers can be represented together.
  (d) At (S,p)=(301994,190537), h=4000, delta=2^-79750,
  max C<=88, max P<177/2 at ell=404 and Q>2^35799.
  At center one, m=1941, there are >2^22561 anchor marks.
  (e) For t prescribed centers, signs and respective run caps
  m_i, if 2t delta<1, at each residue the number of ordered
  tuples of anchor words giving that signed numerator sum
  modulo D is <= x^(-2 sum m_i)
  times (((1+x)^t+(1-x)^t)/2)^S for every 0<x<=1.
  [map: shortcut T on positive rationals of odd denominator]
status: proved
tier: 0
depends_on: [L591]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof|_proof]]: Decode the word from sparse corrections at a translated
target. Pack cuts by the numbers of ones and zeros since
the chosen anchor. Bound signed sums by a prefix count.

[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/_index|evidence/]]: Check the continued fraction witness at the exact
ratio, the rectangular count and the positive sum.
Decode small translated residues and pool two centers.

***

**One localized cut per necklace suffices to control
the peak across all its rotations.** At length 301994
the bound is 88 hits in any one bin, even when pooling
all run counts and many rational centers.

## Statement

Use binary logs. Take integers $p>1$ and $S$ with
$p\log 3<S<7p/4$. Write
$$
 q=S-p,\quad T=3^p,\quad D=2^S-T,\quad \omega=T/D .
$$
Read a binary word $w$ of length $S$ and weight $p$
from position zero. Put
$$
 j_i=\sum_{k<i}w_k,\quad N(w)=\sum_{w_i=1}2^i3^{p-j_i-1},
 \qquad Q=\frac D{\gcd(D,N(w))}.
$$
Use left rotation $\sigma$, states $x_i=N(\sigma^i w)/D$
and units $u_i=3^{j_i}2^{-i}\bmod D$. These are shortcut
states with even step $x/2$ and odd step $(3x+1)/2$,
using reduced numerator parity. A necklace is a rotation
class. A mark chooses the starting position. Primitive
means least rotation period $S$.

**(a) Counting marks.** Put
$$
 A=S(p+1)\left(\left\lfloor\frac{p2^S}{3D}\right\rfloor+3\right),
 \qquad \ell=4\lceil\log(100AS)\rceil .
$$
For any subset $F$ of words, let $C(r)$ count members
with $N(w)\equiv r\bmod D$. Then
$$
 P(r)=\sum_{w\in F}\prod_{i=0}^{S-1}
 \cos^{2\ell}\!\left(\pi u_i\frac{N(w)-r}{D}\right),
 \quad C(r)\le P(r)<C(r)+1/2,\quad
 \sum_{r\bmod D}P(r)\le2|F|.
 \tag{1}
$$

Let $\mathcal C$ consist of positive rationals with
reduced numerator and denominator at most $2^h$ for
an integer $h\ge1$. Require that no ratio of distinct
centers is in $2^{\mathbb Z}3^{\mathbb Z}$. Call a mark
an anchor at $c\in\mathcal C$ if
$|x_0-\omega c|\le\delta$, where $0<\delta<1/2$.
Take every rotation of every primitive necklace with
an anchor, without counting a word twice. Use this
set for (a) through (d) and write $\|\cdot\|$ for
distance to the nearest integer.

For positive integer widths $a,b$, put
$K=\max(3^a,2^{a+b})$ and $L=2K\,2^{2h}$.
If $\|v\omega\|>L\delta$ for every integer $1\le v\le L$,
then
$$
 \max_r C(r)\le (1+\lfloor p/a\rfloor)(1+\lfloor q/b\rfloor),
 \qquad Q>K .
 \tag{2}
$$

**(b) Whole strip.** Use Matveev's estimate in the
form specified below for (b) and (c). Set
$$
 h=\lceil\sqrt S\log S\rceil,\qquad
 d=\lceil\sqrt S(\log S)^3\rceil,\qquad \delta=2^{-d}.
$$
Uniformly over the choices of centers, eventually
$\max C,\max P=O(S/(\log S)^4)$ and
$Q>2^{c_0\sqrt S(\log S)^2}$ for an absolute
$c_0>0$. Over the lengths in the strip at fixed $p$,
summing $Q^{-632}$ once per selected necklace gives
at most $2^{-\Omega(\sqrt p(\log p)^2)}$.

**(c) Size.** Also require $\omega\ge S^{-R}$ for
fixed $R>0$. Center one alone has at least
$\binom Sp\exp(-O(d+\log S))$ primitive anchors
beginning in one with at least two cyclic runs of ones.
For $m^5>S^3$, $m=o(S)$, let $B$ count all primitive
marks with exactly $m$ runs. At least
$B\exp(-o(m\log B/S))$ anchor at one. One may include
$2^{\Omega(h)}$ further centers with anchors at once.

**(d) Finite bound.** At $(S,p)=(301994,190537)$,
$h=4000$, $\delta=2^{-79750}$,
$$
 \max C\le88,\qquad \max P<177/2\quad(\ell=404),
 \qquad Q>2^{35799}.
$$
This allows all positive reduced fractions in range
with numerator and denominator prime to six.
For center one and $m=1941$, more than $2^{22561}$
anchors are obtained by placing a core above its
linear prefix threshold between 136500 ones and 79800 zeros.

**(e) Signed sums at the anchor cuts.** Prescribe $t\ge1$
centers (repetitions allowed), signs $\pm1$ and run caps
$m_i$ separately. Require $2t\delta<1$. At each residue
modulo $D$ the number of ordered tuples of anchor marks
with signed sum of numerators in that residue is at most
$$
 x^{-2\sum_i m_i}\left(\frac{(1+x)^t+(1-x)^t}2\right)^S
 \qquad(0<x\le1).
$$
Part (e) allows nonprimitive words and arbitrary
center ratios. Count each distinct ordered tuple of
words once. Cuts of a power giving the same word
carry no extra multiplicity.

## What it says

The cost in (2) counts boxes of displacement counts.
Large states at later rotations need no further
approximation. Under (b), for large $S$ even the
positive sum is below $p-1/2$. Removing any words preserves the
upper bounds. Part (e) instead fixes each input cut.

## What it does not give

The counts in (c) need not be a positive fraction.
Integral necklaces are already absent under (2).
There is no bound here below $p$ for the unrestricted
peak, or a strict bound on the whole denominator moment.
The cycle and escape problems remain open.

## Comparison

[[theory/g0_cycles/L1146_rotation_collision_geometry/_index|L1146]]
tests two cuts of one necklace. Here the displacements
from anchors also compare different necklaces.
[[theory/g0_cycles/L2323_stable_canonical_gap_cylinders/_index|L2323]]
studies norm gaps for other families at the same large
totals. The finite estimate here concerns exact bins
and their positive cosine approximation. The comparison
covered the claim registers and nearby residue arguments.
No external priority is claimed.

## Standing

Proved at tier 0 by Plasma AI. The supplied argument
*Physical rotation peaks and the cost of absolute
Fourier bounds* gave the packing, count and finite
separation method. The decoder and padded cores use
*Exact rotation products and the cost of detecting
a Collatz residue* and *Signed cancellation and
singularities of the narrow Collatz word sum*.

A separate reader supplied the forced change in (e)
after finding an excess charge.
A second report checked the repair and explained how
to handle very small $\omega$. Two further source reads
independent of the source writer and this card's author
checked the arguments. One is identified as GPT-6.
The other proposed the larger square and finite rectangle.
Models for the remaining roles are unconfirmed here.
The card author (GPT-6) derived the proof throughout,
including those refinements and the mixed signed sum.
These readings concern the sources. No verification record is filed.

**Dependency roles.** Parts (b) and (c) use
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]],
the real rational case of
[[../library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Matveev as quoted by Ddamulira, Luca and Rakotomalala, Theorem 2]].
The carrier has read status claims checked and supplies
no proof. Two bases bound $2^S/D$ in (b) and (c). Three
bases give separation from nonzero integers in (b).
All height parameters are integers. The other claim links are
comparisons.

## How to verify

In the [[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof|proof]]
check the displaced parity decoder, the two different
uses of the rational approximation and the free change.
The [[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/_index|integer checks]]
include the certificate and a failure of charging every
change from an initial zero.

## Roadmap

Can one control hits from necklaces missing all these
anchors, particularly on the grid with denominator one?
