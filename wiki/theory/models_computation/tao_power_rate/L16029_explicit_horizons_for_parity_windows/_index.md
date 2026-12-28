---
name: theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows
desc: |
  Give four explicit block lengths for the number of endpoint
  and odd-count pairs on translated intervals. The largest
  yields a finite deadline with saving 0.093689 at every
  signed odd offset. The implied constant is ineffective.
tags: []
sources: []
id: L16029
statement: |
  Write T_q(x)=x/2 for x even and (3x+q)/2 for x odd on the
  integers, q any odd integer, T=T_1, J_i the number of odd
  departures under T in i steps. Use binary logs. For each
  (D,s) in (32440*10^8,0.9153), (42029*10^11,0.9093),
  (88203186*10^14,0.90643), (17431548*10^19,0.9063109)
  take K=10^(D-7). Let I(K,h) be the maximum number of pairs
  (T^(Kh)x,J_(Kh)(x)) on 2^h consecutive integers, h a positive
  integer. Then limsup_h log I(K,h)/h < s. For real X,m>=1,
  integer N>=0, 0<g<1-s and N>=K log(X/|q|)/(1-s-g),
  the number of 1<=|x|<=X with |T_q^i x|>=m for all 0<=i<=N
  is O_(K,s,g)(X(|q|/m)^g). In the last row g=0.093689
  works at N>=10^D log(X/|q|). Use the finite-place rational
  Subspace Theorem and the integer bounds in L14098 (1).
  The thresholds and implied constants are ineffective.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L13886, L14098, L16028]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_proof|_proof]]: Extract one profile on an explicit interval of scaled time.
Two fixed tolerances compare the lengths used by the pair
and four-point counts. Keep all costs at fixed resolutions.

[[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/_index|evidence/]]: Enclose four horizon bounds and all inequalities for
the pair and matching estimates. Check the partitions
and the limiting case of zero late gain.

***

**An explicit multiple of $\log(X/|q|)$ steps suffices for
the saving $0.093689$ at every signed odd offset.** The
multiple is very large. The proof bounds the required length
of a common parity profile before taking the limit in the input
width.

## Statement

For any odd integer $q$, on the integers put $T_q(x)=x/2$
on evens and $T_q(x)=(3x+q)/2$ on odds. Put $T=T_1$ and
let $J_i(x)$ count the odd departures in $i$ steps under
$T$. For positive integers $K,h$ define
$$
 I(K,h)=\max_{a\in\mathbb Z}
      \#\{(T^{Kh}x,J_{Kh}(x)):a<x\le a+2^h\}.
$$
Logs are binary. In each row below take $K=10^{D_*-7}$.
Then
$$
                \limsup_{h\to\infty}\frac{\log I(K,h)}h<s .
$$

| $D_*$ | $s$ | $1-s$ |
| ---: | ---: | ---: |
| $3.2440\cdot10^{12}$ | $0.9153$ | $0.0847$ |
| $4.2029\cdot10^{15}$ | $0.9093$ | $0.0907$ |
| $8.8203186\cdot10^{21}$ | $0.90643$ | $0.09357$ |
| $1.7431548\cdot10^{26}$ | $0.9063109$ | $0.0936891$ |

For real $X,m\ge1$, integer $N\ge0$ and every $0<g<1-s$,
$$
 \#\{1\le|x|\le X:|T_q^i x|\ge m\ (0\le i\le N)\}
 \ll_{K,s,g}X(|q|/m)^g
 \qquad\left(N\ge\frac{K\log(X/|q|)}{1-s-g}\right).
$$
In particular $g=0.093689$ works with
$N\ge 10^{D_*}\log(X/|q|)$ in the last row. The bound is
uniform in the offset.

## What it says

Two resolutions of one finite profile suffice. Every window
in the finer count lies in the set allowed by the coarser
rule. Before the change of order that set has length bounded
by the total width of the early windows. This comparison
keeps both resolutions fixed as $h$ grows.

## What it does not give

The threshold for the pair bound and the implied constants
for survival remain ineffective. A numerical coefficient in
the deadline does not give a usable estimate at accessible
heights. The image statement is for $T$ without corrections.
The survival statement does not decide any individual orbit.

## What was on file and what is new

L14098 gives a strict exponent below $0.906311$ after taking
an infimum over lengths and costs of common corrections.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
gives that exponent on translated intervals at an unspecified
length. L15440 and L16028 give a better survival saving at
an unspecified coefficient. Here each block length and
deadline coefficient is specified. The first two rows use
only one pair order. The other two use both orders and the
four-point count. The comparison covers the ledger results on
translated images, adaptive corrections and finite deadlines.
It makes no claim of external priority.

## Standing

Author-recorded at tier 0. The finite horizon, length comparison
and fixed meshes use working arguments on explicit deadlines.
An independent GPT-6 reader examined those arguments and supplied
the last parameter choice. The GPT-6 author used a common limiting
profile on a fixed interval, retained one member per final pair,
and derived the error bounds and the offset application here.
The local integer estimates enter as inputs. No independent
verification tier or Lean declaration is claimed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
supplies the separation and completion argument, proved here
on the finite interval using the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three (library status “claims checked”).
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
supplies the local pair and four-point inequalities of its
proof (1), including their integer certificates, and the two
partitions. [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index|L16028 (c)]] transfers the
strict pair bounds to finite survival. This uses the general
implication there, independent of its application via L15440.

## How to verify

In the [[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_proof|proof]] check the deletion at
the first low multiplier, the finite supply of windows and
the negative margin in (6). Check that both resolutions fit
before bounding the late gain. Follow each projection through
its last required increment. Then run the
[[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/_index|numerical checks]] from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/main.py
~~~

## Roadmap

Shortening the finite interval in Section 2 would reduce the
dominant term in the logarithm of the coefficient.
