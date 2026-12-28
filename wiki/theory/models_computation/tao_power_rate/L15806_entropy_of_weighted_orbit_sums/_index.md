---
name: theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums
desc: |
  The entropy of a weighted sum of independent sites from
  distinct shortcut segments exceeds the single-site entropy
  by a positive fraction up to bounded loss. The bound is
  uniform in the number of summands.
tags: []
sources: []
id: L15806
statement: |
  Use the shortcut T(2x)=x,T(2x+1)=3x+2 on positive
  integers, binary logs and Shannon entropy H in bits.
  Each segment consists of N consecutive sites distinct
  within that segment. Let h be binary entropy, p=1/log(3),
  u=2p-1 and gamma_k=h((1-u^k)/2)/h(p).
  For k>=2 independent uniform draws from possibly different
  segments of this size and any k nonzero real weights,
  the weighted sum has entropy at least gamma_k log N-O(1).
  The loss is absolute, including in k.
  If x_N>=x_0 on each segment x_0,...,x_(N-1) with next
  site x_N, the same bound holds for H(F) with F a function
  of the k draws into the 2-adic integers, provided changing
  only input j from x to y!=x gives output difference of
  valuation d_j+v_2(x-y) at 2 for fixed nonnegative integers d_j.
  For two segments without this endpoint condition, each with at least 5N/8 odd sites
  let X,Y be independent uniform odd sites of the respective
  segments. For every function F of the two inputs valued
  in the 2-adic integers and preserving the valuation at 2
  of nonzero differences in each variable separately,
  H(F(X,Y))>=1.02 log N-O(1). The same holds for X^a Y^b
  with arbitrary nonzero integral a,b. With at least 3N/5
  odd sites instead the coefficient can be taken as 1.013.
  The bounds with coefficient 1.02 apply to complete positive
  cycles and to segments with N>=C(1+log x_0) in each, for an
  absolute C and respective starting sites x_0. The losses are
  absolute, absorbing bounded cycle lengths where the 5/8
  condition may fail. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_proof|_proof]]: Use the distribution of departure digits and the height
bands of the endpoints to bound the conditional entropy
of a sum. Include a nonlinear version on full segments.

[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence/_index|evidence/]]: Test entropy constants, digit coding and odd powers with
exact rational bounds and finite orbit segments.

[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/odd_sites|odd_sites]]: Condition the digit bounds on odd sites. Bound the
entropy of nonlinear observations using a valuation
condition, including products of integral powers.

***

**On every segment of distinct sites the entropy of a
weighted sum grows faster than the entropy of one draw,
with a uniform bound for any number of terms.**

## Statement

Take $N$ consecutive distinct sites of the positive
shortcut $T(x)=(3^e x+e)/2$, where $e=x\bmod2$. Use
binary logs, binary entropy $h$ and Shannon entropy $H$
in bits. Put
$$
       p=1/\log 3,\qquad u=2p-1,\qquad
       \gamma_k=h((1-u^k)/2)/h(p).
$$

Choose $k\ge2$ independent uniform sites $X_j$, each
from its own such segment of size $N$. The segments
can coincide. For any nonzero real coefficients $a_j$,
$$
             H\left(\sum_j a_j X_j\right)
                       \ge\gamma_k\log N-O(1).                   \tag{1}
$$
The loss is absolute, even in $k$.

Suppose each segment, written $x_0,\ldots,x_{N-1}$,
has $x_N=T(x_{N-1})\ge x_0$. Then (1) holds with
the sum replaced by any function $F$ into the $2$-adic
integers satisfying the following condition. For fixed
nonnegative integers $d_j$, whenever only input $j$
changes from $x$ to $y\ne x$, the valuation at two of
the output difference is $d_j+v_2(x-y)$. Again the
constant is absolute.

Finally use two segments with at least $5N/8$ odd sites
each, with no restriction on their final heights. Draw
$X,Y$ independently and uniformly on the respective
**odd** sites. Then
$$
                      H(F(X,Y))\ge1.02\log N-O(1)                \tag{2}
$$
for every $F$ as above with $d_1=d_2=0$. This includes
integral polynomials with both partial derivatives odd
at $(1,1)$. The same bound holds for $X^aY^b$ with
arbitrary nonzero integers $a,b$. With at least $3N/5$
odd sites instead, the coefficient can be taken as $1.013$.
All losses are absolute. The bound with $1.02$ applies to
full positive cycles and to distinct segments of length
$N\ge C(1+\log x_0)$ in each for an absolute $C$.
For cycles of bounded length the loss absorbs exceptions to
the $5/8$ condition, including the cycle on $1,2$.

## What it says

A single draw on the full segment has $\log N$ bits.
For two summands the coefficient in (1) is
$1.04910\ldots$. The number of possible outputs is at
least two to the power of the entropy. The nonlinear
version applies for instance to $X+Y+2XY$ on full
cycles and on sufficiently long prefixes of every pair
of escaping trajectories. In both cases the extra
height condition holds.

## What it does not give

Entropy growth allows highly unequal output frequencies.
It does not supply a matching upper bound on the probability
of an exact collision. For ordinary products of odd sites
one can get stronger bounds using the actual return steps.
On the full set of sites, successive halvings give just
$2N-1$ pair products. Neither estimate excludes the
existence of a cycle or an escaping orbit.

## What was on file and what is new

A register search for sumsets, products, additive energy
and sparse collisions finds [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]] and [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|L13882]] on
segments with few even steps. The count in [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|L13882]] can
be much stronger in that regime. The bounds here concern
frequencies of sums across arbitrary segments and the
digit behavior of nonlinear functions.
[Paper 357](https://rstation.ai/problems/collatz/papers/357)
studies equal sums. For the ordinary product of two odd
samples, [Paper 157](https://rstation.ai/problems/collatz/papers/157)
gives a larger support exponent than the one from (2).

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
digit bounds, the treatment of endpoints and the passage to odd
sites independently of the writers and the card author. The card
author checked the derivation and is responsible for the final
text.

**Dependency roles.** The [proof](_proof.md) and its
[odd-site continuation](odd_sites.md) give the entropy
inequalities and orbit estimates directly. The references
are comparisons.

## How to verify

Read the [proof](_proof.md) including the conditioning
at the endpoints and the uniform loss in $k$. Check the
pair weights in the [odd-site proof](odd_sites.md).
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
