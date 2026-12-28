---
name: theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count
desc: |
  On a balanced parity word, require more odd than even
  departures in each of the last short suffixes. With
  either of two cutoffs the reciprocal sums on opposite
  sides of the balance scale give the extra cycle and
  escape densities.
tags: []
sources: []
id: L15696
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let J_i
  count odd departures before i and V_i=2J_i-i. Write C
  for starts entering cycles other than {1,2} and E for
  starts never repeating a site. Their natural densities
  p,e exist. For even n>=2 put m=floor(n^(2/3)), h=n^(9/20),
  c=ln(4/3)/2, X=exp(cn), D_r=V_n-V_(n-r). Require V_n=0
  and D_r>0 for every 1<=r<=m. In A_n require in addition
  x<=2^n and D_m>=h. In B_n require instead only
  x<=X exp(sqrt(n) ln n) in addition to the common tests.
  For F=A_n or B_n as even n tends to infinity, the sums
  of 1/x over x in F with x<=X and x>X tend respectively
  to cp and ce. In the first sum the mass outside C tends
  to zero, and in the second the mass outside E tends to
  zero. Either total has zero lower limit iff every start
  reaches one. Also #A_n/2^n<=exp(-h^2/(2m)).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13889, L14130]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_proof|_proof]]: Bound atypical trailing counts at a strict tilted minimum.
Control later drops by a second cut for the shorter input
range. At permanent minima each positive count level gives
one record date.

[[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/_index|evidence/]]: Compare balanced words and actual paths, check reflection
counts with and without the height condition, and factor
strict arrivals at their first drop.

***

**One balanced count and a test on its last departures
separate the two ways to miss one.** Split the selected
starts by their initial size. The lower range measures
entry into extra cycles and the upper range measures
escape. All retained weights are $1/x$.

## Statement

On positive integers take $T(2v)=v$, $T(2v+1)=3v+2$.
Let $C$ be the set entering cycles other than $\{1,2\}$,
and $E$ the set never repeating a site, equivalently
tending to infinity. Their natural densities $p,e$ exist.
Let $J_i(x)$ count odd departures among $x,\ldots,T^{i-1}x$
with $J_0(x)=0$. For even $n\ge2$ put
$$
 \begin{aligned}
 V_i&=2J_i-i,& D_r&=V_n-V_{n-r},\\
 m&=\lfloor n^{2/3}\rfloor,& h&=n^{9/20},\\
 c&=\tfrac12\ln(4/3),& X&=\exp(cn).
 \end{aligned}
$$
Require $V_n=0$ and $D_r>0$ for every $1\le r\le m$.
Thus $V_i<0$ for $n-m\le i<n$. Add one of the following
two sets of conditions.

* For $A_n$ take $x\le2^n$ and $D_m\ge h$.
* For $B_n$ take $x\le X\exp(\sqrt n\ln n)$, with no
  further condition on $D_m$.

For either $F_n=A_n$ or $F_n=B_n$, as even $n\to\infty$,
$$
 \left(\sum_{\substack{x\in F_n\\x\le X}}\frac1x,\quad
       \sum_{\substack{x\in F_n\\x>X}}\frac1x\right)
            \longrightarrow (cp,ce).                            \tag{1}
$$
The first sum restricted to $x\notin C$ and the second
restricted to $x\notin E$ both tend to zero. For either
selection, the total has zero lower limit if and only
if all positive starts reach one. Also
$|A_n|/2^n\le\exp(-h^2/(2m))$.

## What it says

For each fixed permanent tilted minimum missing one,
the suffixes of length at most $m$ that pass the test
end at strict new maxima of the imbalance walk from
that minimum. Longer suffixes contribute vanishing
mass. Each positive level is reached for the first
time exactly once. Summing
the resulting Gaussian weights gives the full limiting
mass of that minimum, times $c$. The product of the
odd departure corrections decides which side of $X$
carries that mass.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
uses the same split at $X$ on the full period. It
subtracts the contribution of two even final departures
from that of two odd ones. Here a longer suffix condition
selects a subset of the latter with no subtraction.
[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|L15527]]
uses positive weights depending on the starting height
at balance to obtain moments of the cycle laws.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
requires nonpositive imbalance throughout the word and
varies the final deficit. In (1) only the last $m$ steps
approach balance strictly from below. The height condition
on $D_m$ allows the whole binary period. A second cut at
a tilted minimum permits the shorter input range without
that condition.

## What it does not give

The small fraction of selected words in $A_n$ does not
control the weight of small starts. No vanishing bound
on either total is proved. The result does not remove
the height test throughout the full binary period.

## Standing

Proved at tier 0, recorded by Plasma AI. The final section
of *A summable signed recursion for one primitive conductor*
supplies both selections and their proof. The auxiliary
arguments come from *Two counts at a logarithmic threshold*,
*One prescribed count measures the full cyclic density*,
and *Central positive powers and the upper harmonic excess*.
Two GPT-6.3 Astra readers independent of the source writer
and card author checked the argument for $A_n$ under the
stated inputs. Their readings did not cover $B_n$. The
card author derived both cases, including the first drop,
the finite survival bounds, and the second cut for $B_n$.
A separate GPT-6.3 Astra reader checked both cutoffs
and both classification statements in this proof.
The upstream results were taken at their stated scope.
No independent verification tier is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the law of the earliest global tilted minimum,
positive mass at each head, and the invariant densities.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product on escaping paths. Both are tier 0.
In `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`strict_bands_rows`, `strict_bands_variation`,
`strict_bands_measure`, and `strict_size_law` give the
strict arrival measures, the summable errors, their
limit, and its normalization at tilt $1/16$.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_proof|proof]]
check the union over lengths in (5), the reciprocal sum
in one residue class in Section 3, and the parity and
factor of two in Section 4. Run the
[[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/_index|finite checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/main.py
~~~

## Roadmap

Can one bound the total reciprocal mass of $A_n$ or
$B_n$ by $o(1)$ along any unbounded sequence of even dates?
