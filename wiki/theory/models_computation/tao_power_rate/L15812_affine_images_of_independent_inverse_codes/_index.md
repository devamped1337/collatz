---
name: theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes
desc: |
  For an affine image of independent inverse codes,
  classify overlap in equal dimensions for all biases.
  Test singularity of a projection by the ranks of
  subsets of its columns.
tags: []
sources: []
id: L15812
statement: |
  Use p_* in (0,1) with H_2(p_*)=p_* log_2 3 in bits.
  For p in (0,1) let mu_p be the law of sum_(r>=1) 3^(r-1) 2^(-H_r)
  in Q_3 with H_r the position of the rth one in
  independent bits of bias p. Use the word maps g_u
  composed from x -> (3^e x+e)/2 in bit order, first
  letter outermost, and the Bernoulli weights P_p(u).
  For m,l>=1 compare the image of the product of mu_(p_i),
  1<=i<=m, under any affine map F:Q_3^m -> Q_3^l
  with the product of mu_(q_j), 1<=j<=l. All biases
  may differ within [p_*,1). There is positive overlap
  iff each row j uses only one input i=i(j), the columns
  i(j) are distinct, p_i=q_j and the scalar row map f_j
  has f_j g_u=g_v for some finite words. With f_j(x)=ax+b
  take t=max(0,-v_2(a),-v_2(b)), h=t+v_2(a) in that row.
  Use v_2(0)=infinity. Over simultaneous matches u_j,v_j
  of lengths h,t in each row, sum the product of
  (g_(v_j))_*mu_(q_j) with weight the lesser of
  prod_j P_(q_j)(u_j) and prod_j P_(q_j)(v_j).
  This is the largest common submeasure. The Hellinger
  affinity is the sum of the geometric means of the
  same two weights. Equivalence holds iff the overlap
  conditions hold and all matched maps are identities.
  Now allow all biases in (0,1). Call p<p_* low and
  p>=p_* high. A linear image Vx of independent codes
  is singular or equivalent to Haar on its support of
  positive volume. Quotient the target by the low column
  span. In the dimension r left let w_i be the remaining
  columns indexed by the set H of high inputs, and let
  d_i=H_2(p_i)/(p_i log_2 3). Require rank(w_H)=r and
  sum_(i in J) d_i > r-rank(w_(H minus J)) for every
  nonempty subset J of H. Failure gives singularity.
  Success gives a density after Haar almost every choice
  of nonzero column scalings, every choice when r=0.
  For comparison of an affine image and a product,
  each high target must match as above with distinct
  high inputs. Substitute the matched inputs from the
  high outputs s and write b(s)+Vx for the low rows
  on the remaining independent inputs x. Overlap holds
  iff these matches exist, Vx has a density and some
  matched tuple allows s in the product of g_(v_j)(U)
  and a vector x of units sending all low rows to units,
  U the ternary units. For equal dimensions after these
  matches the law of Vx has a density iff all remaining
  inputs are low and V is invertible. In all dimensions equivalence holds
  iff high rows match with identity maps and equal biases,
  Vx has a density, V is integral with one nonzero entry
  modulo three per row in distinct columns, and every
  coefficient of b including constants lies in 3 Z_3.
  [map: products of inverse shortcut digit laws]
status: proved
tier: 0
depends_on: [L15811]
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T01:08:12Z
---

# theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/_proof|_proof]]: Determine the output parity bias of a mixed row and
compare it with the size constraint forced by changing
a late pair of bits. Compute the common measure.

[[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence/_index|evidence/]]: Test the conditional parity bias, output residues, late
changes of letters and product weights.

[[theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/projections|projections]]: Use the spans of subsets of the columns to test for
singularity of a projection. Compare products across
the entropy threshold, including the equality case.

***

**At and above the entropy threshold a row mixing two
or more independent inverse codes has no common mass
with a single code. A separate rank test determines
when mixed biases give a density at almost every
scaling.**

## Statement

Use the inverse code and word maps of [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]]. Explicitly,
$\mu_p$ is the law of $\sum_{r\ge1}3^{r-1}2^{-H_r}$
on $\mathbb Q_3$, with $H_r$ the position of the $r$th one
in independent bits of bias $p$. Use all biases in
$[p_*,1)$ where $p_*\in(0,1)$ solves
$H_2(p_*)=p_*\log_2 3$ in bits.
Write $g_u$ for the composition of
$x\mapsto(3^e x+e)/2$ in word order, first bit outermost,
and $P_p(u)$ for the word probability.

Let $m,l\ge1$ and compare
$$
      F_*\left(\bigotimes_{i=1}^m\mu_{p_i}\right)
          \quad\text{and}\quad
                    \bigotimes_{j=1}^l\mu_{q_j}
$$
for any affine map $F:\mathbb Q_3^m\to\mathbb Q_3^l$.
The two measures have a nonzero common part exactly
under all the following conditions.

1. Each row $j$ uses a single column $i(j)$, and these
   columns are distinct.
2. For every row $p_{i(j)}=q_j$.
3. The scalar affine map $f_j$ of that row has
   $f_j g_u=g_v$ for some finite words, possibly empty.

For a row $f_j(x)=ax+b$ in this case put
$t_j=\max(0,-v_2(a),-v_2(b))$ and $h_j=t_j+v_2(a)$,
using $v_2(0)=+\infty$. Take simultaneous matches
$u_j,v_j$ of lengths $h_j,t_j$. For each tuple set
$$
          P=\prod_j P_{q_j}(u_j),\qquad
          Q=\prod_j P_{q_j}(v_j).
$$
The largest common submeasure equals
$$
          \sum_{\text{tuples}}\min(P,Q)
                     \bigotimes_j (g_{v_j})_*\mu_{q_j}.          \tag{1}
$$
The Hellinger affinity is $\sum_{\text{tuples}}\sqrt{PQ}$.
Equivalence holds exactly when the three conditions
hold with identity scalar maps.

## Products across the threshold

Now allow every bias in $(0,1)$. Call a bias below
$p_*$ low and one at least $p_*$ high. Put
$U=\mathbb Z_3^\times$. We give a full criterion in
equal dimensions and a rank test for general products.

### Same number of inputs and outputs

The laws have positive overlap exactly under these
conditions after reordering inputs and outputs, with
the high ones first on each side.

* There are equally many high inputs and high outputs.
  In coordinates $u$ for high and $x$ for low the map is
  $$
                   (u,x)\mapsto(f(u),Bu+Ax+c).
  $$
  Here $f$ consists of the matched scalar maps in
  conditions 1 to 3 above and $A$ is invertible.
* For some tuple of the prescribed word matches on
  the high rows, there are $s\in\prod_j g_{v_j}(U)$
  and a low input vector $x$ of units with
  $$
                   Bf^{-1}(s)+Ax+c\in U^l,
  $$
  where $l$ is the number of low outputs.

The two laws are equivalent exactly when the bias
matches hold with identity high maps and
$$
 \begin{gathered}
       A\in\mathrm{GL}_l(\mathbb Z_3),\qquad
       A\bmod3\ \text{has one nonzero per row and column},\\
       B,c\ \text{have all entries in }3\mathbb Z_3 .
 \end{gathered}
$$
The low biases may differ arbitrarily on the two sides.
Conditions on empty blocks are vacuous. Use $U^0$
for a single point with Haar mass one.

### Any number of inputs and outputs

For a linear image $\sum_i a_i v_i X_i$ with independent
inputs $X_i$ of biases $p_i$, take fixed columns
$v_i\in\mathbb Q_3^l$ and nonzero scalars $a_i$.
Quotient by the span of the columns with low biases.
Let $r$ be the dimension left, $H$ the indices of
the high inputs and $w_i$ their columns in the quotient.
Use the following test with $d_i=H_2(p_i)/(p_i\log_2 3)$.
$$
 \begin{aligned}
        \operatorname{rank}(w_i:i\in H)&=r,\\
        \sum_{i\in J}d_i&>
             r-\operatorname{rank}(w_i:i\in H\setminus J)
            \quad(\varnothing\ne J\subseteq H).
 \end{aligned}
$$
At every fixed scaling the image law is either
singular or equivalent to Haar measure on its support
of positive volume. If the test fails, it is singular to Haar
measure for every scaling, including at equality in
any strict inequality. If it passes, the image has
a density for Haar almost every choice of the
scalars. For $r=0$ it has a density for every choice.

To compare an arbitrary affine image with a product,
first match all high output rows by conditions 1 to 3.
No such row can use a low input. Failure makes the
laws singular. Given a match and a high output $s$,
substitute the determined high inputs into the
$l$ low rows, leaving $b(s)+Vx$ on the unused inputs
$x$. If the law of $Vx$ is singular, so is the
comparison.
When $Vx$ has a density the following is necessary
and sufficient for overlap. Some matching tuple
allows $s\in\prod_j g_{v_j}(U)$ and unit inputs $x$
with $b(s)+Vx\in U^l$. In particular this applies at
almost every scaling of the free columns when the
rank test succeeds.

## Equivalence for rectangular maps

Once the high rows match by identity scalar maps
with equal biases, write $u$ for the used high inputs
and $b(u)=Bu+c$. Equivalence holds exactly when the
following conditions also hold.

* The free law of $Vx$ is absolutely continuous.
* The matrix $V$ is integral at three, with exactly
  one nonzero entry modulo three in each row, in
  distinct columns.
* Every entry of $B,c$ lies in $3\mathbb Z_3$.

For rectangular maps the rank test alone leaves open
absolute continuity at exceptional fixed scalings.

## What it says

For $F(x,y)=(2x,y/2)$ at equal high biases the
first row
matches $0$ to the empty word, and the second matches
the empty word to $0$. There is only one simultaneous
match. Its common mass is $1-p$. Multiplying the
two scalar common masses would give $(1-p)^2$.

With all biases high, positive overlap allows dropping
inputs. It rules out mixing columns or using one
input twice. For a scalar sum of independent high
inputs with nonzero coefficients the rank test
is simply $\sum_i d_i>1$. Equality gives singularity
for every choice of the coefficients.

## What it does not give

The inputs have a product law. For dependent coordinates
a mixed sum can have the original law, for example
$(X+X)/2$. The theorem concerns exact measures.
It gives no speed of separation at finite trit depth.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]] treats one coordinate at bias $3/4$ and
[[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] gives the scalar formula down to $p_*$. A mixed
row requires another argument even for equal biases.
Here two restrictions on the output bias, one from
binary parity and one from the ordinary size of a
prefix numerator, exclude mixed rows when all active
biases and the target bias are high. A low input is
excluded for a high target by absolute continuity.
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]](3) and [[theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_index|L15044]] give the scalar distinction.
Here the criterion also uses the ranks after removing
arbitrary subsets of the high columns.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
mixed row exclusion, conditioning order, projection test and
measures on matched products independently of the writers and
the card author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]] supplies the decoder,
classification for two scalar laws and exact matches
on a full set. The mixed-row argument uses the normalized
rational separation in Section 4 of that proof.
The projection argument uses the decoder and the
distinction between the two scalar laws in [[theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/_index|L15811]].

## How to verify

Read the [proof](_proof.md), in particular the order
of conditioning for the binary comparison and the
change of a late pair of bits. Then check the
[projection argument](projections.md), especially
the equality case and the order of the quantifiers
on the scalings. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
