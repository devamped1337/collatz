---
name: theory/models_computation/L16007_hidden_bit_classification
desc: |
  Hide one bit of the binary quotient by an odd modulus.
  For modulus one the supremal odd fraction on high closed
  walks is explicit at left digits 2 through 12. Every fixed
  right index gives limiting log slope zero. Joining unequal
  witnesses can create positive returns absent from the
  physical graph.
tags: []
sources: []
id: L16007
statement: |
  Use T(x)=(3^e x+e)/2 on positive integers, e=x mod 2,
  and binary logs. Fix odd r>=1. In shell h given by
  r 2^h<=x<r 2^(h+1), pair x with x+(-1)^floor(x/m)m
  where m=r 2^b, 0<=b<h integral. This hides right index
  b or left digit k=h+1-b of floor(x/r). Use singletons
  elsewhere. Each arrow x->T(x) keeps its endpoints. At
  each join, including closure, choose either representative
  of the arrival cell. A switch changes the integer there.
  In nonempty closed walks with s arrows and p odd departures
  use rho=p/s, mean log slope lambda=rho log 3-1. Cutoffs
  require all departures and arrivals in the indicated shells.
  Use supremum -infinity on empty sets and decreasing limits
  of suprema as cutoffs increase.
  (a) At fixed left digits k=2,...,12 and cutoff b>=B>=t
  the following P bound rho for every r, in order:
   P=1,2/3,2/3,9/14,7/11,33/52,19/30,12/19,12/19,166/263,65/103,
   t=0,0,0,2,0,6,0,0,0,2,0.
  They are suprema respectively for r a power of 3 including 1,
  all r, all r, 118985033 not dividing r, all r,
  2603061983 not dividing r, r prime to 458651*10749976990892077,
  7153 not dividing r or r prime to 131*8059,
  119419368919 not dividing r, r prime to (3^166-2^263)/7,
  r prime to (3^65-2^103)/2045. At digit 2 no r attains
  fraction 1. Each later stated equality is attained
  arbitrarily high with respective lengths 9,87,14 or 28,
  11,52,90,19 or 38,57,263,103.
  (b) For every fixed k>=2, r and B>=0, existence at
  prescribed s,p is decidable by finitely many intervals
  and power congruences as in proof section 3.1. Put
  N=2^(k-1), L=log(1+1/N), eta=log(1+1/(3Nr2^B)).
  Then -rho(L+eta)<=lambda<=rho L. As k tends to infinity
  through choices (k,r) with arbitrarily high walks, the
  limsup of N times the absolute limiting supremal mean
  is at most 1/(2 ln(2) ln(3)).
  (c) If k(h) tends to infinity, lengths above shell cutoff
  h0 tend uniformly to infinity, and the limiting supremal
  mean is zero if returns exist arbitrarily high, -infinity
  otherwise. Two adjacent shells h,h+1 with common right
  index b and 2^(h-b)>=1000(b+1) support a closed walk.
  Thus every fixed b and either rounding of h/2 give limit
  zero. For r=1 every closed walk has negative mean at b=0.
  At b=4 for each integer L>=512 there is a walk with
  all departures >=L/16 and mean at least
  log(1+1/(256L))/(7+floor(log(2L))).
  (d) For every finite list of left digits >=2 and every
  congruence class containing odd integers there is a
  subprogression of odd r giving arbitrarily high positive
  one-switch walks at each digit hidden separately. At
  k=4 length 11 works for every odd r.
  (e) For arbitrary pairs and singletons the mean is
  strictly negative after charging each switch its cell's
  log width log(max/min). With at most B switches of width
  <=L the uncharged mean is <=BL/s. Each positive simple
  circuit of cells splits into as many physical paths as
  switches. On finite supports the maximum mean with weight
  Y per switch is the upper envelope (12) of the proof,
  tending as Y tends to minus infinity to the locked maximum.
  [map: shortcut T with witnessed quotient edges]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T06:35:05Z
updated: 2026-12-27T06:38:41Z
---

# theory/models_computation/L16007_hidden_bit_classification

[[theory/models_computation/_index|..]]

[[theory/models_computation/L16007_hidden_bit_classification/_proof|_proof]]: Bound the number of shell increases by finite potentials.
Lift rational walks using simultaneous doubling, then use
parity prediction for a bit counted from the right.

[[theory/models_computation/L16007_hidden_bit_classification/evidence/_index|evidence/]]: Check the box potentials, normalized walks, doubling orbits and
one-switch examples, the right-bit blocks and the control maps.

***

**Hiding the second binary digit lets closed walks approach the
all-odd slope without attaining it. Hiding the last digit instead
forces a negative mean on every walk, with supremum zero.**
Both comparisons take modulus one.

## Statement

Use the shortcut $T(x)=(3^\epsilon x+\epsilon)/2$ on positive
integers, $\epsilon=x\bmod2$, and binary logs. Fix a positive
odd integer $r$. In shell $r2^h\le x<r2^{h+1}$ write
$x=rQ+v$, $0\le v<r$. Keep $h,v$, and all bits of $Q$ except
the one of weight $2^b$, $0\le b<h$. This pairs $x$ with
$x+(-1)^{\lfloor x/m\rfloor}m$ for $m=r2^b$. Count from the
left with leading one at digit 1, so $k=h+1-b$. From the
right the last bit has index zero. Use singleton cells outside
the specified shells, including where the index is unavailable.

Keep every physical arrow $x_i\to y_i=T(x_i)$. A closed walk
of cells requires $x_{i+1}$ in the cell of $y_i$ cyclically.
A **switch** means $x_{i+1}\ne y_i$. A **locked** walk has none.
Write $p,q$ for the odd and even departure counts. Each arrow
has duration one and slope $J_i=3^{\epsilon_i}/2$. Put
$$
 s=p+q>0,\qquad \rho=p/s,\qquad
 \lambda(C)=s^{-1}\log\prod_i J_i=\rho\log3-1 .
$$
Require all departures and arrivals to meet the shell cutoff.
Use $-\infty$ for an empty supremum. The high limit of the
supremal mean is the decreasing limit over cutoffs.

### (a) Fixed left digits

For fixed $k$ use the cutoff $h\ge k-1+B$, equivalently $b\ge B$.
For each integer $B\ge t$ the listed $P$ bounds $\rho$ for every
odd $r$. It is the supremum under the indicated condition.
The row for $k=2$ never attains 1 for any $r$. In the later
rows arbitrarily high walks attain $P$ with a length listed
in the row whenever the condition holds. No minimality of
these lengths is asserted.

| $k$ | $P$ | Length | $t$ | Sufficient condition on $r$ |
|---:|---:|---:|---:|---|
| 2 | $1$ | unbounded | 0 | $r=3^u$, $u\ge0$ |
| 3 | $2/3$ | 9 | 0 | all |
| 4 | $2/3$ | 87 | 0 | all |
| 5 | $9/14$ | 14 or 28 | 2 | $118985033\nmid r$ |
| 6 | $7/11$ | 11 | 0 | all |
| 7 | $33/52$ | 52 | 6 | $2603061983\nmid r$ |
| 8 | $19/30$ | 90 | 0 | prime to $458651\cdot10749976990892077$ |
| 9 | $12/19$ | 19 or 38 | 0 | $7153\nmid r$ or $\gcd(r,131\cdot8059)=1$ |
| 10 | $12/19$ | 57 | 0 | $119419368919\nmid r$ |
| 11 | $166/263$ | 263 | 2 | prime to $D_{11}/7$ |
| 12 | $65/103$ | 103 | 0 | prime to $D_{12}/(5\cdot409)$ |

Here $D_{11}=3^{166}-2^{263}$ and $D_{12}=3^{65}-2^{103}$.
In particular $r=1$ satisfies every condition. The corresponding
supremal log slopes $P\log3-1$ are positive, by comparing the
integer powers for each row.

### (b) Other left positions

At fixed $k\ge2$, $r$, and integer $B\ge0$, existence for
prescribed counts $s,p$ is decidable by finitely many interval
and power congruence tests in Section 3.1 of the [proof](_proof.md).
Put $N=2^{k-1}$, $L_k=\log(1+1/N)$, and
$\eta=\log(1+1/(3Nr2^B))$. Every walk at this cutoff satisfies
$$
 -\rho(L_k+\eta)\le\lambda(C)\le\rho L_k
 \qquad\text{and}\qquad
 \lambda(C)\le L_k/(\log3-L_k).
$$
Write $\lambda_{k,r}$ for the high limit. Along any sequence
with $k\to\infty$ and arbitrarily high returns at each $(k,r)$,
$$
 \limsup N|\lambda_{k,r}|\le 1/(2\ln2\,\ln3).
$$

### (c) Moving positions

If $k(h)\to\infty$, no bounded length persists as the shell
cutoff $h_0$ grows. The high limit is zero if walks exist
arbitrarily high and $-\infty$ otherwise. Two adjacent shells
$h,h+1$ with the same right index $b$ support a return within
their union whenever $2^{h-b}\ge1000(b+1)$. Thus the high
limit is zero for every fixed right index and also for either
$b(h)=\lfloor h/2\rfloor$ or $b(h)=\lceil h/2\rceil$.

For $r=1$ every closed walk has strictly negative mean when
$b=0$. When $b=4$, for each integer $L\ge512$ some closed walk
has all departures at least $L/16$ and mean at least
$$
 \frac{\log(1+1/(256L))}{7+\lfloor\log(2L)\rfloor}.
$$

### (d) One switch

For any finite list of left digits $k\ge2$, every congruence
class containing odd integers has an odd subprogression of
moduli $r$ giving positive one-switch walks arbitrarily high
at each listed digit, hidden separately. For $k=4$ length
11 works for every positive odd $r$.

### (e) Cost of a switch

For any partition into pairs and singletons, subtracting
$\log(\max C_i/\min C_i)$ from the log slope at every switch in
cell $C_i$ makes the mean strictly negative. With at most $B$
switches of log width at most $L$ the original mean is at most
$BL/s$. Every positive simple circuit of cells splits into as
many physical paths as switches. On a finite support, adding
a weight $Y$ per switch gives the maximum mean as the upper
envelope of the lines (12) in the proof. As $Y\to-\infty$
this tends to the locked maximum, including the empty case.

## What it says

The fourth digit illustrates two different effects. A single
switch suffices for positive mean. To attain the upper bound
the proof gives an 87-step construction with 30 switches.
Near the right end a zero limiting value can coexist with
opposite signs for the actual finite walks.

## What it does not give

A locked integer walk obeying the shortcut law has negative
mean even if it lies on a hypothetical additional cycle.
The cycle problem [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
and the escape problem [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
remain open. The formula for each length does not decide
the supremum over all lengths in finitely many operations.
The missing modulus classes, the optima beyond digit 12,
and existence for an arbitrary moving schedule remain outside
the classification.

## What was on file and what is new

The register comparison covered binary observations, quotient
walks, and cycle means. For example,
[[theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction/_index|L5323]]
excludes a proper weak value using fixed leading and trailing
windows and finitely many initial parity runs. Here the
observation keeps all but one quotient bit, and the result
evaluates the supremum on returns with possible changes of
representative. The fourth-digit example is included in the
same lifting calculation as the other fixed digits.

## Standing

Proved at tier 0. No independent verification is filed.

This is a transcription of a supplied argument. The card
authors derived the finite inequalities, congruence lift,
bounds, constructions, and control tests. Two source readers
using GPT-6.3 Astra were independent of the source writer and
the card author. One checked the left positions and the
two-shell argument. The other checked the right-end signs,
switches, finite supports, and controls. These were focused
readings, with no reliance on a report for a proof step.

**Dependency roles.** The proof is self-contained. L5323
serves only for comparison.

## How to verify

Read the [proof](_proof.md), especially the exact congruence
coverage and the distinction between a repeated cell and a
repeated integer. Run the full [evidence](evidence/_index.md)
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L16007_hidden_bit_classification/evidence/main.py
```

## Roadmap

No mathematical obligation remains for the stated clauses.
Determining which other fixed left digits admit arbitrarily
high returns at modulus one would extend the table.
