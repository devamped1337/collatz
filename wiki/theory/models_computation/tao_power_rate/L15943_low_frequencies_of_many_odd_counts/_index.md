---
name: theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts
desc: |
  A bounded function of many odd counts on one input
  has little Fourier mass near zero. Use several separated
  shifts at each of many lengths under hyperplane
  nonvanishing.
tags: []
sources: []
id: L15943
statement: |
  Assume the hyperplane nonvanishing hypothesis (H) of
  L15422. On integers use T(2x)=x, T(2x+1)=3x+2, with
  J_n counting odd departures in n steps. Put
  gamma=1-(log_2 3)/2 and A=(ln n/ln ln n)^(1/7).
  There exist absolute c,d>0 such that for all sufficiently
  large integers n and 1<=ell<=d sqrt(A), take positive
  odd integers S_i with log_2 S_i<=3 n^.65 and arbitrary
  integers I_i for 1<=i<=ell. Let G(y) be any complex
  function of the vector (J_n(S_i y+I_i))_i with |G|<=1.
  Use centered frequencies r modulo 2^n and Fourier
  coefficients normalized by averaging over this period.
  Then the sum of |G-hat(r)|^2 over
  0<|r|/2^n<=2^(-gamma n-n^.67) is at most
  n^(-c A/ell^2), uniformly. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15422, L15425]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_proof|_proof]]: Discard the same exceptional lengths for all characters.
Draw separated cells without replacement. In time order
one successful comparison cancels every continuation.

[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/_index|evidence/]]: Check centered character digits, the displacement at
a cell, and equality under every later translation
for finite lists of common inputs.

***

**Under (H), the squared mass at low nonzero frequencies
falls faster than every fixed inverse power of $n$ when
$\ell=o(\sqrt A)$.** At the upper end of the stated range
the bound saves a fixed power.
All the rows read the same input. Their slopes and shifts
may differ, and repeated rows are allowed.

## Statement

Assume the hyperplane nonvanishing hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
On integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_n$
count odd departures in $n$ steps. Put
$$
 \gamma=1-\tfrac12\log_2 3,\qquad
 A=\left(\frac{\ln n}{\ln\ln n}\right)^{1/7}.
$$
There are absolute $c,d>0$ with the following property.
For all sufficiently large integers $n$ take
$1\le\ell\le d\sqrt A$ rows, positive odd integers $S_i$
with $\log_2 S_i\le3n^{.65}$ and arbitrary integers $I_i$.
For any complex $\psi$ on $\{0,\ldots,n\}^\ell$ with
$|\psi|\le1$ write
$$
 G(y)=\psi\big((J_n(S_i y+I_i))_{i=1}^\ell\big),\qquad
 \widehat G(r)=2^{-n}\sum_{y=0}^{2^n-1}G(y)e^{-2\pi i ry/2^n}.
$$
Use centered residues $-2^{n-1}\le r<2^{n-1}$. Uniformly,
$$
 \sum_{0<|r|/2^n\le 2^{-\gamma n-n^{.67}}}
                     |\widehat G(r)|^2\le n^{-cA/\ell^2}.       \tag{1}
$$

## What it says

For $\ell=o(\sqrt A)$ the exponent tends to infinity.
Even at the stated upper limit the estimate saves a
fixed power. The slopes include $\alpha_i3^{e_i}$ for
positive odd $\alpha_i$ and nonnegative integer $e_i$
with $\log_2\alpha_i,e_i\le n^{.65}$.

## What it does not give

The bound excludes frequency zero. It permits complete
dependence among the counts and gives no estimate here
for functions of the unreduced terminal sites.

## What was on file and what is new

The proposition `prop_low_frequency_mass` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`
gives any fixed inverse power with fixed row count and
fixed odd factors, allowing powers of three to vary.
Its frequency cutoff uses $n^{.8}$ in place of $n^{.67}$.
Here (H) lets us increase the number of shifts per
length. This gives a growing exponent and allows more
rows in a wider frequency interval.
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
identifies the underlying digits as carries. We need
only their finite sum identity. This comparison is
internal. No literature search was made.

## Standing

Proved at tier 0 as an implication, recorded by Plasma AI.
The working arguments *Using several separated cells at
every good length* and *Audit of the low-frequency bound
and a faster restart* give the mixed differences and the
growing row count with $\ln\ln n$ in place of $A$.
A separate GPT-6 Astra reader reconstructed that argument
and compared its exceptional scales with the digit bound
below. The card author (GPT-6) derived (1) by choosing
the subdivision from the polynomial exceptional count
and checking the conditioning and losses with that choice.
The preliminary reading did not verify this stronger
rate or the present text. No higher tier is claimed.

**Dependency roles.**
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]]
specifies the assumed hyperplane statement.
[[theory/models_computation/L15425_digit_packing/_index|L15425(1)]]
at tier 0 under that hypothesis bounds the number of bad
scales uniformly over digit lists. The upper estimate in
`eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`
controls rational translations with zero count offset.
These bounds are used at their stated scope. Their proofs
are not verified here.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_proof|proof]]
check that the selected lengths work for every frequency,
that the estimates hold after conditioning only on read
bits, and that equal counts preserve equality of sites
under all later shifts. The
[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/_index|finite checks]]
test the digit and cancellation identities.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/main.py
~~~

## Roadmap

The estimate is conditional on (H). A sharper uniform
bound on the number of exceptional scales in L15425(1)
would permit a larger subdivision in the same argument.
