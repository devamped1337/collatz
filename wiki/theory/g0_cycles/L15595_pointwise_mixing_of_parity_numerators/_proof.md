---
name: theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof
desc: |
  Average over local permutations, compare their contraction
  with a code for the entering fraction, and sum the frequencies
  by separating one deterministic block.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof

***

Use the notation of the [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_index|statement]].
Write $\lg$ for binary logarithms. Multiplication by $u$
permutes the nonzero frequencies and $v$ changes only
the phase. It suffices to use $Y=N(w)$. First allow
proper powers.

## 1. Sampling with the prescribed totals

Read $B_i=w_{n-1-i}$ from right to left. In I use
independent bits of mean $t=k/n$ and accept the
prescribed weight. For unrestricted weight use $t=1/2$
and omit this check. In II start with a fair bit and use
the transition matrix
$$
 P=\begin{pmatrix}1-x&x\\y&1-y\end{pmatrix},
 \qquad x=m/(n-k),\qquad y=m/k.
$$
Accept only the specified totals and multiply the
acceptance probability by $P_{B_{n-1},B_0}$. In both
cases enforce the endpoint conditions at acceptance.
Reversing the bits preserves the cyclic transition
counts because the two off-diagonal counts coincide.
Each accepted law is uniform since every admissible
word has the same probability including the closing
factor.

Acceptance costs a factor at most $O(n^{r-1})$ with
$r$ from the statement. A binomial variable with integral
mean has a mode there by the ratio of successive masses.
At least $3/4$ of its mass lies within $\sqrt n$ of that
mean if its length is at most $n$, by variance. Thus
each such mode costs at most $O(\sqrt n)$. In I the
conditional probability of the pins is bounded below
by an absolute positive constant by sampling without
replacement, or by independence in the unrestricted case.
In II the unpinned number of words is
$$
 \frac n m {k-1\choose m-1}{n-k-1\choose m-1}
 =\frac{nm}{k(n-k)}{k\choose m}{n-k\choose m}.
$$
Indeed mark one of the $m$ starts of runs of ones and
use positive compositions of the two totals. Multiply
by half the circular transition product to get half
the last prefactor times two binomial mode probabilities.
Both $k/n=x/(x+y)$ and $1-k/n$ are at least $1/4$ and
the prefactor is bounded below. By rotation symmetry
the proportion with a specified pair of endpoint bits is
the corresponding edge count divided by $n$, at least
$1/16$. This proves the cost bound.

## 2. Permutations inside a block

For $1\le f<d$ use centered fractions of denominator $d$,
writing brackets for reduction to $(-1/2,1/2)$. Set
$$
 y_0=[2^{n-2}f/d],\qquad
 y_{i+1}=[2^{-1}3^{B_i} y_i],\qquad
 \kappa_i=2y_{i+1}-3^{B_i}y_i.
$$
Here division by two acts on the numerator modulo $d$.
Each $y_i$ is nonzero and each $\kappa_i$ is integral,
of absolute value at most one for bit zero and two
for bit one. Write $b=\lceil\lg d\rceil$. Any $b$
consecutive edges include a nonzero correction, since
otherwise $2^b$ divides a nonzero starting numerator
of absolute value below $d/2$.

In a deterministic block of $T\ge9$ bits relabel the
sites locally from 0, carrying in the actual phase. Let
$K$ count nonzero corrections including the outgoing edge.
Use these parameters, with $p,q$ conjugate.
$$
\begin{array}{c|ccccccc}
 & a & s & \tau & p & q & \mu & g\\ \hline
 \mathrm I &4&4&127/1000&7/6&7&33/500&6\\
 \mathrm {II}&6&7&27/250&11/10&11&7/250&8
\end{array}
$$
Start at $i=1$, continuing while $i\le T-a-1$.
For $|y_i|<\tau$ advance one site. Otherwise test the
next $a$ bits beginning at $i$, then advance $s$ sites.

* In I partition these bits by weight.
* In II retain the entering bit $B_{i-1}$, draw the
  six bits and the following bit $B_{i+6}$, and group
  by that following bit, six-bit weight and the four
  counts of transitions across the seven edges from
  $B_{i-1}$ to $B_{i+6}$.

In either law the members of a class $C$ have equal
conditional probability. All choices in the class have
the same phase after the step of $s$ sites and in II
the same last bit. Thus the complete partition of the
sample by test positions, classes and unchanged bits
has product fibers, each uniform. Both block endpoints,
all required totals, the pins and closing probability are
unchanged. Blocks may be concatenated, leaving leftover
bits alone.

The part of $fN/d$ from a tested string $A$ in its
original chronological order equals $u_i N(A)$ modulo one,
where $2^{a-2}u_i=y_i$ in the subgroup of fractions
with denominator $d$ modulo one. Indeed the first weight
in the string is $2^{n-i-a}$ times the power of three
from the $i$ already read bits, using global indices.
The contribution from bits further to the left uses
only the weight of $A$. The absolute factor after
averaging within $C$ is therefore
$$
 Q_C=\left||C|^{-1}\sum_{A\in C} e(u_i N(A))\right|.
$$
Write $Q$ for the product in a block. After this averaging
one may discard the acceptance test in absolute value.
The absolute conditional Fourier coefficient is bounded
by $O(n^{r-1})$ times the unconditioned expectation of
the product of the $Q$ over the blocks.

Put $y_*=(1-3\tau)/2$. At a test charge $G=s$ if
$|y_i|\le y_*$ and $G=s+1$ otherwise. The next $s$
outgoing edges can be charged to the test. If the
incoming edge is uncovered and internal, its preceding
site was skipped for small phase. Then $|\kappa_{i-1}|<
2y_*+3\tau=1$ in the first zone. Any uncharged edge
between two small phases also has zero correction since
$5\tau<1$. Edge zero and edges from $T-a-1$ onwards
cost at most $a+2=g$ more. Consequently
$$
                 K\le g+\sum_{\rm tests}G .
$$

The [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/_index|rational certificate]]
proves for every entering phase in the indicated zone
and every allowed parameter and entering bit that
$\mathbb E(Q_C^p\mid\text{past})\le 2^{-p\mu G}$.
The test decision and $G$ use only the past.
Successive conditioning, with factor one on skips, gives
$$
                 \mathbb E(Q^p 2^{p\mu K})\le 2^{gp\mu}.       \tag{3}
$$
This argument does not require $K$ to be constant on
the classes. As a first consequence use the whole word
as one block and $K\ge\lfloor n/b\rfloor$. The sum
in (1) is at most
$$
        O(n^{r-1})\,2^{b+g\mu-\mu\lfloor n/b\rfloor}.          \tag{4}
$$

## 3. Summing over the entering phases

For $b>2^{155}$ set
$$
 \Delta=\lfloor b/\lceil\lg b\rceil\rfloor,\quad
 C=b+\Delta,\quad L=C+\lceil(\lg b)/2\rceil+4,\quad
 R=\lfloor n/L\rfloor,\quad w_*=\lg(\Delta+2)-155.
$$
Use $R$ consecutive blocks of length $L$.
The [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding|encoding argument]]
supplies a nonnegative cost $W$ in each block with
$$
 W\ge w_*,\qquad \sum_{y}2^{-32W(y)}\le1,\qquad
             \mathbb E 2^{q\delta W-q\mu K}\le1.              \tag{5}
$$
The sum is over nonzero entering phases for **fixed**
block bits. The expectation is over bits for each
fixed phase and either initial law allowed by §1, including
conditioning on the preceding bit. The lower bound need
not be positive. By (3), (5) and Hölder,
$$
                \mathbb E[Q2^{\delta W}]\le2^{g\mu}.          \tag{6}
$$

Suppose $\delta(R-1)\ge32$. For fixed bits and frequency,
the arithmetic-geometric mean inequality gives
$$
 \prod_i Q_i \le \frac1R\sum_{j=1}^R
        2^{-\delta(R-1)W_j}\prod_{i\ne j}(Q_i2^{\delta W_i}).
$$
Indeed the geometric mean on the right is
$(\prod_i Q_i)^{1-1/R}$. For fixed $j$, integrate all
later blocks by (6). Dominate the law of block $j$
by giving unit mass to either first bit, then using
the usual transitions or independent bits. This has
total mass two and does not depend on earlier blocks.

For each fixed string in block $j$ split the earlier
bits according to their total weight, at most $n+1$
choices. Given that weight the map from $f$ to the
entering phase of $j$ is a fixed permutation in numerator
coordinates since its multiplier is a product of units.
At fixed frequency and guessed weight, replace $W_j$
by the cost for that guess, then discard the weight
indicator. The earlier product now integrates by (6)
at this frequency. Sum over frequencies using the first
two bounds of (5). With the acceptance cost this gives
$$
 \sum_{f=1}^{d-1}|\mathbb E_{\rm accepted} e(fN/d)|
 \ll n^r 2^{g\mu(R-1)-(\delta(R-1)-32)w_*}.                  \tag{7}
$$
No integration of a preceding block used a frequency
chosen from the bits of that block.

## 4. Ranges and restrictions

For $b\le n^{1/3}$ use (4), giving exponentially small
error in $n^{2/3}$. Otherwise $w_*\ge(\lg n)/4$ eventually.
Through $b\le n^{1-\xi}$ for any fixed $0<\xi<1/2$
we have $R\gg n^\xi$ and (7) saves every fixed power.
Above this range, through $b\le cn+1$,
$$
 R-1\ge1/c-2-o(1),\qquad
 w_*\ge(1-\xi-o(1))\lg n .
$$
In particular $\delta(R-1)>32$ by the strict assumption
on $c$. The exponent in (7) decreases with $R$ for
large $n$, so the upper limit of the log bound divided
by $\lg n$ is at most
$$
             r-(1-\xi)(\delta(1/c-2)-32).
$$
Choose $\xi$ sufficiently small to make this less than
$-A$. This gives $o(n^{-A})$. At $A=100$ the required
reciprocals $(A+r+32)/\delta+2$ are below 44745 and
105863 respectively.

The accepted set contains $\gg n^{1-r}2^{4n/5}$ words.
Indeed each word before acceptance with its closing
factor has mass at most $2^{-4n/5}$. In I this follows
from the binary entropy at the prescribed mean, or
directly for the fair law. In II the circular product
has negative binary log $(n-k)H_2(x)+kH_2(y)$, where
$H_2$ is binary entropy. Use concavity and
$H_2(1/4)>4/5$, which follows from $3^5<2^8$.
There are at most $n2^{n/2}$ proper repetitions. Removing
them from the law therefore changes the sum in (1)
by at most $O(d n^r 2^{-3n/10})$, negligible in every
stated range. Fourier inversion gives the pointwise
bound and summation over residues gives (2).
For left rotation $\sigma$,
$$
      2N(\sigma w)=3^{w_0}N(w)+w_0D .
$$
Hence $\gcd(N(w),d)$ is invariant for $d\mid |D|$.
Every primitive orbit has exactly $n$ distinct rotations,
proving the last assertion.
