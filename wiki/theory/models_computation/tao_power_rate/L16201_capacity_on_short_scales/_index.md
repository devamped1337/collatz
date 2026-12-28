---
name: theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales
desc: |
  For each fixed real p >= 1, the minimum
  bridge energy between separated pins with unit representatives
  grows at least as a power of the logarithm even on a
  restricted range of departures. For powers
  above one a path construction gives a unit flow. The onset
  need not be uniform in the exponent.
tags: []
sources: []
id: L16201
statement: |
  On positive integers take c in {-1,1,5,7,17}, d=abs(c), and
  S={x:gcd(x,d)=1}. Start from T_c(2n)=n and T_c(x)=(3x+c)/2
  on odd x. Allow edits only at odd departures, requiring positive
  integer outputs F(x) with F(x) in S iff x in S. Use finitely
  many edits, or for c=1 allow bounded 2F(x)-3x on edited rows
  covered by a finite set and finitely many chains of positive
  integers z with next z' >= 4z/3 and bounded 2z'-3z.
  Components identify F-paths meeting at possibly unequal dates.
  Fix two pins in distinct full components, each component
  containing a member of S prime to three. Use undirected edges.
  Either contract all F-edges and retain bridges x to 3x+c
  for positive even x<=N, or use vertices 1 through N and
  contract only internal F-edges, keeping only internal bridges.
  Keep parallel bridges with weights w=1/x and ignore loops.
  For fixed real 1<=p<infinity let C_p be the minimum sum
  of w times absolute voltage drop to power p with pins at 0
  and 1 and all other voltages free.
  (a) Set J=floor((log_2 N)/10), T=floor((log_2 J)/100),
  M=floor(2^(201T/500)),
  L_p=sqrt(M) exp(-10^6(1+p)sqrt(ln M)). Eventually
  (log_2 N)^(1/500)<=L_p<=C_p=O(sqrt(log_2 N)).
  These bounds hold also keeping only bridges with x in S
  and 2^(M/2-4)<=x<2^(2J+6), with contractions unchanged.
  (b) On either finite active graph with connected pins, C_1
  equals the minimum cut weight. For p>1 and p'=p/(p-1),
  C_p^(-1/(p-1)) is the minimum sum w^(1-p') abs(I)^p'
  over unit flows from pin 1 to pin 0. A finite simple-path
  procedure achieves at most 2^p' times this minimum.
  (c) On S if every component there contains a member prime
  to three, every component voltage of finite total bridge
  energy is constant there. This includes the ordinary shortcut.
  [map: shortcut T_c with odd edits]
status: proved
tier: 0
depends_on: [L16200]
created: 2026-12-27T11:49:34Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_proof|_proof]]: A stopped mismatch estimate controls covariance for four coupled paths. Summing the resulting variance bounds gives capacity growth at each fixed finite exponent and a construction of flows on restricted scales.

[[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence/_index|evidence/]]: Test internal graph reduction, unit currents and finite power
bounds. Enumerate affine collisions and synchronized lifts.

***

**Even with all other voltages free, the minimum energy between
two qualifying pins is eventually at least $(\log_2 N)^{1/500}$
for each fixed finite exponent $p\ge1$.**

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

Fix two vertices in distinct full components, each component
containing some member of $\mathcal S$ prime to three. Pin
one vertex at zero and the other at one. Use either graph.

* Contract all undirected edges $\{x,Fx\}$ and retain bridges
  from positive even $x\le N$ to $3x+c$.
* Work on $[1,N]$ and contract the edges $\{x,Fx\}$ with both
  ends inside. Retain only bridges with both ends inside.

Keep parallel bridges and ignore loops. The bridge at $x$ has
weight $w_e=1/x$. For fixed real $1\le p<\infty$ let $C_p$
be the minimum of $\sum_e w_e|\nabla v_e|^p$ over all real
voltages satisfying the two pins. Here $\nabla v_e$ is tail
minus head for any orientation. Isolated free vertices can
be dropped.

**(a) Growth.** Write
$$
 J=\lfloor(\log_2 N)/10\rfloor,\quad
 T=\lfloor(\log_2 J)/100\rfloor,\quad M=\lfloor2^{201T/500}\rfloor.
$$
Here $M$ is $M_0$ in the proof. Put
$$
 \mathcal L_p=\sqrt M\exp(-10^6(1+p)\sqrt{\ln M}).
$$
Eventually for either graph,
$$
 (\log_2 N)^{1/500}\le\mathcal L_p
 \le C_p\ll_{F,p}\sqrt{\log_2 N}.
$$
The same holds if we retain only bridges with
$x\in\mathcal S$ and $2^{M/2-4}\le x<2^{2J+6}$,
leaving all contractions in place.

**(b) Duality.** When the pins are connected, $C_1$ equals
the least weight of a cut separating them. For $p>1$ put
$p'=p/(p-1)$. With divergence counting outgoing flow positively,
$$
 C_p^{-1/(p-1)}=
 \min_{\operatorname{div}I=\delta_1-\delta_0}
 \sum_e w_e^{1-p'}|I_e|^{p'}.
$$
The subscripts denote the pins. A finite procedure using
convex combinations of simple paths gives a flow of cost
at most $2^{p'}$ times this minimum. In particular the
resistance is $1/C_2$, even for the restricted graph once
the lower bound holds.

**(c) Finite energy.** Suppose every component in $\mathcal S$
contains a member prime to three. Any real function constant
on each such component with finite sum over all its bridges
at exponent $p$ is constant on $\mathcal S$. This applies to
the ordinary unedited shortcut.

## What it says

A fixed binary cut supplies an upper bound on the minimum.
The lower bound must also hold when the minimizing voltages
change with $N$. Internal connections to the pins occupy a
positive fraction of a suitable octave. The proof compares
the resulting variance with the energy of the free voltage.
For $p>2$ it controls simultaneous failures of merger for two
pairs using the same binary digits.

## What it does not give

The onset depends on the law, pins, and exponent. There is no
bound here for exponents tending to infinity. The paths may
pass through other components. The conclusion does not count
bridges directly joining the two prescribed components.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]]
assigns conductances to dynamical edges and measures resistance
within a component. Here those edges enforce equality and the
energy is on auxiliary bridges. The centered block comparison gives the
logarithmic power on restricted scales. For larger exponents
the paired survival bound controls the part of the sum where
a single merger estimate would lose too much.

**Search scope.** The comparisons here use the repository
ledger and related claim statements. They make no external
priority claim.

## Standing

Proved, tier 0. The argument comes from working notes on
component crossings and capacity. The card author derived
the stopped mismatch estimate, the second moment bound,
the summation for large powers, and the flow comparison.
No formal proof or verification record is filed.

A GPT-6.3 Astra reader independent of the source writer and
card author checked the source proof of the paired estimate,
its use with the common variance calculation and the duality
argument. The reader examined the verifier logic without
recomputing the finite networks.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|L16200]]
supplies the density of internally connected vertices,
the merger estimates, the comparison with angular variance
through exponent two, and the upper trial from a full cut.
The comparison with L15491 supplies no premise.

## How to verify

In the [proof](_proof.md) check the common stopping time
before any equality of exponents, the covariance cancellation,
the choice of scale for fixed $p$, and the termination of the
path procedure. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence/main.py
~~~

The [finite tests](evidence/_index.md) compare cuts, voltages
and flows in 16 internal graphs. The code checks edge currents
and bounds at powers 5, 6 and 12 internally. For printed
millionth floors $a,b$ at power six, the conclusion is
$a/10^6\le C_6<(b+1)/10^6$ even if $a=b$. A finite box
alone need not distinguish full components.

## Roadmap

These estimates leave a gap in the order of the minimum across
the full family of laws.
A bounded-energy separating voltage on arbitrarily large
ordinary boxes would contradict separation of the fixed pins.
