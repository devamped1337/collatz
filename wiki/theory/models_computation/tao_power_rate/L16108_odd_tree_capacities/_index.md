---
name: theory/models_computation/tao_power_rate/L16108_odd_tree_capacities
desc: |
  Finite odd inverse capacities have reciprocal partial-sum
  order under a tail condition on height caps, or within a
  depth growth range. Irregular caps can evade that test,
  and the condition obtained by expanding even steps is
  necessary but insufficient.
tags: []
sources: []
id: L16108
statement: |
  On the odd first-visit tree of 1 let Ux be the odd part
  of 3x+1, deleting the root loop, j(y) the odd depth,
  b(y) the bit length. For nondecreasing H>=1 on positive
  integers put a_i=2^(-i) H(i), D_n=sum_(i=1..n) 1/H(i).
  With vertex capacities H(b(y))/y including root and stops
  let C_n,E_n be supremal root flow to odd depth n and to
  the first odd site >=2^n respectively. With capacities
  H(max(1,j(y)))/y let C'_n be the depth-n supremum.
  All three are >>_H 1/D_n. If sum_(j>=b) a_j <<_H a_b^eta
  for some eta>0, then C_n,E_n <<_H 1/D_n. If H(i)<<i^(1+xi)
  with 0<=xi<1/H_2(log_3 2)-1, H_2 binary entropy in bits,
  then C'_n <<_H 1/D_n. In either upper-bound range positive
  infinite flow exists iff sum 1/H(i) converges, with
  sufficiency for every H. Equivalently a nonnegative h
  with Kh>=h and h(1)>0 under the corresponding numerator
  cap exists, Kf(y)=sum_(Ux=y,x>1)(y/x)f(x), and equality
  can be required. For each E>=1 with liminf log_2 E(i)/i>=1
  some such H<=min(E(i),2^(i-sqrt(i))) has divergent sum
  1/H and positive infinite height flow. For each real
  psi(t)=o(t) on t>=0 one can instead require H(i+1)<=2H(i),
  sum a_i finite and H(i)<<2^i/(i 2^psi(log_2 i)) with
  the same divergence and positive height flow. Without the
  ratio condition there are elementary examples with
  H(i)<=2^i/i^(1+sigma) for every fixed 0<sigma<3/10.
  If sum a_i is finite put G(b)=2^b sum_(j>=max(1,b-1)) a_j.
  Then E_n <<_H 1/(sum_(b=1..n) 1/G(b)), yet some H has
  sum a_i and sum 1/G(i) finite with no positive infinite
  height flow. [map: shortcut T and odd return U]
status: proved
tier: 0
depends_on: [L13779, L13814, L13897, L14315]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16108_odd_tree_capacities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_proof|_proof]]: Build flows from strict arrivals. Charge gains at separated
scales to bound arbitrary flows and control long jumps
separately. Construct caps separating the tests.

[[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence/_index|evidence/]]: Check finite strict visits at both stops and the expanded
capacity on even sites. Test every local splitting case
and all paths of several generations of the construction.

***

**With a height cap of fixed exponential rate below one, a
single reciprocal sum determines whether any mass flows to
infinite depth. Arbitrarily close to rate one this can fail,
even when every child list has summable capacities.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive
integers and the odd part $Ux$ of $3x+1$ on odd sites.
In the odd tree of first visits to one, delete the loop.
An edge goes from $y$ to $x>1$ if $Ux=y$. Write $j(y)$
for depth and $b(y)=1+\lfloor\log_2 y\rfloor$.
For a nondecreasing real $H\ge1$ on positive integers put
$$
           a_i=2^{-i}H(i),\qquad D_n=\sum_{i=1}^n1/H(i).
$$
A flow has nonnegative mass at each site, equal to the
sum over children before stopping. Charge all sites
including root and stops. A leaf reached too early has
mass zero. At positive integer $n$ consider these suprema
of root mass.

- $C_n$ uses capacities $H(b(y))/y$ to depth $n$.
- $E_n$ uses the same capacities to the first site $y\ge2^n$
  on each inverse path.
- $C'_n$ uses $H(\max(1,j(y)))/y$ to depth $n$.

All three are $\gg_H D_n^{-1}$. The upper bounds are
$$
 \begin{aligned}
 C_n,E_n&\ll_H D_n^{-1}
    &&\text{if }\sum_{j\ge b}a_j\ll_H a_b^\eta
                                     \text{ for some }\eta>0,\\
 C'_n&\ll_H D_n^{-1}
    &&\text{if } H(i)\ll i^{1+\xi},\quad
                  0\le\xi<1/H_2(\log_3 2)-1 ,
 \end{aligned}
$$
where $H_2$ is binary entropy in bits. In each indicated
range positive infinite flow exists exactly when
$\sum 1/H(i)<\infty$. Sufficiency holds without a growth
bound. Equivalently, under the corresponding cap on $h$
given by the capacity numerator there is a function with
$$
 h\ge0,\quad h(1)>0,\quad Kh\ge h,\qquad
              Kf(y)=\sum_{Ux=y,\ x>1}(y/x)f(x).
$$
One may require equality.

The next assertions use **height** capacities. Each of
the following three choices admits a nondecreasing $H\ge1$
with $\sum1/H(i)=\infty$ and a positive infinite flow.

1. Given any $E(i)\ge1$ with $\liminf_i(\log_2 E(i))/i\ge1$,
   require $H(i)\le\min(E(i),2^{i-\sqrt i})$.
2. Given any real $\psi(t)=o(t)$ on $t\ge0$, require
   $H(i+1)\le2H(i)$, $\sum a_i<\infty$, and
   $H(i)\ll_\psi 2^i/(i\,2^{\psi(\log_2 i)})$.
3. For each fixed $0<\sigma<3/10$ require
   $H(i)\le2^i/i^{1+\sigma}$. This construction uses only
   elementary arithmetic.

Finally if $\sum a_i<\infty$, put
$$
 G(b)=2^b\sum_{j\ge\max(1,b-1)}a_j .
$$
Then $E_n\ll_H(\sum_{b\le n}1/G(b))^{-1}$. Nevertheless
there exists $H$ with $\sum a_i<\infty$ and $\sum 1/G(i)<\infty$
but no positive infinite flow.

## What it says

The height tail hypothesis holds if $H(b)\ll 2^{qb}$
for a fixed $0\le q<1$. It also holds for
$H(b)\ll 2^b/b^{1+\sigma}$ with any fixed $\sigma>0$
when $H(b+1)\le2H(b)$. For example, at $H(b)=b$
the finite capacities have order $1/\ln(2+n)$.
After expanding odd edges into shortcut steps one must
allow for many possible long jumps at the inserted even
sites. The resulting necessary test loses information
about later crossings.

## What it does not give

This does not classify all irregular caps. The positive
flows have no running budget inequality and need not
exhaust the mass of visitors to one. No conclusion about
convergence of all positive starts follows.

## What was on file and what is new

L16106 determines the leading constant at the fixed
reciprocal capacity. L16107 treats an additional running
budget. Here the height and depth tests apply also to
flows without that budget. The shortcut-tree questions
in rStation 195 v2, Theorem A, and 321 v1, the octave
budget test, concern capacities on the intervening even
sites as well. Section 11 of the [proof](_proof.md) gives
the comparison directly. No outside theorem on capacities
is used and no priority claim is made.

## Standing

Proved at tier 0. The GPT-6 card author read the working
proofs on finite odd capacities and on irregular caps,
derived the estimates here, and used the preceding scale
parameter in the final construction. The thresholds and
splitting constructions come from those working arguments.
The author read the listed input statements and the indicated
proof passages, taking these as premises. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]] removes an initial progression for
the separated-scale upper bounds.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]] counts strict arrivals at odd targets.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315, proof (5)–(8) and (12)–(17)]]
bounds the long pre-minimum paths and dominates the short
ones by a positive function of trits.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]] supplies the stationary tail used
to integrate that function. These inputs are tier 0.
The height and depth upper bounds and the expanded necessary
test use only L13897. The final failure of sufficiency uses
L13814 as well. The elementary example in Section 10
uses none of the four.

## How to verify

Check the conditioning in (3), charging the lowest marked
scale, the final overshoot, and the dependence of the
depth comparison on its truncation. In the constructions
check the charge at every intermediate site and the order
of the scale parameters in (15). The
[[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence/_index|finite checks]] test cuts, strict
paths, and the elementary splitting rule.

## Roadmap

The growth ranges and counterexamples leave open a
necessary and sufficient test for unrestricted nondecreasing
height caps.
