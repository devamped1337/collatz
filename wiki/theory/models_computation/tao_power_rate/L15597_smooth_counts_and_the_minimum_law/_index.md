---
name: theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law
desc: |
  Smooth strict arrival counts have errors smaller than every
  inverse power of log size on shrinking intervals. The same
  error holds in sum over all first tilted minima.
tags: []
sources: []
id: L15597
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Take A_z, b_z from L15591 and Lambda, varpi from L14130,
  with tilt 1/16. Subtract varpi(z)/(s-1) from
  sum_(Lambda(x)=z) x^(-s). On Re s>=1 the resulting family
  has continuous derivatives of all orders in the sum norm.
  Take real smooth g supported in [0,1/2] of integral one,
  L tending to infinity, h=L^(-alpha), L<=a<=L+ln 2 and
  K(u)=g((u-a)/h)/h. For 0<=alpha<25/206 and every P>0,
  sup_z |sum_(x in A_z) (z/x)K(ln(x/z))-b_z/ln 2|
  and sum_z |sum_(Lambda(x)=z) K(ln x)/x-varpi(z)|
  are O_(g,alpha,P)(L^(-P)), uniformly in a. More generally
  this holds for 2 alpha tau<1 with alpha>=0 if
  dist(k log_2 3,Z) >> k^(-tau) for positive integers k.
  For each alpha>0 the first error tends to zero uniformly
  in a iff k^(1/(2 alpha)) dist(k log_2 3,Z) tends to infinity.
  For invariant E and 1<s<=2 real, sum_(x in E)x^(-s)/zeta(s)
  equals (1+O(s-1)) sum_(z in E)varpi(z)^s uniformly in E.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13786, L14130, L15591]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_proof|_proof]]: Subtract the residue in the renewal equation. Bound the
boundary derivatives before summing over the minimum
labels and detect resonances after smoothing.

[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/_index|evidence/]]: Compare the signed offset calculation to direct iteration
and check nontrivial minimum labels divisible by three.

***

**One fixed smooth test detects the same obstruction to
short intervals as sharp counts do.** Below the critical
power, smoothing gives every inverse power of log size,
even in the sum of errors for the entire minimum law.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
Let $\Lambda(x)$ be the site at the earliest minimum of
$2^{t/16}T^t x$, $t\ge0$, and $\varpi$ its limiting
probability law from
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
For any positive integer $z$, let $\mathcal A_z$ consist
of the starts arriving at $z$ at some date $t\ge0$ with
$T^{t-i}x>2^{i/16}z$ for $1\le i\le t$. Use
$b_z$ from
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_index|L15591]]
and put $\beta_z=b_z/\ln2$. Thus $\beta_z$ vanishes for
multiples of three and is comparable to one otherwise.
It equals $z\varpi(z)$ when $\Lambda(z)=z$.

**Smooth counts.** Fix a real $C^\infty$ function $g$
supported in $[0,1/2]$ with integral one. For real
$L\to\infty$ put $\delta=L^{-\alpha}$,
$L\le L'\le L+\ln2$ and
$K(u)=\delta^{-1}g((u-L')/\delta)$. If
$0\le\alpha<25/206$, then for every $P>0$,
$$
 \begin{aligned}
 &\sup_{z\ge1}
 \left|\sum_{x\in\mathcal A_z}(z/x)K(\ln(x/z))-\beta_z\right|\\
 &\quad+\sum_{z\ge1}\left|
 \sum_{\Lambda(x)=z}\frac{K(\ln x)}x-\varpi(z)\right|
               \ll_{g,\alpha,P} L^{-P}.
 \end{aligned}                   \tag{1}
$$
Both estimates are uniform in $L'$. In the count version,
replace $z/x$ and $1/x$ by $e^{-L'}$ and multiply both
main terms by $\int e^{\delta t}g(t)\,dt$.
More generally (1) and its count version hold whenever
$\alpha\ge0$, $2\tau\alpha<1$ and
$\|k\theta\|\gg k^{-\tau}$ for all positive integers $k$,
where $\theta=\log_2 3$ and $\|\cdot\|$ denotes distance
to the nearest integer. Constants may then depend on
the last bound.

For **each** such test $g$ and **each** $\alpha>0$, the
first error in (1) tends to zero uniformly in $L'$ if and
only if
$$
        k^{1/(2\alpha)}\|k\theta\|\longrightarrow\infty
                    \qquad(k\to\infty).                   \tag{2}
$$
This equivalence holds for the count version as well.
The necessity concerns the supremum over targets.

**Dirichlet series.** For $\Re s>1$ set
$Z_z(s)=\sum_{\Lambda(x)=z}x^{-s}$.
The vector $(Z_z(s)-\varpi(z)/(s-1))_{z\ge1}$ has continuous
derivatives of every order up to $\Re s=1$, in the sum
of absolute values. In $1\le\Re s\le3/2$ the norm of
derivative $j$ is $O_j((1+|\Im s|)^{1+2\tau(j+1)})$
under the bound above. The same holds uniformly in $z$
for $\sum_{x\in\mathcal A_z}(z/x)^s-\beta_z/(s-1)$.

**Rare invariant sets.** Let $x\in E$ iff $Tx\in E$,
$d(E)=\varpi(E)$ and $Z_E(s)=\sum_{x\in E}x^{-s}$.
Uniformly in such sets and real $1<s\le2$,
$$
 \frac{Z_E(s)}{\zeta(s)}
   =(1+O(s-1))\sum_{z\in E}\varpi(z)^s
   \asymp\sum_{z\in E}\varpi(z)^s.
$$
The right derivative of this ratio at one is
$\sum_{z\in E}\varpi(z)\ln\varpi(z)+O(d(E))$,
using $0\ln0=0$. For nonempty $E$ and $\pi$ with masses
$2f(y)$ on odd $y$ from
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
$$
 \pi(E)\asymp\sum_{z\in E}\varpi(z)^2\le d(E)^2,
 \qquad \pi(E)\ll d(E)/\min E.
$$
The constant one applies to the sum of squares.

## What was on file and what is new

L15591 has the width criterion for sharp intervals of
varying lengths. Here one fixed smooth test still detects
every failure in the power range. The rapid error for the
smooth test comes from the strict row transform.
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]]
treats sharp cutoffs for more general labels and offsets.
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
and the accompanying paper's `entrance_rates.tex` use
the related averaging equation for first entry.
[[theory/models_computation/tao_power_rate/L15444_harmonic_discrepancy_in_residue_classes/_index|L15444]]
studies harmonic sums in residue classes. Here we bound
all derivatives after subtracting each individual pole.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
already compares real Dirichlet sums for invariant sets
at tilt $1/128$ on odd starts. We use tilt $1/16$ and
also give the derivative error relative to density.

## What it does not give

Smooth boundary values need not give continuation across
the line. The obstruction uses varying targets. It does
not prove necessity for one fixed target or for the full
minimum law. The error in (1) is absolute and concerns
smooth tests. These estimates leave the density of the
starts that miss one undetermined.

## Standing

Proved at tier 0, recorded by Plasma AI. The working text
*A Dirichlet series for every union of components* supplied
the scalar identity, the assignment of multiples of three
and the real comparison. A source reader using GPT-6.3
Astra examined the renewal equation, omitted labels, head
moments and derivative estimate. Two further readers using
GPT-6.3 Astra examined the source here. One also checked
the proposed derivative exponent and both rapid bounds.
These readers were distinct from the source and card
authors. The card author derived the
proof here, including the sum norm on the actual labels,
the derivative estimates and the passage from a varying
interval to a single smooth test in both directions.
The input estimates were applied at their stated scope.
No formal proof or verification record is claimed.

**Dependency roles.** L15591 supplies the strict rows and
their variation estimate in §1, the spacing criterion and
the periodic approximation with a nonvanishing coefficient
in §5. L14130 identifies the residues at the minimum labels
and the densities of invariant sets. L13786 is used only
for the last comparison in §6. The accompanying paper's
`lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`
supplies the specific numerical range in (1). The bounds
in terms of $\tau$ are independent of that estimate.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_proof|proof]],
check the cancellation at zero and the derivative loss
in (5). Check the sum over multiples of three before
regrouping, and the averaged displacement error in §5.
The [[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/_index|evidence]]
checks the finite transform, the minimum partition and
the terminal row in the residue calculation.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/main.py
~~~

## Roadmap

Can the varying-target obstruction be detected by one
fixed positive target in this smooth test?
