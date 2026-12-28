---
name: theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals
desc: |
  At every central pair of shortcut and odd counts, strict
  first arrivals include tight groups avoiding every small
  prime factor. Under a primitive character estimate, almost
  every central pair admits groups of primes that meet on
  a lift of a specified orbit.
tags: []
sources: []
id: L15466
statement: |
  Use T(2n)=n, T(2n+1)=3n+2 on positive integers. Fix A,c>0.
  Write L=2^H/3^R for integers with abs(H-2R)<=A sqrt R.
  A strict arrival at y has T^H x=y with R odd steps,
  T^i x>2^((H-i)/16)y for 0<=i<H, and (y-zeta)L<x<yL.
  For large R, every positive y prime to three and
  2^(-c sqrt R)<=zeta<=1/4, some absolute kappa>0 gives
  >>_(A,c) zeta L/(q R^(3/2)) strict arrivals 1 mod 6 with
  all prime factors >P=2^(kappa R) in each reduced class
  mod q for q<=P coprime to six. For fixed y and k>=2
  there are >>_(A,c,y,k) zeta L/R^(k+1/2) disjoint groups
  of k strict arrivals 1 mod 6, pairwise coprime within
  groups with prime factors >2^(kappa_k R), kappa_k>0,
  of diameter O(k ln(2k)^(3/2)).
  For the prime conclusion assume (P) of the card, a smoothed
  von Mangoldt discrepancy bound summed over primitive characters
  outside multiples of at most one prime. Fix y, zeta>0 as above,
  an odd positive b prime to three, epsilon>0 and 0<eta<1.
  As Z tends to infinity take integers Z<=R<Z+sqrt Z,
  abs(H-2R)<=A sqrt R, K_0<=K<=Z^(1/10), h>=0 with h=o(Z),
  r=ceil(C ln(2K)). For absolute K_0,C and some c_1=c_1(A,y,zeta)>0,
  for all sufficiently large Z, outside at most eta Z pairs
  (R,H) there are >=L^(1-epsilon)
  disjoint groups of >=c_1 eta^2 ln K primes making strict
  arrivals, of diameter O(K ln(2K)^(3/2)). In each group
  all meet after 2r steps with r odd departures at a common
  b+2^h 3^(h+2)n for a positive integer n. Their differences
  are those of a subset of one fixed group of 2K strict
  arrivals at b with counts (r,2r) and width 1/4.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14135, L14147, L15400]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|_proof]]: Sift strict arrivals using the endpoint and count after
a short block. Translate a close group to a common path.
For primes test unions of arrival pairs in bins of
comparable starting size.

[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence/_index|evidence/]]: Check two groups of strict arrivals, the common balanced
continuations, and the character coefficients in a
finite example of the square weight.

[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|prime_weights]]: Under a primitive character estimate, compare a fixed
number of late orbit records under several sieve measures.
Keep constants uniform in the number of prime tests.

***

**Strict arrivals at the same date with the same odd count
can cluster in short intervals. The prime conclusion requires
a separate estimate on primes.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers and let
$J_i(x)$ count odd departures before date $i$. Fix $A,c>0$.
For positive integers $R,H$ in the central range put
$$
             |H-2R|\le A\sqrt R,\qquad L=2^H/3^R .
$$
Let $y$ be any positive integer prime to three. At width
$2^{-c\sqrt R}\le\zeta\le1/4$, a **strict arrival** has
$$
 \begin{gathered}
    T^H x=y,\qquad J_H(x)=R,\qquad (y-\zeta)L<x<yL,\\
    T^i x>2^{(H-i)/16}y\qquad(0\le i<H).
 \end{gathered}
$$
In particular its first entrance into $[1,y]$ is at $y$.

### 1. Excluding small prime factors

There is an absolute $\kappa>0$ such that for all sufficiently
large $R$ depending only on $A,c$, with $P=2^{\kappa R}$,
there are
$$
                 \gg_{A,c}\frac{\zeta L}{qR^{3/2}}
$$
strict arrivals congruent to one modulo six, with all prime
factors greater than $P$, in **each** reduced class modulo
$q$ for $1\le q\le P$, $(q,6)=1$.

For fixed $y$ and fixed integer $k\ge2$ one can take
$$
                   \gg_{A,c,y,k}\frac{\zeta L}{R^{k+1/2}}
$$
disjoint groups of $k$ strict arrivals congruent to one modulo
six, all prime factors greater than $2^{\kappa_k R}$ for some
$\kappa_k>0$. Within each group the starts are pairwise
coprime and have diameter $O(k(\ln(2k))^{3/2})$ with an
absolute constant. This group assertion takes $q=1$.

### 2. Prime arrivals

Assume (P) below. Fix $y$ and $0<\zeta\le1/4$, a positive
odd $b$ prime to three, $\epsilon>0$, and $0<\eta<1$. Let
$Z\to\infty$ and consider integer pairs
$$
                  Z\le R<Z+\sqrt Z,\qquad |H-2R|\le A\sqrt R .
$$
Choose integers $K,h$ depending on $Z$ with
$K_0\le K\le Z^{1/10}$ and $0\le h=o(Z)$.
Put $r=\lceil C\ln(2K)\rceil$ with absolute constants
$C,K_0$ sufficiently large.

For all sufficiently large $Z$, outside at most $\eta Z$ pairs
there are at least
$L^{1-\epsilon}$ disjoint groups of prime strict arrivals
per pair. Each group has at least
$$
                         c_1\eta^2\ln K
$$
members, with $c_1>0$ depending only on $A,y,\zeta$ and the
absolute estimate (P). Its diameter is
$O(K(\ln(2K))^{3/2})$ with an absolute constant.

For each $b,K$ one can fix $2K$ strict arrivals at $b$
with counts $(r,2r)$ in the order (odd, shortcut), at
width $1/4$. Every group is a translate of a subset of
these same starts. Its members all meet after $2r$ steps
with $r$ odd departures at a common site
$$
                      b+2^h3^{h+2}n,\qquad n\ge1 .
$$
The next $h$ departures therefore copy the parities of $b$.
Disjointness is required within a pair of counts.

### Prime hypothesis (P)

Fix smooth functions $\psi_-,\psi_+$ supported in
$[-1/10,11/10]$ with
$0\le\psi_-\le{\bf1}_{(0,1]}\le\psi_+$ and
$|\int\psi_\pm-1|\le1/100$. Assume that such a pair can be
chosen with the following property. For every sufficiently
small fixed $\beta>0$ and every sufficiently large integer
$X$ one may omit the multiples of at most one prime $p_0\ge5$
from the conductor range $q\le X^{10\beta}$. With that same
omission throughout, for $X\le Y\le X^2$,
$X^{-2\beta}\le s\le1$, $1\le u\le 3-s$, and either
$\psi=\psi_\pm$, assume
$$
 \sum_q\sum_{\chi\bmod q}^{*}
 \left|
 \sum_{a\ge1}\Lambda(a)\chi(a)
           \psi\!\left(\frac{a/Y-u}{s}\right)
       -{\bf1}_{q=1}sY\int\psi
 \right|
                         \le\frac{sY}{100}.                    \tag{P}
$$
The star selects primitive Dirichlet characters. The conductor
one term is included. Here $\Lambda(p^a)=\ln p$ for primes $p$
and integers $a\ge1$, and $\Lambda$ vanishes elsewhere.

## What it says

At every central pair and fixed $y$, the first conclusion
gives starts with a bounded number of prime factors counted
with multiplicity. At $q=1$ even $\sqrt P$ further arbitrary
primes above $P$ remove at most
$\sqrt P(\zeta L/P+1)$ candidates, negligible for the small
$\kappa$ of the proof.

Under (P), fixed large $K$ gives infinitely many intervals
of bounded length with a common first-entrance date and odd
count for $\gg_{A,y,\zeta}\ln K$ primes. Indeed there are
$(2A+o(1))Z$ pairs, so take $\eta$ smaller than $A$. When
$K\to\infty$, for every integer $M=o(\ln K)$, $M\ge1$, the
same conclusions with $M$ primes hold outside $o(Z)$ pairs.
Apply the result for each fixed $\eta$ and then let it decrease.

If $m$ is a least positive start missing one, it is odd and
$m\equiv3\bmod4$, since otherwise the first or second iterate
is smaller. Take $b=m$ if $3\nmid m$ and $b=Tm$ otherwise.
This is an odd unit. Take $y=b$ or $y=1$. Thus the same
prescribed part of the orbit of $b$ can occur on groups
going to either destination, outside $o(Z)$ pairs in the
growing case. When $b=Tm$, the common site is itself the
first iterate of $m+2^{h+1}3^{h+1}n$. This also copies the
initial step of $m$.

## What it does not give

The prime assertion gives no guarantee for an individual
prescribed pair. It does not put a prime on the forward orbit
of $b$, or give a smaller visitor to any specified site of a
hypothetical miss. The fixed starts whose differences recur
need not be prime. The estimate (P) remains an assumption.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]]
counts arrivals at a fixed target allowing earlier visits.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives a uniform lower count with the strict height condition.
Here small prime factors are excluded while retaining the
exact counts and a short starting interval. The prime result
uses a square weight on several forms. Applying an absolute
$o(1)$ comparison to one pair of counts with vanishing mass
would not suffice.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown pages were searched for prime
ancestors, prime first arrivals, prime clusters, pairwise
coprime ancestors, synchronized primes, $2^H/3^R$, prime
starts, Maynard, and log-free density. No matching count of
these groups or source for (P) was found there. No outside
literature search was made.

## Standing

Recorded at tier 0. Part 2 is an implication under (P).
An Astra working text gave the sieves, the shift of the
inverse words, and the use of unions of central pairs.
An Astra reader independent of the writer and card author
checked these arguments under the source inputs.
The card author read these arguments in full and derived
the proof below, including the shrinking-width count,
the comparison in the free variable, and the form with
separate $b$ and $y$. The source's suggested analytic route
to (P) was read but its external zero estimates were not
checked. No independent verification record is filed.

**Dependency roles.** The
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
construction supplies the strict count before sifting.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
controls the state and count on odd residue classes, both
for sifting and for fixing the common continuation.
For Part 2,
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the cost of short translations.
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]
supplies its bilinear estimate and finite approximation,
neither of which uses its short-interval prime hypothesis.
All these inputs are at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|proof]],
check the width after changing the last gap, the cost in
residue classes of each divisor, and the use of a union
of pairs. In the [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|weighted comparison]],
check the normalization of each primitive character before
taking absolute values and the uniformity in the number of
forms. The [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence/_index|finite checks]]
test the shift and local sieve identities.

## Roadmap

Proving (P) from checked prime estimates would discharge
the extra premise of Part 2. Passing to a single chosen
pair would also need a comparison accurate at the mass of
one such pair.
