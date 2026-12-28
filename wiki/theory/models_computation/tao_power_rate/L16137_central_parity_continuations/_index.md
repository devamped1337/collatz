---
name: theory/models_computation/tao_power_rate/L16137_central_parity_continuations
desc: |
  After fixing a central odd count, each specified parity
  continuation has the fair count to rapid additive accuracy
  through 70.244 percent of the free length. A single image
  forces a failure above a slightly larger fraction.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16137
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers. Use
  binary logs. Let m tend to infinity. For integers x0>=1,
  K>=0 take x=x0+3^K u on integers 0<=u<2^m. Fix k=m/2+o(m)
  and K=o(m), uniformly under any specified sublinear bounds.
  Write N_k(a) for the number with exactly k odd departures
  before m and T^m x=a mod 2^ell, ell>=0 integral. For every
  fixed P>0, uniformly over a and ell<=.70244m,
  2^(ell-m) N_k(a)=2^(-m) binom(m,k)+O_P(m^(-P)) and
  log N_k(a)=m-ell+o(m). The first estimate gives relative
  accuracy O_P(m^(-P)) for any inverse polynomial lower
  bound on the binomial probability. For all ell>=0,
  log max_a N_k(a)>=m-min(ell, B m)-o(m), B=1-log(3/2)/2.
  Already one exact image at time m has multiplicity at
  least 2^((1-B)m-o(m)) on this count slice.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14505, L15431, L15505]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16137_central_parity_continuations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16137_central_parity_continuations/_proof|_proof]]: Cut at maximum contraction. Rigidity at one inverse
target handles short remainders. For long remainders
estimate two convolutions using a recursion on seven
trits, then construct a large fiber at a single image.

[[theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/_index|evidence/]]: Certify the seven-trit recursion on every unit state
and the two entropy inequalities on their full ranges.
Compare continuation counts with the affine formula.

***

**Prescribing a central odd count extends the range of uniform
continuation estimates.**

## Statement

Assume the rational Subspace Theorem at infinity, two and three.
For the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$ on positive
integers, let $J_m(x)$ count the odd sites among $T^i x$ for
$0\le i<m$. Use binary logarithms. Take integers
$$
 x=x_0+3^K u,\quad x_0\ge1,\quad 0\le u<2^m,\qquad
 K\ge0,\quad K=o(m),\quad k=m/2+o(m).
$$
All estimates as $m\to\infty$ are uniform in the translate, under
any fixed sublinear upper bounds for $K$ and $|k-m/2|$.
For each integer $\ell\ge0$ and residue $a$ modulo $2^\ell$ put
$$
 N_k(a)=\#\{u:J_m(x)=k,\ T^m x\equiv a\bmod 2^\ell\},\qquad
 \pi_k=2^{-m}\binom mk .
$$
Each such residue specifies one word of $\ell$ departure
parities beginning at time $m$.

Put $\beta=.70244$ and $B_*=1-\frac12\log(3/2)$.
For every $P>0$, uniformly over all $a$ and $0\le\ell\le\beta m$,
$$
 \begin{aligned}
    2^{\ell-m}N_k(a)&=\pi_k+O_P(m^{-P}),\\
    \log N_k(a)&=m-\ell+o(m).
 \end{aligned}                                                   \tag{1}
$$
In particular when $\pi_k\ge m^{-A}$ for fixed $A$, the relative
error against $2^{m-\ell}\pi_k$ is $O_{A,P}(m^{-P})$ for
every $P>0$. This includes $|k-m/2|\le C\sqrt{m\log m}$ for fixed $C$.

For all $\ell\ge0$, even with no upper bound,
$$
          \log\max_a N_k(a)\ \ge\ m-\min(\ell,B_*m)-o(m).        \tag{2}
$$
There is a single positive integer $y$ with at least
$2^{(1-B_*)m-o(m)}$ starts of the specified count satisfying
$T^m x=y$. Hence for $\ell\ge(B_*+\epsilon)m$ with any fixed
$\epsilon>0$ the largest count exceeds $2^{m-\ell}$ by an
exponential factor.

## What it says

For example, after requiring exactly $m/2$ odd departures in an
even number $m$ of free steps, the next $\lfloor .70244m\rfloor$
specified parities cost a factor $2^{-\lfloor .70244m\rfloor}$
up to rapid relative error. Uniformity includes the least
frequent word. Even on much thinner central slices every word
in that range has the same exponential rate.

## What it does not give

For superpolynomially small $\pi_k$ the additive estimate alone
does not give a relative estimate. The exact cutoff between
$\beta$ and $B_*$ remains open here. Prescribing parities
counts visits to residue classes. This gives no first-visit
estimate for the integer one.

## What was on file and what is new

At a fixed count, [[theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count/_index|L14145]]
and [[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501 (c)]]
give log counts through $28m/87$ and $47m/142$ under their
respective count hypotheses.
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504]]
covers more general restrictions on a short linear range.
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|L15505]]
gives the rapid additive estimate through $(\log(3/2))m$
for $k\ge .41m$ and the sharp cutoff without fixing a count.
Its typical part reaches farther. Here an estimate for
atypical central words extends the full slice to (1), and
a family of trajectories with a common final run of odd
steps gives (2).

**The search behind "new".** The corpus comparison covered
the ledger and the theory and research entries for parity
continuations, fixed odd counts, central slices and first
visits, including the fractions above. There is no outside
priority claim or external literature search.

## Standing

The working arguments supplied the common image construction,
the split at maximum contraction and the weighted trit estimate.
GPT-6 as card author reconstructed the proof, used exact-count
entropy rigidity for short remainders and wrote the finite
certificates. No independent verification record is filed here.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_proof|L15505, The typical contribution, (3)]]
supplies the comparison on typical block profiles. Its estimates
using signed histories are not needed.
[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|L15431, Exact counts and interior observations]]
gives the entropy bound and the one-bit consequence at equality.
[[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
supplies the lower bound at one prescribed target in a starting
class. These are inputs at the indicated scope. The proof uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
also directly in fixed dimension. The library checked the
statement and imports the theorem. The thresholds are ineffective.

## How to verify

Read the [proof](_proof.md) and check the norm recursion and
the scalar comparison with the [evidence](evidence/_index.md).
Both modes include the entire proof arithmetic.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/main.py
```

## Roadmap

The remaining question is whether a concentration more
efficient than the single image in (2) can occur in a
residue class before that threshold.
