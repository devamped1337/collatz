---
name: theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records
desc: |
  On an escaping path the other parents of a record carry
  reciprocal mass at logarithmic sizes quadratic in its
  index. Their mass through any earlier record has an exact
  subtraction formula. Escape remains open.
tags: []
sources: []
id: L15869
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positives, binary log,
  theta=log 3, gamma=1-theta/2, c=ln(4/3). Put D_i twice
  the odd count before i minus i, M_i=max_(0<=l<=i) D_l.
  For s tending to infinity, l=floor(s/2), Z=(D_l,M_l,T^l),
  uniformly in integer 0<=B<=s/20000 and a mod 3^B, the first
  norm of 2^(-s) sum_(x<=2^s) (3^B[x=a mod 3^B]-1) delta_(Z(x))
  is O(s^(-5/4)(ln s)^2), delta a unit mass. Let P fix odd
  x and send even x to (3x+2^(v_2(x)))/4, p its terminal map,
  R(z)=p(2z), U(z,X)=sum_(x<=X,p(x)=z) 1/x, U(z)=U(z,infinity).
  Components consist of T paths meeting at possibly unequal
  dates. Choose o_E in each escaping component E of density
  d_E. Write y_j=p(2^j o_E) for j>=0, S_j the odd z with
  R(z)=y_j other than y_(j-1) for j>=1. Let t_y be first
  visit time including zero, infinity on a miss, d(y) the
  visitor density. Write F(v)=2 Pr(Z>=sqrt(gamma/v)) for
  standard normal Z, F(0)=0, F(infinity)=1. In fixed E as
  j tends to infinity and log X/j^2 tends to v in [0,infinity],
  X>=1 possibly infinite, sum_(z in S_j,z<=X) (U(z),1/z)
  tends to c d_E F(v) (1,1/2). Among starts x<=X hitting
  y_j at t with M_t=D_t=h, fixed h>=0, the sum of 1/x tends
  to (h+1)c d_E F(v). At h=0 requiring a fixed parity prefix
  of length l with M_l=0, D_l=-u gives limit
  2^(-l)(u+1)c d_E F(v). For 0<=i<j and r=j-i, write C_a(y,X)
  for the sum of 1/x through X over first visits with M_t=0,
  D_t=-a. Then sum_(z in S_j visiting y_i) U(z,X/2) equals
  2C_r(y_i,X)-C_(r-1)(y_i,X/2). At infinite X this tends to
  c d(y_i) for fixed i and to c d_E if i also tends to infinity.
  For fixed A>=1 the limsup over nonperiodic odd y tending
  to infinity of sum_(odd z,R(z)=y,z<=y^A) U(z) equals
  c max_E d_E, with empty maximum zero. Omitting the size
  bound doubles this limsup. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L14132, L14133]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/_proof|_proof]]: Compare a ternary class with all inputs. Integrate the
killed walk expansion at fixed starting allowance. Separate
first returns by length to move the size cutoff from starts
to parents.

[[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence/_index|evidence/]]: Check the halved cutoff for earlier records, the first
return parent, and the exact ternary progression before
replacing its endpoints.

***

**The other parents of an escaping record have a limiting
size law in the logarithm of the parent itself.**

## Statement

Use positive $T(2u)=u$, $T(2u+1)=3u+2$, binary logarithms,
$\theta=\log3$, $\gamma=1-\theta/2$, and $c=\ln(4/3)$.
Set $D_i=2J_i-i$ for $J_i$ odd departures in $i$ steps,
$M_i=\max_{0\le l\le i}D_l$. We use the following estimate
also for prescribed branches. For $l=\lfloor s/2\rfloor$
and $Z_l=(D_l,M_l,T^l)$, uniformly in integers
$0\le B\le s/20000$ and classes $a\bmod3^B$, as $s\to\infty$,
$$
 \left\|2^{-s}\sum_{x\le2^s}(3^B[x\equiv a\bmod3^B]-1)
                             \delta_{Z_l(x)}\right\|_1
                 \ll s^{-5/4}(\ln s)^2 .                       \tag{1}
$$
Here $\delta$ is unit mass and the norm sums absolute values.

Let $P$ fix odd $x$ and send even $x$ to $(3x+2^{v_2(x)})/4$.
Write $p$ for its eventual fixed point. Define
$$
 R(z)=p(2z),\qquad U(z,X)=\sum_{x\le X,\ p(x)=z}\frac1x,
 \qquad U(z)=U(z,\infty).
$$
Components are defined by shortcut paths meeting at possibly
unequal dates. In each component $E$ without a cycle choose
$o_E\in E$. Write $d_E$ for its natural density. Put
$$
 y_j=p(2^j o_E)\quad(j\ge0),\qquad
 \mathcal S_j=\{z\text{ odd}:R(z)=y_j,\ z\ne y_{j-1}\}
          \quad(j\ge1).
$$
For standard normal $Z$ let $F(v)=2\Pr(Z\ge\sqrt{\gamma/v})$,
$F(0)=0$, and $F(\infty)=1$.

For fixed $E$, as $j\to\infty$ with $X\ge1$ and
$(\log X)/j^2\to v\in[0,\infty]$, allowing $X=\infty$,
$$
 \sum_{\substack{z\in\mathcal S_j\\z\le X}}(U(z),1/z)
                 \longrightarrow c\,d_E F(v)(1,1/2).           \tag{2}
$$
Let $t_y(x)$ be the first visit time to $y$ including zero,
infinite on a miss. For fixed integer $h\ge0$, at this same
cutoff,
$$
 \sum_{\substack{x\le X,\ t=t_{y_j}(x)<\infty\\M_t=D_t=h}}
                     \frac1x\longrightarrow(h+1)c\,d_E F(v).
                                                                    \tag{3}
$$
At $h=0$, requiring a fixed parity prefix of length $l$
with $M_l=0$ and $D_l=-u$ gives limit
$2^{-l}(u+1)c\,d_E F(v)$.

Write $d(y)$ for the natural density of visitors to $y$,
and $C_a(y,X)$ for the sum of $1/x$ over $x\le X$ with
$t=t_y(x)<\infty$, $M_t=0$, and $D_t=-a$. For $0\le i<j$,
$r=j-i$, and $1\le X\le\infty$,
$$
 \sum_{\substack{z\in\mathcal S_j\\t_{y_i}(z)<\infty}}U(z,X/2)
          =2C_r(y_i,X)-C_{r-1}(y_i,X/2).                       \tag{4}
$$
At infinite cutoff the sum tends to $c\,d(y_i)$ as
$j\to\infty$ for fixed $i$, and to $c\,d_E$ if also
$i\to\infty$.

Finally for each fixed $A\ge1$,
$$
 \limsup_{\substack{y\to\infty\\y\ {\rm odd,\ nonperiodic}}}
        \sum_{\substack{z\ {\rm odd},\,R(z)=y\\z\le y^A}} U(z)
                  =c\max_E d_E,                                \tag{5}
$$
with empty maximum zero. Omitting the size bound doubles
the right side. Periodicity here refers to $T$.

## What it says

At every fixed power of $y_j$ the other parents have
vanishing total mass. The transition in (2) occurs at
logarithmic sizes of order $j^2$. Equation (4) instead
sorts parents by an earlier site they must visit.

## What it does not give

There is no estimate forcing this mass to vanish with the
cutoff removed. No escaping component is known.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]]
gives the cutoff function for a terminal power of two.
[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]]
treats continuation after a prefix with a prescribed count.
Here the parent label and the input have separate cutoffs.
The fixed prefix calculation involves reciprocal mass at
an escaping record.

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for parent
cutoffs, ballot barriers, odd records, and prescribed
branches. The comparison is confined to the corpus.

## Standing

Proved, tier 0. A Codex (GPT-6) working argument supplied
the parent limits, the first-visit expansion, and the
digit calculation. The Codex (GPT-6) card author read these
arguments and derived the proof here, including the finite
cutoff in (4) and the range in (1). No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
supplies the signed trit estimate and the digit splitting
and entropy inequalities used in (1).
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives existence of the fixed visitor densities.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive component densities. The author checked
these inputs at the stated scopes without deriving them here.

## How to verify

Check the progression normalization, the correction at
the target, the span of the first-passage sum, and the
halved cutoff in the [proof](_proof.md).
The [[theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence/_index|finite checks]]
compare first returns, earlier records, and ternary classes.

## Roadmap

An upper bound forcing the full parent sum in (5) to
vanish would exclude all escaping components.
