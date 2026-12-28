---
name: theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product
desc: |
  On a late signed product, the negative sign tests for
  extra cycles and one Fourier coefficient tests for
  escape. Even the unweighted mean at the last product
  detects escape by nonconvergence after scaling. Neither
  obstruction is excluded. The tests assume the rational
  Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16026
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Use L16025 on positive integers, binary logs,
  T(2u)=u, T(2u+1)=3u+2, R(y)=3y+2^v_2(y), L_i=floor(log R^i),
  b_i=2+L_i-L_(i+1), V_i=b_i(x)-b_i(x+1), P_i=V_i V_(i+2).
  Take x uniform among integers in [X,2X), theta=log 3,
  c=2-theta, delta=1-2c, a=c-delta, N=floor(2 log X/c)
  and deterministic j with (j-N/2)/sqrt(N) tending to
  positive infinity. Use C0 and the late tags K,K' of L16025,
  with types H,C,E of masses d,p,e. Set M=sum over extra
  cycles of basin mass times (2-shortcut period/odd count),
  b=p-2M, w=X/(x ln 2). Write Z(f)=sqrt(N) E f / C0.
  For different types i,k, Z(1_(K=i,K'=k)) tends to the
  product of their masses. Z(1_(P_j=-1,K!=E,K'!=E)) tends
  to 2b^2 and Z(w P_j 1_({K,K'}={H,E})) tends to 2a d e.
  Also Z(1_(P_j=-1)) lies between 2(b^2+7be/24)
  and 2(b^2+7be/18) up to o(1), with positive lower
  limit iff an extra cycle exists. Z(w exp(-4 pi i
  (log x+j theta)) P_j) tends to Y independent of j,
  with e(1-e)/(4 pi)<=abs(Y)<=e(1-e)/pi.
  Thus Y=0 iff there is no escape. Both Z(P_(N-3)) and
  Z(S_(N-7)) converge separately iff there is no escape,
  with S_j=sum_(h=0..4) P_(j+h). Put D=p^2+2pe.
  Then Z(S_j) lies between (2321/1944) 2d(1-d)+0.68D
  and (1451/1152) 2d(1-d)+0.77D up to o(1).
  Z(abs(P_j))<=2.1 Z(P_j)+o(1), and
  Z(sum_(h=0..4) abs(P_(j+h)))<=1.89 Z(S_j)+o(1).
  The untagged tests and bounds use the numerical
  correction bound of L15502. [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L15502, L16025]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_proof|_proof]]: Separate the product by type. The escape support
excludes contributions from two escapes. A harmonic
survives the average over the octave and gives a
nonconstant profile exactly when there is escape.

[[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence/_index|evidence/]]: Recompute all eight cuts for five products and check
twenty interpolation vertices. Compare the tagged tests,
negative probabilities, and Fourier coefficient with
sums over pairs of draws in synthetic mixtures.

***

**One late product gives separate tests for extra cycles and
escape. Its negative sign tests for cycles. Its second Fourier
coefficient in the starting angle tests for escape.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two, and three. Use the notation of
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]].
On positive integers put $T(2u)=u$, $T(2u+1)=3u+2$, and
$R(y)=3y+2^{v_2(y)}$. Use binary logs and write
$$
 \begin{gathered}
 L_i(y)=\lfloor\log R^i(y)\rfloor,\quad
 b_i(y)=2+L_i(y)-L_{i+1}(y),\quad
 V_i=b_i(x)-b_i(x+1),\quad P_i=V_iV_{i+2},\\
 \theta=\log3,\quad c=2-\theta,\quad \delta=1-2c,\quad
 a=c-\delta,\quad N=\lfloor 2\log X/c\rfloor .
 \end{gathered}
$$
Take $x$ uniform on the integers in $[X,2X)$ and any
deterministic integers $j$ with $(j-N/2)/\sqrt N\to+\infty$
as $X\to\infty$. With the positive constant $C_0$ of L16025 set
$$
 Z(f)=\frac{\sqrt N}{C_0}\mathbb E f,\qquad
 w=\frac{X}{x\ln2}.
$$
Use types $H,C,E$ of natural masses $d,p,e$ for visits
to one, eventual membership in another cycle, and escape.
For each extra cycle $C'$ let $d_{C'}$ be its basin mass,
$n_{C'}$ its least shortcut period, and $q_{C'}$ its odd
count in that period. Put
$$
 M=\sum_{C'}d_{C'}(2-n_{C'}/q_{C'}),\qquad b=p-2M .
$$

### With one length per row

Use $K=K_j(x),K'=K_j(x+1)$, the tags of L16025.
For $\rho_H=d,\rho_C=p,\rho_E=e$,
$$
 \begin{aligned}
 Z(\mathbf1_{\{K=i,\ K'=k\}})&\longrightarrow\rho_i\rho_k
                      &&(i\ne k),\\
 Z(\mathbf1_{\{P_j=-1,\ K\ne E,\ K'\ne E\}})&\longrightarrow 2b^2,\\
 Z(wP_j\mathbf1_{\{\{K,K'\}=\{H,E\}\}})&\longrightarrow 2ade .
 \end{aligned}                                                       \tag{1}
$$
The first test uses only $L_j$ on each row. The two other
tests use lengths already read in forming $P_j$. These
limits require no numerical bound on the escape correction.

### Without the tags

Using the escape bound of
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]],
$$
 2(b^2+7be/24)-o(1)
 \le Z(\mathbf1_{\{P_j=-1\}})
 \le 2(b^2+7be/18)+o(1).                                         \tag{2}
$$
Its lower limit is positive exactly when there is an extra
cycle. Also, with $\mathrm i^2=-1$,
$$
 \begin{aligned}
 Z\big(w\exp(-4\pi\mathrm i(\log x+j\theta))P_j\big)
     &\longrightarrow Y,\\
 \frac{e(1-e)}{4\pi}&\le |Y|\le\frac{e(1-e)}{\pi}.
 \end{aligned}                                                       \tag{3}
$$
The limit is independent of the choice of late dates.
It vanishes exactly when there is no escape.

Write $S_j=\sum_{h=0}^4P_{j+h}$. Each of the unweighted
quantities
$$
                    Z(P_{N-3}),\qquad Z(S_{N-7})
$$
converges as $X\to\infty$ if and only if there is no escape.

### Cancellation in one and five products

With $D=p^2+2pe$ the same escape bound gives
$$
 \begin{aligned}
 \frac{2321}{1944}\,2d(1-d)+0.68D-o(1)
     &\le Z(S_j)\\
     &\le\frac{1451}{1152}\,2d(1-d)+0.77D+o(1),\\
 Z(|P_j|)&\le2.1 Z(P_j)+o(1),\\
 Z\left(\sum_{h=0}^4|P_{j+h}|\right)&\le1.89 Z(S_j)+o(1).
 \end{aligned}                                                       \tag{4}
$$

## What it says

The products use no order determined by the trajectory.
Even if another cycle exists, the phase dependence in (3)
detects any escaping mass. Conversely the negative products
in (2) detect any extra cycle even in the presence of escape.

## What it does not give

Neither a finite certificate of escape nor a proof of
vanishing for these tests follows. The numerical extrema
for one angular mark in the proof vary its starting angle
freely. They need not be attained by an actual distribution
of escaping marks.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
uses three phase values of an ordered positive-part increment
and length tests at the center.
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
bounds the mean of five products using a finite list of words.
L16025 gives the signed test for universal visitation.
Here two statistics of the same single product distinguish
the two kinds of misses. The calculation also separates
their contributions to the mean over five dates.

**The search behind "new".** The comparison covers the
ledger, the chapter on binary lengths and counted agreement,
and the first two parts of the paper for late products,
ordered increments, and phase tests. No outside priority
is asserted.

## Standing

Recorded by the author. The working authors supplied the
candidate tests and the angular table. A separate GPT-6
reader examined the untagged tests and the five products,
taking the probability and numerical inputs as premises.
This reader was distinct from the card author and discussed
the inputs with that author. Independence from the working
authors is unconfirmed. The card author (GPT-6) derived the
tagged limits, the untagged tests with the shorter supporting
interval, the Fourier bounds, and the endpoint comparisons.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
gives the weighted joint readings, their late tags, the
component law, and the cyclic and angular probabilities.
Its integer comparison assumes the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem, Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, two, and three, in fixed
dimensions at least two, with coordinate forms except for
one sum at two and $\epsilon=1/12$. The library checked the
statement. The published proof was not rederived.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
supplies the binary correction bound on all escaping paths
for (2) through (4) and the unweighted convergence tests.
Its statement is taken as given, including its numerical
descent input. That computation was not repeated here.

## How to verify

In the [proof](_proof.md) check the ordered multiplicities,
the product identity for two escape marks, and the sign of
the Fourier translation. The [finite checks](evidence/_index.md)
integrate angular cells with rational endpoints and check
the extremal comparisons and the second harmonic.

## Roadmap

Proving the scaled negative probability tends to zero
would exclude extra cycles. Proving convergence of the
scaled unweighted final product would exclude escape.
