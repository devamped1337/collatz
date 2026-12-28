---
name: theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths
desc: |
  On the odd first-visit tree, choose a residue table at
  each distant ancestor. Its uniform mean determines the
  optimal root flow paid for at each site. The answer
  includes mixed binary and odd moduli and leaves the
  total mass reaching one undetermined.
tags: []
sources: []
id: L16023
statement: |
  On positive odd integers let Ux be the odd part of 3x+1.
  Take the tree of first visits to 1, with root loop deleted,
  level L_i at odd depth i, and Kf(y)=sum_(Ux=y,x>1)(y/x)f(x).
  A unit means 3 does not divide y. Write w(y)=1/y,
  Pa(y)=sum_(Ux=y,x>1) a(x). The limit F=lim_j P^j w exists
  in sum norm on each level, PF=F, F(y)>=c/y on units for
  some c>0, b=F(1)<=ln(4/3)/2. Draw an inverse ray X_i
  with marginals F/b on L_i. Take Q in [0,1] on the tree.
  Fix epsilon>0. For every sufficiently large i take integers
  i^(1/3)<=r_i<=i/(ln ln i)^(1+epsilon), d_i>=1, and q_i>=1
  odd with d_i+ln q_i=o(r_i). At each unit v in L_(i-r_i)
  choose a table on odd classes modulo 2^d_i times q_i, with
  entries in [0,1] of uniform mean beta_i independent of v.
  For x in L_i let Q(x) be the entry for x at v=U^r_i x.
  Suppose n^(-1) sum_(i<n) beta_i tends to beta, ignoring
  finitely many initial terms. Put C=Q+K(Q 1_(3 divides x))
  on units, zero on leaves. For each such family the path
  average of C(X_i)/(X_i F(X_i)) tends to beta almost surely.
  For pointwise finite nonnegative h,g with finite sums,
  Kh>=h and h+Kg<=C+g, the supremum of h(1) is beta b,
  unchanged with Kh=h. With forcing 1 instead of C, h>=0,
  g>=-a on units and g>=-phi on leaves, 0<=a<=1, phi in
  [0,1] zero on units and periodic modulo 2^d q for fixed
  d>=1 and odd q divisible by 3, the supremum with either
  flow constraint is (2/3+mean phi)b, averaging over all
  odd classes. [map: positive odd return U]
status: proved
tier: 0
depends_on: [L13897, L16020]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|_proof]]: Control the drift of reciprocal mass by a finite measure
on the tree. Each inverse gap list selects one progression.
Remove that progression before summing over lists. A law of
large numbers on rays gives the available credit.

[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence/_index|evidence/]]: Enumerate inverse gap lists and compare their binary
weights with forward counts. On a finite tree compare
two ways to pay for the leaves, retain paths with enough
credit, and test conservation and the budget.

***

**The uniform mean of each reward table determines how
much flow can be paid for at every depth, even when the
choice of table depends on a distant ancestor.**

## Statement

On the positive odd integers let $Ux$ be the odd part of $3x+1$.
Take only the tree of first visits to $1$. Delete the loop at
$1$, and write $L_i$ for the sites at distance $i$ from the root.
Call $y$ a unit if $3\nmid y$. The other sites are leaves. Put
$$
 w(y)=1/y,\qquad Pa(y)=\sum_{Ux=y,\ x>1}a(x),\qquad
 Kf(y)=yP(wf)(y).
$$
There is a limit $F=\lim_{j\to\infty}P^jw$ in sum norm on
each level. It satisfies $PF=F$, $F(y)\gg1/y$ on units, and
$$
 b=F(1)=\lim_{j\to\infty}\sum_{x\in L_j}1/x
 \ \le\ \tfrac12\ln(4/3).
$$
Use the law on inverse rays $(X_i)_{i\ge0}$ with mass $F(y)/b$
at each $y\in L_i$.

Fix $\epsilon>0$. For all sufficiently large $i$ choose integers
$r_i,d_i,q_i$ with $d_i\ge1$, $q_i\ge1$ odd, and
$$
 i^{1/3}\le r_i\le i/(\ln\ln i)^{1+\epsilon},
 \qquad d_i+\ln q_i=o(r_i).
$$
At each unit $v\in L_{i-r_i}$ choose a table $Q_{i,v}$
on odd classes modulo $2^{d_i}q_i$. Its entries lie in $[0,1]$,
and their uniform mean $\beta_i$ is the same for every $v$
at that depth. Put
$$
 Q(x)=Q_{i,U^{r_i}x}(x\bmod 2^{d_i}q_i)\qquad(x\in L_i).
$$
Use arbitrary rewards in $[0,1]$ at the finitely many earlier
levels. Suppose $n^{-1}\sum_{i<n}\beta_i\to\beta$, ignoring
these levels. Transfer each leaf reward to its parent by setting
$$
 C(y)=Q(y)+K(Q\mathbf1_{3\mid\cdot})(y)\quad(3\nmid y),
 \qquad C(y)=0\quad(3\mid y).
$$
For each such choice, almost surely
$$
 \frac1n\sum_{i<n}\frac{C(X_i)}{X_i F(X_i)}
             \longrightarrow\beta .                            \tag{1}
$$
For pointwise finite nonnegative $h,g$ on the tree, with finite
sums in the inequalities, we have
$$
 \sup\{h(1): Kh\ge h,\ h+Kg\le C+g\}=\beta b.                    \tag{2}
$$
The supremum is unchanged with $Kh=h$.

For a fixed allowance $\phi$ on the positive odds, take
$0\le\phi\le1$ periodic modulo $2^d q$ with $d\ge1$, $q$ odd
and divisible by three, and $\phi=0$ on units. Write $\bar\phi$
for its mean over **all** odd classes. For $0\le a\le1$ use instead
$$
 h\ge0,\quad Kh\ge h,\quad h+Kg\le1+g,\qquad
 g\ge-a\ \text{on units},\quad g\ge-\phi\ \text{on leaves}.
$$
The supremum with either flow constraint is
$$
                   (2/3+\bar\phi)b.                            \tag{3}
$$

## What it says

Allowing $g$ down to $-a$ everywhere gives $(2+a)b/3$.
Allowing $-1$ only on leaves congruent to $3$ modulo $12$
gives $5b/6$. A reward on a leaf can be spent at the parent.
A fixed change of the lower bound on units affects just the
boundary terms in the sum over levels.

## What it does not give

The exceptional rays in (1) may depend on the tables.
The result does not evaluate $b$, decide whether the optimum
is attained, or impose upper bounds on $h$ and $g$.

## What was on file and what is new

L14169 identifies the reciprocal mass limit at a fixed target.
L14191 uses deterministic averages of first-visit rows.
Here a choice at each ancestor sets the reward for its entire
descendant level. The optimization charges the conserved mass
at every site on its path. The [proof](_proof.md) allows the
binary part of the modulus to grow as well as the odd part.

## Standing

Proved at tier 0. The GPT-6 card author derived the argument
from working proofs for ternary tables and fixed leaf allowances,
including the extension to growing mixed moduli. The author read
the relevant working proofs and the input statements. The two
input estimates below are used at their recorded standing.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1) and (2)]]
remove one prescribed progression and separate the odd mark
from the endpoint and odd count.
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
gives the positive strict arrival limits and the total mass
of the heads that hit one, at tilt $1/16$ on the ordinary map.
Both inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the summable error on moving
levels, the probability of the class selected by each inverse
gap list, and the delay of one step in charging leaf rewards.
The [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence/_index|finite checks]]
test the mixed classes, the conditional payment identity, and
the investment of initial credit along rays.

## Roadmap

The supremum is determined in terms of $b$.
The full allowance gives $\tfrac12\ln(4/3)$ exactly when
every positive start visits one, by L16020.
