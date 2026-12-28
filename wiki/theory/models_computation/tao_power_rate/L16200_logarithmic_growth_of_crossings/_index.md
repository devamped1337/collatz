---
name: theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings
desc: |
  For binary cuts separating components with suitable unit
  representatives, the reciprocal mass of even crossings grows
  at least as a power of the logarithm. The two
  directions differ by a convergent amount. Separation for the
  ordinary hitting cut remains open.
tags: []
sources: []
id: L16200
statement: |
  On positive integers take c in {-1,1,5,7,17}, d=abs(c), and
  S={x:gcd(x,d)=1}. Start from T_c(2n)=n and T_c(x)=(3x+c)/2
  on odd x. Allow edits only at odd departures, requiring positive
  integer outputs F(x) with F(x) in S iff x in S. Use finitely
  many edits, or for c=1 allow bounded 2F(x)-3x on edited rows
  covered by a finite set and finitely many chains of positive
  integers z with next z' >= 4z/3 and bounded 2z'-3z.
  Components identify F-paths meeting at possibly unequal dates.
  Let f be constant on components with values in {0,1}. Put
  D(x)=f(3x+c)-f(x), E(N)=sum over even x<=N of abs(D(x))/x.
  (a) E(N)=O(sqrt(log_2 N)). The masses of the terms with
  D(x)=1 and -1 equal E(N)/2 plus and minus L/2 respectively,
  up to o(1), for a finite L.
  (b) Suppose each label occurs at a member of S prime to three.
  Set J=floor((log_2 N)/10), T=floor((log_2 J)/100),
  M=floor(2^(201T/500)).
  Eventually, even restricting the sum to x in S with
  2^(M/2-4)<=x<2^(2J+6), its value is at least
  sqrt(M) exp(-2*10^6 sqrt(ln M)) >= (log_2 N)^(1/500).
  [map: shortcut T_c with odd edits]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:49:34Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_proof|_proof]]: Positive terminal mass forces variance. Signed sums over cells with a common endpoint control the coarse scales, and a merger bound charges the remaining variance to even bridges.

[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/_index|evidence/]]: Check the control cycles and edited rows, reciprocal crossing masses,
parity masks, signed group sums and the rotation polynomial.

***

**If both labels occur at units prime to three, the harmonic
mass of even bridges across the cut eventually exceeds $(\log_2 N)^{1/500}$.**

## Statement

On positive integers take $c\in\{-1,1,5,7,17\}$, $d=|c|$,
and $\mathcal S=\{x\ge1:\gcd(x,d)=1\}$. Start with $T_c(2n)=n$
and $T_c(x)=(3x+c)/2$ for odd $x$. The actual map $F$ may
change finitely many odd departures. All outputs must be
positive integers, with $Fx\in\mathcal S$ exactly when
$x\in\mathcal S$.

For $c=1$ we also allow infinitely many odd edits. Require
$2Fx-3x$ bounded on the edited rows and cover those rows by
a finite set and finitely many sequences of positive integers
with $z_{i+1}\ge4z_i/3$ and bounded $2z_{i+1}-3z_i$.
Two starts are in the same component if their forward
$F$-paths meet, possibly at different times.

Let $f$ be a binary label constant on each component.
Keep the bridges of the base law even at edited rows. Write
$$
 D(x)=f(3x+c)-f(x),\qquad
 E(N)=\sum_{\substack{1\le x\le N\\2\mid x}}\frac{|D(x)|}{x}.
$$

**(a) Directions.** We have $E(N)\ll_F\sqrt{\log_2 N}$ as
$N\to\infty$. For some finite real $L$ depending on the label
and law, the two masses satisfy
$$
 \sum_{\substack{1\le x\le N,\ 2\mid x\\D(x)=\pm1}}\frac1x
 =\frac{E(N)\pm L}{2}+o(1).
$$
Here $L$ is the limit of the signed sum over even departures
in increasing order.

**(b) Growth.** Suppose each label occurs at a member of
$\mathcal S$ prime to three. Put
$$
 J=\lfloor(\log_2 N)/10\rfloor,\qquad
 T=\lfloor(\log_2 J)/100\rfloor,\quad M=\lfloor2^{201T/500}\rfloor.
$$
For all sufficiently large $N$,
$$
 \sum_{\substack{x\in\mathcal S,\ 2\mid x\\
                  2^{M/2-4}\le x<2^{2J+6}}}\frac{|D(x)|}{x}
 \ge\sqrt M\exp(-2\cdot10^6\sqrt{\ln M})
 \ge(\log_2 N)^{1/500}.
$$
Here $M$ denotes $M_0$ in the proof. The onset can depend on the law and the two witnesses.

## What it says

For the ordinary shortcut, the complement of the basin of
one qualifies if nonempty. Each path reaches an odd departure
and its output is prime to three. When $d>1$, a cut on the
numerator lattice $\mathcal S$ can be extended by zero outside
it. Separating by divisibility by $d$ alone gives zero energy.

Two examples for $c=1$ start at an odd integer above nine
prime to three. On a chain take the odd one of $(3x\pm1)/2$.
Alternatively fix a positive integer $Q$ divisible by three,
put $s=v_2(Q)$, and start in the class $-1\bmod 2^{s+1}$.
Choose $T_1 x$ or $T_1 x+Q$ to keep that class. Exactly one
choice works because $T_1 x+1=3(x+1)/2$. Both rules preserve
coprimality to three and force growth. Use the ordinary law
elsewhere. With compatible chains and finite links, the
hitting cut qualifies if one returns to itself and an escaping
chain survives. For $c=7$ the unedited path from one goes to
the cycle of five without returning to one. Making one fixed
preserves the first-hit labels and separates those components
in the edited graph.

Other separated pins include $1,5$ for $c=-1$, $1,19$ for
$c=5$, and $1,25$ for $c=17$. The latter two use numerator
heights on their respective unit lattices. For $c=1$ the
single edits $445\mapsto664$ and $445\mapsto656$ each
separate 445 from one. They define two different maps.
Fixing $10^{12}+3$ instead separates it from one.

## What it does not give

There is no numerical onset for (b). The estimates leave a
gap between the two orders and do not separate crossings caused
by extra cycles from those caused by escape. They do not apply
to the slope-five rule. Its fair log drift has the wrong sign.

## What was on file and what is new

For $c=1$ with only finite edits and a fixed label of
positive variance, the two directional estimates in
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|L15549, pairs §1]]
apply to $m,9m+2$. They already give square-root order
after summing by octaves.

For $c=1$ we have $D(2m)=f(9m+2)-f(m)$ unless $6m+1$ is
edited. The exceptions have finite reciprocal mass. Under the
finite-place rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]]
gives the square-root order for a fixed binary cut with positive
variance. Apply its relative estimate to $m,9m+2$ with the edits
as the sparse exceptional set, then sum by octaves.
The argument here treats all the listed coefficients and edits.
It subtracts a common value on each block before grouping by
count and endpoint. After conditioning on the low bits, a
merger estimate still saves an inverse square root of the
resolution. This allows a power of the logarithm in the
lower bound even after dropping bridges below the specified range.

**Search scope.** The comparisons here use the repository
ledger and related claim statements. They make no external
priority claim.

## Standing

Proved, tier 0. The statement and argument come from working
notes on component crossings and capacity. The card author
derived the residue and density estimates, the conditional merger
and rotation estimates, and the lower bound from
centered groups. The finite tables are separate evidence.
No formal proof or verification record is filed.

A GPT-6.3 Astra reader independent of the source writer and
card author checked the working argument, including the
common entropy, record and projection estimates. The reader
inspected the integer comparisons for the rotation bound
without replaying the tables. The reading covers the source
argument, with the finite controls taken separately.

**Dependency roles.** None. The comparisons to L15458 and
L15549 supply no premise.

## How to verify

In the [proof](_proof.md) check the deletion of edited paths
at a pinned vertex, the centered signed dilation average
before taking absolute values, and the restricted range of
departures.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/main.py
~~~

The [finite tests](evidence/_index.md) check examples of
crossings, rotation bounds, failure masks and signed groups
at both count thresholds. These examples do not prove the
asymptotic cancellation.

## Roadmap

The proof leaves the matching lower rate for the whole
family open. To exclude a nontrivial ordinary hitting cut by
this argument, one still needs an incompatible upper bound along unbounded cutoffs.
