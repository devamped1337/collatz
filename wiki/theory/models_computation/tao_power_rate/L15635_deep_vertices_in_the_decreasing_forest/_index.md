---
name: theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest
desc: |
  Depths, root degrees and tree counts in one finite unlabelled
  forest recover the densities of the ordinary basin, additional
  cycles and escape. An iterated limit counts the escaping
  components. No estimate proves that this count is zero.
tags: []
sources: []
id: L15635
statement: |
  For positive T(2u)=u, T(2u+1)=3u+2 take P and the components,
  densities d_C, list functions Psi_C and f of L15634. Let d_1,
  d_other and d_infty be the natural densities of visits to one,
  attraction to other cycles and escape. For integers X>=2 form
  the rooted forest on 1..X of the edges x to P(x) with loops
  removed. Put N=2 log(X)/log(4/3), n=floor((N-N^(2/3))/2),
  Z=X sqrt(2/(pi N)). At each root v let e_v be its number of
  children and a_v its count of vertices at depth at least n.
  As X tends to infinity, sum_v a_v equals
  X 4^(-n) binom(2n,n)+O_A(X N^(-A)) for every A>0.
  The sums of a_v/Z over e_v>=2, over e_v=1 and a_v>X/N,
  and over e_v=1 and a_v<=X/N tend respectively to d_1,
  d_other and d_infty. The largest K counts with e_v=1 summed
  and divided by Z tend to d_other for any K tending to infinity
  with K=o(sqrt(N)), padding by zero. For fixed epsilon>0 let
  J_X(epsilon) count roots with e_v=1 and a_v>=epsilon X/N.
  The limit of J_X(epsilon)/sqrt(N) equals the sum over escaping
  components C of the mean for 0<=s<=log_2(4/3) of the length
  of the set of u>=0 with f(u) Psi_C(s)>=epsilon. Dividing
  that limit by sqrt(2 ln(1/epsilon)) then letting epsilon
  decrease to zero gives the number of escaping components,
  possibly infinite. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L15634]
created: 2026-12-26T23:00:50Z
updated: 2026-12-26T23:00:50Z
---

# theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/_proof|_proof]]: Transfer survival to a fixed date and count early power stops
by their parity words. Root degrees and a uniform bound on
each nonperiodic tree then separate the component masses.

[[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence/_index|evidence/]]: Construct a finite forest, compare the depth with the first
crossing and odd budget, and count root degrees directly.

***

**Three counts in a finite forest separate the basin of one,
the other periodic basins and escape without using vertex labels.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write
$d_1,d_{\rm other},d_\infty$ for the natural densities of
visiting one, attraction to another cycle and escape.
Fix odd inputs under $P$ and send even $x$ to
$(3x+2^{v_2(x)})/4$. For integer $X\ge2$ take the forest
of $x\to P(x)$ on $1,\ldots,X$ with loops removed.
All subsequent statistics use only this rooted forest.
Put
$$
 N=\frac{2\ln X}{\ln(4/3)},\qquad
 n=\left\lfloor\frac{N-N^{2/3}}2\right\rfloor,\qquad
 Z=X\sqrt{2/(\pi N)} .
$$
For each root $v$ let $e_v$ count its children and $a_v$
the vertices in its tree at distance at least $n$ from it.
As $X\to\infty$, for every fixed $A>0$,
$$
                \sum_v a_v=X4^{-n}\binom{2n}{n}
                         +O_A(XN^{-A})\sim Z .
$$
The three limits are
$$
 \begin{aligned}
 Z^{-1}\sum_{e_v\ge2}a_v&\longrightarrow d_1,\\
 Z^{-1}\sum_{e_v=1,\ a_v>X/N}a_v&\longrightarrow d_{\rm other},\\
 Z^{-1}\sum_{e_v=1,\ a_v\le X/N}a_v&\longrightarrow d_\infty .
 \end{aligned}
$$
Among roots with one child the largest $K$ counts summed
and divided by $Z$ tend to $d_{\rm other}$ for any integers
$K\to\infty$ with $K=o(\sqrt N)$, padding by zero if needed.

For $\epsilon>0$ let $J_X(\epsilon)$ count roots with
$e_v=1$ and $a_v\ge\epsilon X/N$. Use $d=\log_2(4/3)$ and
the functions $f,\Psi_C$ of L15634. Then
$$
 \lim_{X\to\infty}\frac{J_X(\epsilon)}{\sqrt N}
    =\sum_{C\ {\rm escaping}}\frac1d\int_0^d\int_0^\infty
             [f(u)\Psi_C(s)\ge\epsilon]\,du\,ds .
$$
For every fixed level only finitely many summands are
nonzero. Counting components by whether paths meet at
possibly different dates,
$$
 \lim_{\epsilon\downarrow0}\lim_{X\to\infty}
   \frac{J_X(\epsilon)}{\sqrt{2N\ln(1/\epsilon)}}
       =\#\{C:C\text{ escapes}\},
$$
including the value $+\infty$.

## What it says

The separation uses the number of children at a root and
the sizes of the deep parts of trees. The forest can be
built with decreasing integer steps alone. In particular
the third normalized sum tends to zero exactly when there
is no escaping path, by positivity of component densities.

## What it does not give

Neither the total count nor the bound for a single tree
makes the third sum vanish. The component count is an
iterated limit with no joint rate.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
uses the terminal exponent to recover the ordinary basin.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
uses reciprocal weights on a complete set of parity words.
Here the depth threshold is beyond a complete parity block
of length $\log_2 X$, and the rule separating masses uses
only the rooted graph.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library cards were searched for
decreasing map, terminal valuation and exponent, record
roots, unlabelled and unlabeled forest, weak ballot, odd
excess and maximum and Dyck words. The comparison concerns
the corpus. No outside search was made.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived the
forest tests and the depth count. A separate Codex (GPT-6)
reader independent of the author checked the working
argument and the proof here, including the parity transfer,
entropy bound, root degrees and threshold limits. No
independent verification record is filed.

**Dependency roles.** Both inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
supplies the residue comparison in the depth estimate.
[[theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/_index|L15634]]
gives the first-norm terminal law, the uniform single-site
bound and the component and record descriptions. The author
derived the latter argument and checked the hypothesis of
the input digit estimate without deriving that estimate.

## How to verify

In the [proof](_proof.md) check the remaining duration at the
transfer, the first visit budget in (3), and the removal of
the small starts before applying the uniform estimate.
The [[theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence/_index|finite checks]]
compare actual depths, first crossings and degrees.

## Roadmap

A bound for $\limsup_{X\to\infty}J_X(\epsilon)/\sqrt N$
uniform over small positive $\epsilon$ would exclude escape.
The total count gives only $O(1/\epsilon)$.
