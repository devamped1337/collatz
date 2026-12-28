---
name: theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/interior
desc: |
  The distant parity suffix also gives asymptotically no
  prediction advantage on residues and logarithmic phases.
  A finite matrix on the residues controls the dependence
  on both initial coordinates.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/interior

***

Use the constant-bias, exact-count case of
[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|L15431]] at the matching lower entropy
bound, with $p\in[p_0,1/2]$. Write $X_i=T^{i-1}x$ and
$e_i=X_i\bmod 2$ for $1\le i\le n$. We extend (4) of
the [bit proof](_proof.md) to the observations
$$
          (e_i,\ X_i\bmod M,\ \{\log_2 X_i\}),\qquad
          M=2^a3^d Q,\quad (Q,6)=1.                          \tag{1}
$$
Here $a,d\ge0$ are fixed integers, $Q\ge1$ is fixed and
the last coordinate is on the circle $\mathbb R/\mathbb Z$.

## 1. The model

Take independent Bernoulli bits $E_i$ of bias $p$ at all
integer dates. Use the residue modulo $2^a$ determined by
$E_i,\ldots,E_{i+a-1}$ by parity lifting. For the residue
modulo $3^d$ take the distances $t_1<\cdots<t_d$ to the last
$d$ ones **before** $i$ and use
$$
                      \sum_{j=1}^d 3^{j-1}2^{-t_j}.
$$
For the residue modulo $Q$ and the circle take independent
uniform $R_i,U_i$ at any one date, independent of the bits,
and set
$$
     R_{i+1}=(3^{E_i}R_i+E_i)/2\bmod Q,\qquad
     U_{i+1}=U_i+\theta E_i\bmod 1,\qquad
                     \theta=\log_2 3 .                        \tag{2}
$$
These maps are bijective and preserve the respective
uniform laws for each bit. This defines a stationary model
in both directions.

The actual residue modulo $2^a$ is given by the same rule.
Indeed each successive bit of a residue toggles the next
parity, since after $j$ steps the coefficient cleared by
$2^j$ is odd. The formula modulo $3^d$ follows by iterating
the shortcut map, since after $d$ odd departures the old
state term vanishes at this modulus. The last $D$ parities
suffice unless fewer than $d$ ones occur. For fixed $D$
the upper limit of the mean probability of that failure
over dates is at most $\Pr(\mathrm{Bin}(D,p_0)<d)$ by (4)
of the bit proof and Jensen, ignoring the initial $D$
dates. This tends to zero as $D$ grows, also in the model.

The actual update modulo $Q$ is exact. The circle update
error is bounded by $C/X_i$ from the odd correction.
We have
$$
                       \sum_i\mathbb E(1/X_i)=o(n).            \tag{3}
$$
Indeed $X_i=z$ prescribes all of its next $L$ parities.
For fixed $z,L$ the upper limit of the mean frequency of
$z$ is at most $(1-p_0)^L$ by the bit result. Sum first
over a fixed bounded range, let $L$ grow, then increase
that range to prove (3).

## 2. Averaging a block of independent bits

For any fixed continuous test on a finite window of (1),
truncate the bit neighborhoods as above. Given these bits,
all the $Q$ and circle coordinates on the window are
functions of their initial values by (2), up to errors
vanishing on average by (3) for the actual paths. Thus
it suffices to consider tests
$$
   \mathbf 1_{\text{specified neighboring bits}}\,
             f(R_i)e^{2\pi\mathrm i m U_i}                    \tag{4}
$$
with integer $m$. Indeed expand on the finite sets and
approximate the remaining continuous periodic functions
uniformly by trigonometric polynomials. One can convolve
with $N^{-1}|\sum_{j=0}^{N-1} e^{2\pi\mathrm i j u}|^2$,
of integral one and uniformly tending to zero off every
neighborhood of zero. At $m=0$ separate the constant
part of $f$, covered by the bit result. Fixed shifts
of the bit window merely shift the gap by a fixed amount.
Every remaining test has model mean zero.

Let $P_e$ act on functions modulo $Q$ by composition with
the permutation in (2). For $m\ne0$,
$$
                (1-p)P_0+p e^{2\pi\mathrm i m\theta}P_1
$$
has spectral radius below one. An eigenvector at modulus
one would give equality in the Euclidean triangle inequality,
hence it would be an eigenvector of both permutations with
eigenvalues of ratio $e^{2\pi\mathrm i m\theta}$ up to
inversion. This is impossible since permutation eigenvalues
are roots of unity and $\theta$ is irrational by unique
factorization.

For $m=0$ restrict to the subspace of mean-zero functions.
Again an eigenvector at modulus one would be common to the
permutations with the same eigenvalue. Their group is
transitive. On residues the one map composed with the
inverse of the zero map gives $z\mapsto3z+1/2$. Conjugating
by the zero map gives $z\mapsto3z+1/4$. Composing one
with the inverse of the other yields translation by $1/4$
up to sign. Hence the absolute value of a common eigenvector
would be constant. Since the zero map fixes zero, the common
eigenvalue would equal one, forcing a constant eigenvector.

In both cases powers have norm $O(\beta^j)$ at exponent
$j$ for some $\beta<1$, uniformly over the bias interval.
Indeed the norm of each matrix is at most one, and at each
$p$ some power has norm below $1/2$ by the spectral radius
bound in finite dimension. Use continuity and a finite cover,
then the largest required power.

On a block of length $L$ of independent bits run (2) from
arbitrary fixed initial values. Keep only tests (4) with all
required bits in the block. With arbitrary deterministic
coefficients of absolute value at most one the sum has
second moment $O(L)$. For two positions with disjoint bit
neighborhoods, first average the later test over its local
bits given the state just before them. This preserves the
Fourier mode, and at mode zero the zero mean on residues,
since each bit acts by a permutation. The independent bits
between the neighborhoods then apply the matrix powers,
so the cross term is geometrically bounded in the separation.
The bounded number of near neighbors per position needs
only a constant bound. Sum over pairs. Changing the initial
phase rotates the sum and there are only $Q$ initial
residues. Hence the expected **maximum absolute sum** over
initial states is $O(\sqrt L)$.

## 3. Conditional estimates and common deletions

For a continuous test $g$ on a fixed finite window starting
at $i$, write $g_i$ for the actual value and $m_{p,g}$ for
its model mean. The extension of the bit estimate is
$$
   \lim_{b\to\infty}\limsup_{n\to\infty}\frac1n
     \sum_i\mathbb E
         \left|\mathbb E(g_i\mid\mathcal F_{i+b})-m_{p,g}\right|=0,
      \qquad \mathcal F_j=\sigma(e_j,\ldots,e_n).             \tag{5}
$$
For a remaining test (4) with mean zero, take as coefficient
at $i$ the conjugate phase of its actual conditional mean,
zero when that mean vanishes. Split into blocks of length
$L$ and discard tests meeting block edges. In the block
starting at $j$ all coefficients are $\mathcal F_{j+b}$
measurable. At fixed $L$ the [bit estimate](_proof.md)
applied to all length-$L$ patterns gives
$$
 \lim_{b\to\infty}\limsup_n
 \frac Ln\sum_{j\ \mathrm{block\ start}}
  \mathbb E\,d_{\rm TV}\left(
     \mathcal L(e_j,\ldots,e_{j+L-1}\mid\mathcal F_{j+b}),
                 \operatorname{Bern}(p)^{\otimes L}\right)=0
$$
on full blocks. With fixed coefficients the absolute sum
under the exact updates (2) is at most the maximum over
all initial states. This maximum is a bounded function
of the bits and coefficients. The display therefore lets
us use the independent expectation bound for that maximum,
without assuming independence at the actual block start.
Update errors vanish on average by (3) at fixed $L$.
The upper bound in (5) for the reduced test is thus
$O(1/\sqrt L)$ plus edge losses $O(1/L)$. Let $L$ grow
and then remove the truncations of Sections 1 and 2.

The model mixes uniformly in $p$ for two fixed windows
separated by a growing gap. For the truncated tests this
follows from the same matrix powers on the nonconstant
modes. For each fixed finite number of separated windows,
average out the last and iterate. Approximation proves
the assertion for continuous tests. Tests by arcs follow
as well. Continuous upper and lower approximations differ
only in small neighborhoods of the arc endpoints, with
arbitrarily small model probability because the phase
marginal is uniform. The same bounds transfer (5) to
these tests.

For fixed moduli, tuple sizes and a finite partition of
the circle into arcs, repeat Section 3 of the bit proof.
Later groups of observations are measurable in the required
parity suffix because the target is specified and the
later parities recover every later site. Use (5) for the
groups, and uniform model mixing across growing gaps.
This replaces the joint probabilities by the model's at
the very same positions. A diagonal choice over moduli,
tuple sizes and refining partitions gives common deletions
of $o(n)$ positions, with uniform convergence for every
fixed continuous test. Arbitrary arcs follow by rounding
their endpoints and using uniform phase marginals.

Finally the empirical mean of any fixed continuous window
test on a sampled path tends in probability to the model
mean on every interval of length at least $\epsilon n$
simultaneously, for fixed $\epsilon>0$. For fixed grid
endpoints use the tuple conclusion on the sites of one
or two windows. Windows meeting deletions have vanishing
fraction, as do pairs within bounded distance. The model
mixing estimate makes the variance tend to zero. Use
finitely many intervals on the grid, then refine it to
approximate all the stated intervals by boundedness.
