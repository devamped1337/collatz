---
name: theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows
desc: |
  A product test for periodic bit biases gives a continuous
  ternary density, finite variation of the inverse rows in
  Wiener norm, and summable errors for centered source residues.
  At constant bias the test covers 0 < p < 1/5.
tags: []
sources: []
id: L15474
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Let d>=1 and let 0<p_i<1 be periodic with period d. Put q_i=1-p_i.
  Suppose the product of q_i^2+9p_i^2 over a period is <1.
  On Z_3 with Haar probability let A_p g(y)=(1-p)g(2y)
  +3p 1_{y=2 mod 3}g((2y-1)/3). Set P_{i,n}=A_{p_i}...A_{p_{i+n-1}}
  and P_{i,0}=I. For independent bits of successive biases p_i,
  p_{i+1},... let s_j be their one positions starting at 1.
  The law of sum_{j>=1}3^(j-1)2^(-s_j) has a continuous density
  F_i with absolutely summable Fourier coefficients, zero on 3Z_3,
  and bounded away from zero on the units. F_i=A_{p_i}F_{i+1}.
  For each i, P_{i,n}1 tends to F_i in the norm given by the sum
  of the absolute Fourier coefficients, with summable norms of
  successive differences. For every locally constant g of integral
  zero, the norms of P_{i,n}g are summable. For every continuous
  g, P_{i,n}g tends uniformly to F_i times the integral of g.
  At constant p the product hypothesis is 0<p<1/5.
  [map: inverse shortcut T]
status: proved
tier: 0
depends_on: [L15043]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/_proof|_proof]]: Split entire subblocks after revealing one count per phase
in each. Two conditional square integrable densities give
absolute Fourier summability. Forcing a run of ones isolates
disjoint bands for a source residue.

[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence/_index|evidence/]]: Enumerate a periodic split, check its two expectations,
and recover each source residue modulo nine from the
translated offset. Certify one choice of large block sizes.

***

**A periodic choice of the odd-step probability can give absolute
Fourier summability even when some phases exceed one fifth.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and three.
Use Haar probability $\lambda$ on $\mathbb Z_3$. Write
$\mathcal W$ for the Wiener algebra of continuous functions with
$\|g\|_{\mathcal W}=\sum_\chi|\widehat g(\chi)|<\infty$, summing over
all continuous characters. Let $p_i\in(0,1)$ have period $d\ge1$,
put $q_i=1-p_i$, and suppose
$$
                     \prod_{i=1}^d(q_i^2+9p_i^2)<1.             \tag{1}
$$
Define
$$
\begin{aligned}
 A_p g(y)&=(1-p)g(2y)+3p\mathbf1_{y\equiv2\bmod3}\,g((2y-1)/3),\\
 P_{i,n}&=A_{p_i}\cdots A_{p_{i+n-1}},\qquad P_{i,0}=I .
\end{aligned}
$$
The second term is taken only on its indicated class. Start at
any phase $i$. In a sequence of independent bits of biases
$p_i,p_{i+1},\ldots$ let $s_j$ be the positions of the ones,
counting from one. Then
$$
                  Y=\sum_{j\ge1}3^{j-1}2^{-s_j}\in\mathbb Z_3
$$
has a density $F_i\in\mathcal W$, zero on $3\mathbb Z_3$ and
bounded away from zero on its complement. It satisfies
$F_i=A_{p_i}F_{i+1}$. In Wiener norm $P_{i,n}1\to F_i$ and
$$
             \sum_{n\ge0}\|P_{i,n+1}1-P_{i,n}1\|_{\mathcal W}<\infty.
$$
For locally constant $g$ with $\int g\,d\lambda=0$ one has
$\sum_{n\ge0}\|P_{i,n}g\|_{\mathcal W}<\infty$. For every
continuous $g$, $P_{i,n}g\to F_i\int g\,d\lambda$ uniformly.

## What it says

For biases $1/10,2/9$ the two factors in (1) have product
$(9/10)(85/81)=17/18$. At constant bias the condition reduces
to $0<p<1/5$. For the shortcut $T(2x)=x$, $T(2x+1)=3x+2$
write $J_n(x)$ for the number of odd departures before step $n$.
At constant bias, for every fixed residue class $a\bmod 3^b$,
$$
 (1-p)^n
 \sum_{\substack{T^n x=y\\ x\equiv a\bmod3^b}}
          \left(\frac{3p}{1-p}\right)^{J_n(x)}
       \longrightarrow 3^{-b}F_1(y)
$$
uniformly over all positive target integers $y$. This is the
limit for the indicator of the source class. It provides a short
route to the Bergman case of
[[theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/_index|L15475 on shift similarity]].

## What it does not give

The proof does not decide continuity or absolute Fourier
summability when (1) fails. The estimate describes
the set of inverse paths with weights. It places no bound on the
first visit to one from a specified start.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
gives exponential rates of full inverse levels at constant weight.
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
conditions on counts in equal blocks. Here the split into two
independent random offsets applies after revealing a count for
each phase in each subblock. The summability for source classes
uses a forced run and disjoint Fourier bands.

**The search behind "new".** On 2026-12-26 the claim ledger,
theory, research, and library were searched for periodic biases,
periodic tilts, conditional offsets, weighted inverse levels,
tilted rows, Wiener norm, Wiener algebra, conductor bands, and
$q^2+9p^2$. No matching periodic product criterion was found.
No literature search was made.

## Standing

Proved, tier 0. An Astra writer's notes give the constant-bias
argument. A separate Astra reader checked those notes, and
another Astra reader checked the extension to periodic biases.
The readers are distinct from the Astra card author. Independence
from the original writer is unspecified. The author read the
constant-bias text in full, rederived its argument, and derived
the extension in the [proof](_proof.md). No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
supplies the conditional square integrability and finite expected
squared norm for each set of subblocks, using moment parameter one.
This uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three through the small-input entropy
estimate in the
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_proof|moment argument of L15032]].
The dimension is fixed at each use. The library has checked
the statement and imports the theorem. The proof of L15043 is
taken at its recorded standing.

## How to verify

Check (2) of the proof with the total count, including the frozen
bits. Check (6) with the sign of the shift and with the length of
the forced run measured in whole words.
[[theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence/_index|The finite checks]]
test both steps with exact arithmetic.

## Roadmap

The argument establishes the stated product test. It leaves
necessity of the test for periodic Wiener summability undecided.
