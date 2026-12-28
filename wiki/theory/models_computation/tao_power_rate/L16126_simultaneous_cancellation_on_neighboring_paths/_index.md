---
name: theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths
desc: |
  Bound cancellation in every word starting before a
  low visit and ending by a polynomial in the bit length.
  For logarithmically many selected words one random
  residue gives the joint law up to small absolute error,
  assuming the rational Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16126
statement: |
  On positive integers halve evens and send odd y to
  (3y+b(y))/2, b=1 everywhere or b=35 at 1201 alone
  and 1 elsewhere. Take x uniform on integers in [X,2X),
  B=log_2 X, y_(a,t) the site at date t from x+a for
  a=0,1, J_(a,t) its prior odd count and H_a(W) the
  first t with y_(a,t)<=W (infinity on failure). A block
  on one row from t to u>t has length l=u-t, odd count k and odd
  positions s_i from zero in increasing order, 1<=i<=k.
  Set D=abs(2^l-3^k), C=sum_i 3^(k-i) 2^s_i and
  F=sum_i (b(y_(a,t+s_i))-1) 3^(k-i) 2^s_i.
  Use G=gcd(D,C) or gcd(D,C+F).
  Fix A>0 and c>=2. There are d,M>0 with K=B^d,
  Z=exp(M (ln B)^2/ln ln B) such that outside probability
  O(B^(-A)) both rows have H_a(K)<=8B and all blocks
  with t<H_a(Z^4), u<=B^c have both G<=Z. Their words
  are primitive if l>2 log_2 Z. For any prescribed odd
  D*>0 with ln D*<=B^(4c), simultaneously for either
  row a' and t<H_a(Z^4), 0<=u<=B^c,
  gcd(D*,y_(a,t)-y_(a',u))<=Z unless the sites agree
  and u<H_a'(K). The exceptional set can depend on D*.
  Additionally assume the finite-place rational Subspace
  Theorem at infinity, 2 and 3. Fix 0<rho<1 and L>0.
  Record U=x mod 2^j for integer 0<=j<=B^rho, and E
  giving both entry dates, sites and counts through K
  by 8B, missing on failure. From U,E select at most
  L ln B tests G deterministically, each with t<=j,
  H_a(K)<=u<=B^c on a recorded row and k>=1.
  The joint law of U,E and these G has total variation
  distance O(B^(-A)) from keeping U,E and using one fresh
  uniform residue v modulo the lcm of the selected D.
  Compute G as gcd(D,y_(a,t)(v)-y_(a,u)+2^(-l) F)
  for C, omitting the F term for C+F, reducing modulo D.
  Here y_(a,t)(v) evaluates the actual affine prefix on
  v+a, with late sites and F fixed by the records.
  Constants are uniform in D*, j and the selection rule.
  Put N=floor(B/(1-(log_2 3)/2)). For the two full
  words ending at the first date with odd count N,
  fix one choice of carry per row. For every event S
  read from E the probability of S with both G equal to
  one is at least (ln B)^(-C1) Pr(S)-O(B^(-A)) for
  an absolute C1. [map: shortcut T and one modified odd step]
status: proved
tier: 0
depends_on: [L15409]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_proof|_proof]]: Bound the number of starts giving each tilted record.
Count congruences on early differences or against a late
fixed site. For the joint law retain small prime powers
together and expand in the sparse remaining prime hits.

[[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence/_index|evidence/]]: Compare both carries to endpoint divisibility on both
maps. Enumerate common residues with coincident and
distinct roots. Check repeated words, one edited lap,
and the truncation of a finite subset expansion.

***

**For almost all neighboring starts, every long enough word
starting before a low visit has little cancellation, even
when it ends much later. One common residue describes the
joint cancellation of selected words.**

## Statement

On positive integers halve evens and send odd $y$ to
$(3y+b(y))/2$. Take either $b=1$ everywhere, or $b=35$
at $1201$ and one elsewhere. Use the same rule on both
rows. Take $x$ uniform on the integers in $[X,2X)$,
$B=\log_2 X$, and $X\to\infty$. From $x+a$, $a=0,1$,
write $y_{a,t}$ for the site at date $t$, $J_{a,t}$ for
the number of prior odd departures, and
$H_a(W)=\inf\{t\ge0:y_{a,t}\le W\}$, with value infinity
on failure.

For a block on row $a$ of steps from $t$ up to but excluding
$u>t$, put $l=u-t$, $k=J_{a,u}-J_{a,t}$. Index its odd
departures by $1\le i\le k$, at positions $s_i$ starting
from zero for the first place of the block. Set
$$
 \begin{aligned}
 D&=|2^l-3^k|,\quad C=\sum_{i=1}^k 3^{k-i}2^{s_i},\\
 F&=\sum_{i=1}^k(b(y_{a,t+s_i})-1)3^{k-i}2^{s_i}.
 \end{aligned}
$$
Use $G=\gcd(D,C)$ for the ordinary carry on the given
parity word or $G=\gcd(D,C+F)$ for its actual carry.

### All blocks

Fix $A>0$, $c\ge2$. There exist positive constants
$d=d(A)$ and $M=M(A,c)$ giving
$$
 K=B^d,\qquad Z=\exp\left(M\frac{(\ln B)^2}{\ln\ln B}\right).
$$
Prescribe any positive odd integer $D_*$ with
$\ln D_*\le B^{4c}$. Outside probability $O_{A,c}(B^{-A})$
the following hold simultaneously.

* Both rows enter through $K$ by date $8B$.
* For every block with $t<H_a(Z^4)$ and $u\le B^c$ both
  choices give $G\le Z$. If $l>2\log_2 Z$ the parity
  word is primitive, meaning it is no proper power.
* For either $a,a'\in\{0,1\}$, $0\le t<H_a(Z^4)$, and
  $0\le u\le B^c$, the greatest common divisor of $D_*$
  and $y_{a,t}-y_{a',u}$ is at most $Z$, unless the sites
  coincide and $u<H_{a'}(K)$.

The constant is uniform in $D_*$. The exceptional set
may depend on it.

### Selected blocks

For this part assume the finite-place rational Subspace
Theorem at infinity, two, and three. Fix $0<\rho<1$, $L>0$,
and an integer $0\le j\le B^\rho$ that may vary with $X$.
Record $U=x\bmod 2^j$ and the pair $E$ of dates, sites,
and odd counts at first entry through $K$ by date $8B$,
with a missing symbol on either failure.

Using only $(U,E)$, choose at most $L\ln B$ tests of $G$
by any deterministic rule. Each specifies a row with
recorded entry, a block with $t\le j$,
$H_a(K)\le u\le B^c$, $k\ge1$, and one of the two carries.
The joint law of $(U,E)$ and the selected values of $G$
is within $O_{A,c,\rho,L}(B^{-A})$ in total variation
of the following law, uniformly in $j$ and the rule.

Draw $(U,E)$ with its actual law. Draw one fresh uniform
residue $v$ modulo the least common multiple of the selected
$D$, using modulus one for an empty list. Write $y_{a,t}(v)$
for the affine branch of the actual prefix applied to
$v+a$, reducing modulo $D$. For each test return
$$
 \begin{cases}
 \gcd(D,y_{a,t}(v)-y_{a,u}+2^{-l}F)&\text{for }C,\\
 \gcd(D,y_{a,t}(v)-y_{a,u})&\text{for }C+F .
 \end{cases}                                                      \tag{1}
$$
The inverse is taken modulo $D$. The late sites and $F$
stay fixed at their recorded or implied values.

Put $N=\lfloor B/(1-(\log_2 3)/2)\rfloor$. Take the
full word from date zero on each row, ending at the
first date with odd count $N$. Fix a choice of carry on
each. There is an absolute $C_1$ such that for every
event $S$ read from $E$,
$
 \Pr(S,\ G_0=G_1=1)\ge
 (\ln B)^{-C_1}\Pr(S)-O_{A,c}(B^{-A}),                          \tag{2}
$
where $G_a$ is the chosen test on row $a$.

## What it says

For the ordinary shortcut map the rational periodic point
of the block has reduced denominator $D/\gcd(D,C)$ by the
affine fixed point equation. The bound covers all the blocks
at once, across both first entries and well beyond. The
joint comparison also retains shared prime powers across
the rows. Two tests at the same prime can have identical
roots or different ones.

## What it does not give

The error compares joint laws in absolute probability.
It need not be small relative to the mass of each entry
record. Neither assertion controls arbitrary blocks starting
after entry. The comparison for the modified rule makes
no assertion that its periodic orbits are ordinary ones.

## What was on file and what is new

[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418]]
studies a uniform fixed-weight word with prefix restrictions.
[[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]]
compares polynomial relations through a first descent.
[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]]
separates prime factors at sites through entry. Here the
sample consists of actual neighboring starts, the later
endpoint may lie beyond the first low site, and both rows
use the same residue in the joint law.

**The search behind "new".** The comparison covers the
claim ledger, the cancellation claims for parity words,
and the results on prime divisors and delayed readings.
No outside priority is asserted.

## Standing

Author-recorded. A working argument supplied the simultaneous
sieve and the comparison with one random residue. The card
author (GPT-6) reconstructed the record bound, excluded
repeated sites before entry at all lengths, and derived
the comparison by inclusion and exclusion. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
supplies only the fixed-list odd-class comparison on its
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|page on residue erasure]],
used for two slopes one and a prescribed binary prefix.
It assumes the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals at infinity, two, and three, in fixed
dimensions at least two with coordinate forms except for
one sum at two and $\epsilon=1/12$. The library checked
the statement. The published proof was not rederived.
The all-block bound has no such assumption.

## How to verify

In the [proof](_proof.md), check the order of the
parameters, the different treatments of equal sites and
late sites, and the truncation of the residue comparison.
The [finite checks](evidence/_index.md) compare carry
identities and joint divisibility counts.

## Roadmap

The missing step for a sieve on whole late trajectories
is to control their words beginning after entry. Those
words are determined by $E$ and have no free initial
residue in (1).
