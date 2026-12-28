---
name: theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product
desc: |
  The logarithm of the meeting product has a limiting
  distribution over cost thresholds. Each escape contributes
  an interval and each cycle a mass at infinity. Changes of
  powers of normalized inverse offsets isolate escape.
tags: []
sources: []
id: L15543
statement: |
  Use the positive shortcut map T, unit set U, odd return S,
  inverse maxima L_n, offsets M_n, periods Q_n=6*3^n,
  lists V_n, component costs ell_E and ell_C, and counts
  W_n, J_n, e and J of L15542. Give each y in V_(n+1) Lebesgue
  measure on [L_n(y),L_(n+1)(y)) and sum to get nu_n on the
  compactified half-line. As n tends to infinity, nu_n tends
  weakly to e(t) dt plus (sum_C ell_C) delta_infinity, including
  the cycle of one. The sum restricted to escaping components
  tends to e(t) dt in total variation. In L^1(0,infinity),
  W_n tends to e and J_n to J. The integral of J is
  sum_E ell_E + sum_(C other than one) ell_C.
  Extend M_n by ternary residue modulo 3^(n+1), with zero
  on multiples of three. For Haar probability m let
  c=(ln 3)/2 times the integral of lim M_n against m.
  For each fixed real p>=1 put Z_n(p)=sum_(y in V_n)(M_n(y)/y)^p
  and H_n=sum_(y in V_n)L_n(y). Then Z_(n+1)(p)-Z_n(p)
  tends to sum_E (1-exp(-ell_E))^p + [p=1] c, and H_(n+1)-H_n
  tends to sum_E ell_E + sum_C ell_C + c. The same limits hold
  for Z_n(p)/n and H_n/n respectively. For p>1 both power
  limits also hold summing over all U. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14168, L15542]
created: 2026-12-26T11:31:50Z
updated: 2026-12-26T11:45:48Z
---

# theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof|_proof]]: The lower bounds for escapes and fixed cycles exhaust the
known limiting mass. Average the two new translates over
shorter periods of the offset to find their linear term.

[[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence/_index|evidence/]]: Sweep the interval endpoints in rational coordinates and
compare the integrals with direct products and power sums.

***

**Distribute the logarithm of each successive ratio over the
interval between the two costs. A cycle sends its share to
infinity. Each escaping component gives a finite interval.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and $Sx$
the odd part of $3x+1$ for positive odd $x$. As in
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|L15542]],
put $U=\{x\ge1:\gcd(x,6)=1\}$, $d(x)=\ln(1+1/(3x))$, and
$$
 \begin{aligned}
 L_n(y)&=\max_{\substack{x\in U\\S^nx=y}}
                  \sum_{i=0}^{n-1}d(S^ix),&
 M_n(y)&=y(1-e^{-L_n(y)}),\\
 Q_n&=6\cdot3^n,& V_n&=U\cap[1,Q_n).
 \end{aligned}
$$
Here $n\ge0$ is integral, $y\in U$, and paths may repeat.
Components are classes under meeting at possibly different
dates. On each escaping component $E$ write $\ell_E$ for
the supremum over its units of the full forward sum of $d$.
On a cyclic component $C$ write $\ell_C$ for the sum over
its least odd period $p_C$. Include the component $C_1$ of
one unless specified. Put $e(t)=\#\{E:\ell_E>t\}$ for $t>0$.

On the compactified half-line $[0,\infty]$ define measures
$$
 \nu_n(dt)=\sum_{y\in V_{n+1}}[L_n(y)\le t<L_{n+1}(y)]\,dt.
$$
They converge weakly as finite measures,
$$
          \nu_n\ \Longrightarrow\
          e(t)\,dt+\left(\sum_C\ell_C\right)\delta_\infty.     \tag{1}
$$
The sum restricted to targets in escaping components
converges to $e(t)\,dt$ in total variation. For $n\ge1$
let $W_n(t)$ be the density above after omitting targets
of odd period at most $n+1$. Put
$$
 J_n(t)=W_n(t)+\sum_{\substack{C\ne C_1\\p_C\le n+1}}
                   p_C[t<\ell_C/p_C],\qquad
 J(t)=e(t)+\sum_{C\ne C_1} p_C[t<\ell_C/p_C].
$$
Then $W_n\to e$ and $J_n\to J$ in $L^1(0,\infty)$, with
$$
        \int_0^\infty J(t)\,dt
         =\sum_E\ell_E+\sum_{C\ne C_1}\ell_C .                \tag{2}
$$

Extend $M_n$ by residue modulo $3^{n+1}$ to the ternary
integers $\mathbb Z_3$, with zero on multiples of three.
Use Haar probability $m$ and set
$$
 c=\frac{\ln3}{2}\int_{\mathbb Z_3}\lim_{n\to\infty}M_n\,dm,
 \qquad Z_n(p)=\sum_{y\in V_n}\left(\frac{M_n(y)}y\right)^p,
 \qquad H_n=\sum_{y\in V_n}L_n(y).
$$
The constant is finite. For each fixed real $1\le p<\infty$,
$$
 \begin{aligned}
 \lim_n(Z_{n+1}(p)-Z_n(p))
    &=\lim_n Z_n(p)/n
      =\sum_E(1-e^{-\ell_E})^p+[p=1]c,\\
 \lim_n(H_{n+1}-H_n)
    &=\lim_n H_n/n=\sum_E\ell_E+\sum_C\ell_C+c .
 \end{aligned}                                                 \tag{3}
$$
For $p>1$ both power limits hold also with $U$ replacing $V_n$.

## What it says

For the limiting meeting product $P$, the integral in
(2) is $\ln((3/4)P)$ since $\ell_{C_1}=\ln(4/3)$. At $p=2$ the
finite-list sums in (3) are rational and their increments
tend to zero exactly in the absence of escape. They discard
the contribution of every cycle. For the powers at $p=1$
the two additional translates of the old list supply $c$.

## What it does not give

The moment estimate on the ternary integers gives a rate
for the translates alone. It gives no rate for (1).
For a **unit** $x$ and $1\le i\le n$,
$$
 \frac{M_n(S^i x)}{S^i x}\ge 1-e^{-d(x)}=\frac1{3x+1}.
$$
Indeed the path of length $i$ starts at $x$ and can be
extended backwards. If $Sx,\ldots,S^nx$ are distinct, their
contribution to the sum over all units is at least
$n/(3x+1)^p$. For the nonunit $3$ we have $S3=5$ but
$M_1(5)/5=1/40<1/10$, since the least admissible gap is
three. A bound from averaging uniformly over ternary
residues does not remove an individual escaping orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]]
and [[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168]]
already give the scalar limit of the product.
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]]
identifies the factors by components. The
[[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_index|mixtures in L14081 (3)]]
recover the same escape suprema paired with densities.
The [[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|threshold law in L14536]]
and [[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|power increments in L14523]]
use reciprocal **sums** over visitors. Here the intervals
come from successive **maxima** over a unit inverse tree.
Their positions separate the cycle and escape parts of the
product. The growing list has an additional term in (3)
even under full convergence.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for
meeting products and ratios, adjacent inverse maxima,
greatest offsets, threshold counts, $M_n(y)/y$, and
$1-e^{-\ell_E}$. This was a corpus comparison with no
outside literature search.

## Standing

Recorded by Plasma AI at tier 0. An Astra writer supplied
the profile, the power and logarithmic limits, and a proof
using permanent maximizing sources. A separate Astra reader,
independent of the writer and the card author, read the
whole argument and also gave a proof by comparison of total
masses. The card author (Astra) read the whole text and
derived the mass comparison, the moment estimate, and the
translate calculation. The scalar product theorem is used
as recorded. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_index|L15542, tier 0]]
gives the fixed-threshold counts, the period, and finiteness.
[[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168, tier 0]]
gives the limit of the total mass after taking logarithms.
The proof derives the moment estimate by the word sum of
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_proof|L13832]]
and uses no first-crossing estimate from that argument.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/_proof|proof]]
check that the mass lower bounds concern disjoint parts.
Check the factor one half by including all odd representatives
before zeroing the multiples of three.
The [[theory/models_computation/tao_power_rate/L15543_profile_of_the_meeting_product/evidence/_index|exact finite check]]
compares the two ways of computing product and power changes.

## Roadmap

To exclude escape by the square increments, one would need
an upper bound tending to zero along unbounded depths. To
exclude extra cycles as well, (2) would have to vanish.
