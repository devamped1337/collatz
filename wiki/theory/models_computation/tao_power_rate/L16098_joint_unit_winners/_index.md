---
name: theory/models_computation/tao_power_rate/L16098_joint_unit_winners
desc: |
  In an escaping component the unit with minimum cost is the
  unique unit of maximum label with positive lower frequency
  even at upper label speed 3/2. The estimate allows one
  specified type of tie with a nonunit.
tags: []
sources: []
id: L16098
statement: |
  Use the escaping levels of L15344 for the positive odd return
  S. A unit is prime to six. Write K_j for the largest unit
  label at level j, w_j for the unit minimizing 2^h x at label
  h, k_j for its label, and Lambda=limsup K_j/j. Count by U_n
  the levels 0<=j<n where w_j uniquely minimizes cost over all
  odds and either (i) uniquely maximizes label over all odds or
  (ii) has the following paired tie. The changes of k from j-2
  through j+3 are direct gaps 2,2,1,1,2. At both j-1 and j the
  respective unit winner w minimizes cost over all odds and
  the only odds with label at least its label are w and the
  nonunit w+2, tied on label. At j these begin with gaps
  1,1,2 and 2,1,1 respectively and the rank of L15344 Section
  6 is four. Then liminf U_n/n >= 3/2-Lambda+10^(-7). In
  particular the unique unit maximum and unit cost minimum
  coincide with positive lower frequency if Lambda<3/2+10^(-7).
  [map: shortcut T, odd return S]
status: proved
tier: 0
depends_on: [L15341, L15344]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16098_joint_unit_winners

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_proof|_proof]]: Count deviations from exact potential growth. Low ranks
force a short tie pattern. A long interval at the remaining
rate forces two shifted odd paths incompatible with that rate.

[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence/_index|evidence/]]: Enumerate every reverse suffix in the rank-four test.
Check rational inequalities for the density argument and
test alternating paths with shifted companions.

***

**At upper label speed $3/2$, the same unit wins uniquely
on cost and label among units on at least a fraction $10^{-7}$
of levels in the lower limit.**

## Statement

On positive odds put $g(x)=v_2(3x+1)$ and
$Sx=(3x+1)/2^{g(x)}$. A unit is prime to six. Fix a unit
$b$ escaping to infinity. Include all odds $x$ with some
$S^a b=S^d x$. Write $H_m(x)=\sum_{t<m}g(S^t x)$ starting
at $t=0$. The level of $x$ is $j=a-d$, its label is
$h=H_a(b)-H_d(x)$, and its cost is $2^h x$. Write $K_j$
for the largest unit label and $w_j$ for the unit of least
cost, with label $k_j$. A change of winner is direct if
$w_{j+1}=Sw_j$. Set
$$
 \Lambda=\limsup_{j\to\infty}K_j/j,\qquad
 P=\lim_{j\to\infty}2^{k_j}w_j/3^j,\qquad
 Z_j=P3^j2^{-k_j}-w_j .
$$

Count by $U_n$ the levels $0\le j<n$ of either type.

* The unit $w_j$ is the unique maximum of the label and the
  unique minimum of cost over all odds at that level.
* All five changes beginning at $j-2$ are direct with gaps
  $2,2,1,1,2$. At both levels $j-1,j$ the respective unit
  winner $w$ also uniquely minimizes cost over all odds, and
  the only odds with label at least its label are $w$ and
  the nonunit $w+2$, tied on label. At $j$ the two paths
  begin with gaps $1,1,2$ and $2,1,1$, respectively, and
  $7/2\le Z_j<5$.

Then
$$
 \liminf_{n\to\infty}U_n/n\ge 3/2-\Lambda+10^{-7}.
$$
In particular the two tests have the same unique winner
among units with positive lower frequency for
$\Lambda<3/2+10^{-7}$.

## What it says

In the second case the only other maximum is a multiple of
three. The estimate thus distinguishes ties that matter when
the competing sources must admit predecessors.

## What it does not give

This does not exclude paired ties or give a positive lower
frequency of full uniqueness over all odds at $\Lambda=3/2$.
It assumes an escaping component throughout.

## What was on file and what is new

L15344 gives $3-2\Lambda$ for uniqueness over all odds.
That stronger requirement has the better lower bound for
$\Lambda<3/2-10^{-7}$. The present estimate stays positive
across $3/2$ by allowing the specified tie and ruling out long
runs with too little increase in the potential.

## Standing

The statement and argument come from working notes. The card
author (GPT-6) read the full argument and reverse calculation,
derived the proof, and implemented the finite calculation from
its inequalities. The checks are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|L15344]]
gives the escaping levels, the transition and phase estimates,
and the rank potential. The local comparison uses the integer
calculation and the first-gap and tie deductions in Section 2
of the proof of
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]].
The proof below checks the finite hypotheses of those deductions
on the infinite component.

## How to verify

Read the [proof](_proof.md), in particular the residue precision
in the reverse search and the inverse paths at the first switch.
Run the [exact checks](evidence/_index.md) for all 18 reverse
steps and the strict numerical inequalities.

## Roadmap

The estimate leaves the frequency of the paired tie undecided.
Controlling that frequency would test whether the bound extends
to full uniqueness over all odds.
