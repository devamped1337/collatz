---
name: theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks
desc: |
  The worst geometric-series deviation on freely chosen
  Thue–Morse blocks has an exact formula at every level.
  At the same bound every non-eventually-periodic word
  has a suffix tiled by those blocks. This identifies each
  restricted two-block question at 9/8 with a power radius.
tags: []
sources: []
id: L16064
statement: |
  Write mu(0)=01, mu(1)=10, A_k=mu^k(0), B_k=mu^k(1),
  and B(k) for all one-sided infinite concatenations of A_k,B_k.
  For 0<r<1 and binary w let Z_r(w)=(1-r) sum_(j>=0) w_j r^j
  and F_r(w)=sup_(n>=0) |w_n-Z_r(shift^n w)|.
  For every integer k>=0 put m=2^k, q=r^m,
  rho_k(r)=(1-(1-r)(1-2q)/(1-q) prod_(0<=i<k)(1-r^(2^i)))/2.
  This is the maximum of F_r on B(k), attained at position zero
  by B_k A_k^infinity and its complement. It decreases strictly
  in k to (1-(1-r) prod_(i>=0)(1-r^(2^i)))/2, the value on the
  Thue-Morse word starting with zero. Every binary w not eventually
  periodic with F_r(w)<=rho_k(r) has a suffix in B(k).
  Put R_k=rho_k(8/9)/8 and R_infinity=lim R_k. Fix any odd integer
  d>=1. A follower of w has M_n in (1/d)Z, M_0>1, and
  8M_(n+1)=9M_n-w_n for every n>=0. A follower of some w in B(k)
  exists iff a follower of some binary w with F_(8/9)(w)/8<=R_k
  exists. Exclusion for some k is equivalent to exclusion at some
  radius s>R_infinity. For d=1, existence at level k is also
  equivalent to some nonzero real xi having ||xi(9/8)^n||<=R_k
  for all n>=0 (nearest integer distance), and to some positive
  integer having shortcut parity word obtained from a word in B(k)
  by replacing 0 with 101 and 1 with 110.
  For k>=1, X=A_k or B_k, c_X=sum_(i<m) X_i 9^(m-1-i) 8^i,
  x_X=c_X/(9^m-8^m), h=m/2, the fixed points x_X and
  delta_k=x_(B_k)-x_(A_k)=prod_(0<=i<k-1)(9^(2^i)-8^(2^i))/(9^h+8^h)
  all have reduced denominator 9^h+8^h. Integer following of the
  blocks is equivalent to y'=(9/8)^m y-((9/8)^m-1)b, b=0 for A_k
  and 1 for B_k, with y=(N-x_(A_k))/delta_k at each block boundary
  for integer N and initial N>1. [map: shortcut T and base 9/8]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_proof|_proof]]: Pair the geometric series at even shifts and bound the odd shifts
directly. Two forbidden patterns force a pairing in the converse.
Integer rounding relates the resulting block condition to powers
of 9/8. The two periodic starts have explicit reduced denominators.

[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence/_index|evidence/]]: Compare exact series at every block phase, propagate admissible
intervals backwards at level one, and test fixed points, finite
shortcut parities, and nearest integers.

***

**At every Thue–Morse block length, the smallest radius allowing
all concatenations also forces a tiling on a suffix of every
non-eventually-periodic word within that radius.**

## Statement

Let $\mu(0)=01$, $\mu(1)=10$. For an integer $k\ge0$ put
$m=2^k$, $A_k=\mu^k(0)$, $B_k=\mu^k(1)$, and write $\mathcal B_k$
for all one-sided infinite concatenations of $A_k$ and $B_k$,
starting at a block boundary. With $\sigma$ the left shift,
$0<r<1$, and $w$ a one-sided binary word, put
$$
 Z_r(w)=(1-r)\sum_{j\ge0} w_j r^j,\qquad
 F_r(w)=\sup_{n\ge0}|w_n-Z_r(\sigma^n w)|,\qquad
 P(r)=\prod_{i\ge0}(1-r^{2^i}).
$$

**Exact radius.** For $q=r^m$ the maximum of $F_r$ on
$\mathcal B_k$ is
$$
 \rho_k(r)=\frac12-\frac{(1-r)(1-2q)}{2(1-q)}
                  \prod_{i=0}^{k-1}(1-r^{2^i}).
$$
The deviation at position zero of $B_k A_k^\infty$ and of its
complement attains the maximum. As $k$ increases the maxima
decrease strictly to $\rho_\infty(r)=(1-(1-r)P(r))/2$, the
value of $F_r$ on the Thue–Morse word beginning with zero.
If $F_r(w)\le\rho_k(r)$ and $w$ is **not eventually periodic**,
some suffix of $w$ belongs to $\mathcal B_k$.

**Followers.** Fix an odd integer $d\ge1$. Say that $w$ has
a follower if there are $M_n\in d^{-1}\mathbb Z$ with
$M_0>1$ and $8M_{n+1}=9M_n-w_n$ for all $n\ge0$. At $r=8/9$
use the radius $F_{8/9}(w)/8$ and put $R_k=\rho_k(8/9)/8$.
For each $k$ the following are equivalent.

1. Some $w\in\mathcal B_k$ has a follower.
2. Some binary word of radius at most $R_k$ has a follower.

Consequently exclusion in item 1 for some $k$ is equivalent to
excluding followers of all words of radius at most $s$ for some
$s>R_\infty=(9-P(8/9))/144$. For $d=1$ two further statements
are equivalent to items 1 and 2.

3. Some real $\xi\ne0$ satisfies
   $\|\xi(9/8)^n\|\le R_k$ for all $n\ge0$, where $\|\cdot\|$
   denotes distance to the nearest integer.
4. Some positive integer has the shortcut parity word obtained
   from a word in $\mathcal B_k$ by $0\mapsto101$, $1\mapsto110$.
   The shortcut is $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for
   odd $x$, with 1 denoting an odd step.

**Block coordinates.** For $k\ge1$, $h=m/2$, and a block
$X\in\{A_k,B_k\}$ set
$$
 c_X=\sum_{i<m} X_i 9^{m-1-i}8^i,\qquad
 x_X=\frac{c_X}{9^m-8^m},\qquad
 \delta_k=x_{B_k}-x_{A_k}
 =\frac{\prod_{0\le i<k-1}(9^{2^i}-8^{2^i})}{9^h+8^h}.
$$
The empty product is one. Both $x_X$ and $\delta_k$ have reduced
denominator $9^h+8^h$. For $d=1$ the block step
$8^m N'=9^m N-c_X$ fixes $x_X$ and becomes
$$
 y'=(9/8)^m y-\big((9/8)^m-1\big)b,\qquad
 y=\frac{N-x_{A_k}}{\delta_k},
$$
with $b=0$ for $A_k$ and $b=1$ for $B_k$. Following is equivalent
to this recurrence with $N$ integral at **every** block boundary
and the initial $N>1$.

## What it says

The first three radii are $1/9$, $89/1377$, and $59561/951345$.
The first two positive levels both exceed $1/16$. The suffix
argument works there without recovering a binary digit uniquely
from its series value. At level zero item 4 is the existence
question opposite to
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the open two-block exclusion L9960]].

## What it does not give

No level is excluded here. Excluding a fixed positive level
would address a restricted language. The proof supplies no
implication back to exclusion at level zero. A constant word
has zero deviation and no suffix in $\mathcal B_1$, so the
periodicity qualification matters. The block coordinate $y$
is confined to an affine image of the integers.

## What was on file and what is new

The [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|power comparison in L10265]]
treats $1/9$.
[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_proof|L13746(b), Steps 2 and 3]]
force finite aligned blocks at a scale-dependent margin.
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_proof|The symbolic bound in L13753(a3)]]
gives $89/1377$ and allows free blocks above the limiting radius.
Here the maximum and the suffix implication meet at the same
explicit value for **each** level and every $0<r<1$.

The comparison uses the ledger and the indicated arguments.
[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|The library digest of Dubickas, Theorems 3 and 4]]
records the related limit-point and series estimates. The
comparison is contextual and makes no claim of outside priority.

## Standing

Author-recorded by GPT-6. A working argument proposed the
radius and block comparison. A separate source reader derived
the exact all-level maximum, the forbidden patterns, and the
reduced denominator. The source reader's model and isolation
are unconfirmed. The GPT-6 card author derived the full argument
here, including the power comparison. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The proof establishes the geometric bounds,
rounding, and shortcut correspondence directly. The earlier claims
and the library digest provide context only.

## How to verify

In the [proof](_proof.md) check the odd starting positions, the
strict gap in (2), and the passage from a suffix to a new start.
Check both directions of the rounding argument and integrality
inside every block. The [finite checks](evidence/_index.md)
compare exact radii, test the pairing, and check the block maps.

## Roadmap

For any fixed $k\ge1$, excluding a follower of the two free
blocks would give the corresponding strict power exceedance.
That exclusion remains open.
