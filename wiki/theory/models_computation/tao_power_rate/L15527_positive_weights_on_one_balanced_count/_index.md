---
name: theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count
desc: |
  A positive weight on every start with half odd departures
  recovers the density entering cycles. Other positive weights
  on the same row recover each fixed positive moment of the
  component slopes. The proof gives no value for the escape
  density.
tags: []
sources: []
id: L15527
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Let J_n
  count odd departures before n. Put theta=log_2 3, gamma=1-theta/2,
  c=gamma ln 2, a=2/theta. Write d_E for the natural density
  of starts never repeating, d_C for the basin density of a
  positive cycle C, d_1 for the density reaching one, and r_C
  for the odd fraction of C. Set A_C=(1-theta r_C)/gamma,
  beta_C=1/A_C-1 and a_C=A_C/(2r_C).
  For integers n>=1, 0<=k<=n let D=2^n 3^(-k), z=(2k-n)/sqrt n,
  p_n(k)=2^(-n) binom(n,k), H(X)=sum_(1<=x<=X) 1/x and
  U_n(k,X)=sum_(1<=x<=X,J_n(x)=k) 1/x. Uniformly over X>=1
  and bounded z, as n tends to infinity, U_n(k,X) equals
  p_n(k)H(X/D)+2c d_1 sqrt(n) I(z,b)+o(sqrt n), where
  b=min(1,ln X/(cn)) and I(z,b) is the integral from 0 to b
  of phi(z/sqrt u)/sqrt u du for the standard normal density phi.
  Now take n even, k=n/2. Put Q_n(v)=U_n(k,D)-U_n(k,D 3^(-v sqrt n/2)).
  For all v>=0 this is O(1+v) uniformly. For each fixed v>=0
  it tends to (ln 3)/2 times sum_C d_C f_(beta_C)(v), where
  f_b(v)=(1+1/b)erf(bv/sqrt 2) for b>0 and f_0(v)=sqrt(2/pi)v.
  Take R of density r exp(-r^2/2) on r>0 and independent
  mean-one exponentials W and E_i (i>=1), independent of R.
  Set V_j=a sum_(i=1..j) E_i and K_j(t)=Pr(V_j<=tR<V_j+W).
  For each fixed j>=0 the sum over 1<=x<=2^n with J_n(x)=n/2
  of K_j(2 log_3(1+D/x)/sqrt n)/(x(1+x/D)), times 2/ln 3,
  tends to sum_C d_C a_C^j. All weights are strictly positive.
  At j=0 the limit is 1-d_E. At j=1 it is one iff all positive
  starts reach one. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14039, L15521, L15526]
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_proof|_proof]]: In the expansion by the first parity, a difference of cutoffs
forces a large odd count at late dates. This gives a summable
bound on the smaller scale of the window. Randomize both
endpoints and remove the cutoff at the balance point.

[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence/_index|evidence/]]: Compare balanced windows to exact differences of the source
expansion. Test the half-unit shift and sample the integrals
of the first two positive kernels.

***

**Strictly positive weights on one balanced count give the
density entering cycles and the moments of their slopes.**

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Write $J_n(x)$ for the number of odd sites $T^i x$ at
$0\le i<n$. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 c=\gamma\ln2,\qquad a=2/\theta.
$$
Write $d_E$ for the natural density of starts never repeating a
state, $d_C$ for the density entering a positive cycle $C$, and
$d_1$ for the density reaching one. Count cycles once up to
rotation. As in [[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]],
for the odd fraction $r_C$ of a cycle set
$$
 A_C=\frac{1-\theta r_C}{\gamma},\quad
 \beta_C=\frac1{A_C}-1,\quad
 a_C=\frac{A_C}{2r_C}=\frac1{1+a\beta_C}.
$$

For integers $n\ge1$, $0\le k\le n$, and real $X>0$, put
$$
 \begin{gathered}
 D=2^n3^{-k},\qquad z=\frac{2k-n}{\sqrt n},\qquad
 p_n(k)=2^{-n}\binom nk,\\
 H(X)=\sum_{1\le x\le X}\frac1x,\qquad
 U_n(k,X)=\sum_{\substack{1\le x\le X\\J_n(x)=k}}\frac1x.
 \end{gathered}
$$
Let $\varphi$ be the standard normal density. Uniformly for
$X\ge1$ and $z$ in a fixed bounded interval, as $n\to\infty$,
$$
 \begin{aligned}
 b&=\min\left(1,\frac{\ln X}{cn}\right),\\
 U_n(k,X)&=p_n(k)H(X/D)+
      2c d_1\sqrt n\int_0^b\varphi(z/\sqrt u)\frac{du}{\sqrt u}
      +o(\sqrt n).
 \end{aligned}                                                 \tag{1}
$$

### A window below the balance point

For the rest of the statement take $n$ even, $k=n/2$, and
$D=(4/3)^{n/2}$. For $v\ge0$ put
$$
 Q_n(v)=U_n(k,D)-U_n(k,D3^{-v\sqrt n/2}),\qquad
 f_\beta(v)=
 \begin{cases}
 (1+1/\beta)\operatorname{erf}(\beta v/\sqrt2)&\beta>0,\\
 \sqrt{2/\pi}\,v&\beta=0 .
 \end{cases}
$$
Then $0\le Q_n(v)\ll 1+v$ uniformly in $n,v$, even if the lower
cutoff is below one. For each fixed $v\ge0$,
$$
 Q_n(v)\longrightarrow\frac{\ln3}{2}
                      \sum_C d_C f_{\beta_C}(v).                 \tag{2}
$$

### Positive weights on the whole interval

Let $R$ have density $r e^{-r^2/2}$ on $r>0$. Independently
take mean-one exponentials $W,E_1,E_2,\ldots$ independent of
one another. For integers $j\ge0$ and real $t\ge0$ put
$$
 V_j=a\sum_{i=1}^j E_i,\qquad V_0=0,\qquad
 K_j(t)=\Pr(V_j\le tR<V_j+W).
$$
For every fixed $j\ge0$,
$$
 \frac2{\ln3}
 \sum_{\substack{1\le x\le2^n\\J_n(x)=n/2}}
 \frac{K_j\big(2\log_3(1+D/x)/\sqrt n\big)}{x(1+x/D)}
      \longrightarrow \sum_C d_C a_C^j.                       \tag{3}
$$
Every summand in (3) is positive. The first two kernels are
$$
 K_0(t)=\int_0^\infty r e^{-r^2/2-tr}\,dr,\qquad
 K_1(t)=\frac{K_0(t/a)-K_0(t)}{a-1}.
$$

## What it says

At balance (1) gives the full reciprocal sum
$$
 \sqrt{\frac{2\pi}n}\,U_n(n/2,2^n)\longrightarrow\ln3+4c d_1 .
$$
The general formula allows the upper endpoint to vary freely.
The scale of (2) is smaller than the error allowed in (1).
It retains contributions from all cycles in a range of
logarithmic width proportional to $\sqrt n$.

The limit in (3) for $j=0$ is $1-d_E$, the total cyclic mass.
For $j\ge1$ it is the moment $m_j$ in L15526. For the full
probability law put $m_0=1$, including escape. Thus the
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|pair average in L15526 (5)]]
can be recovered with these weights. Already the limit for $j=1$
equals one exactly when every positive start reaches one.

## What it does not give

No estimate forces these limits to take their values under
full convergence. The moment order is fixed as $n$ grows.
Pointwise convergence in (2) gives no derivative estimate
on a sequence of shrinking windows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
uses first visits to one.
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]]
uses a balanced count on two thinner intervals, each of
logarithmic width $(n/2)^{1/4}$ in our notation.
[[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_index|L14521]]
gets a related integral profile with a condition on the
word numerator or the terminal site.
[[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_index|L15030]]
tests the unrestricted reciprocal mass at count slopes
strictly above $1/2$.
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (5)]]
includes the balanced positive sum at $X=2^n$.
Here (1) keeps every upper cutoff and bounded central deviation.
Equation (3) uses just the starting value on the balanced row.
It requires neither the final site nor an additional parity sign.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending claims were searched for balanced
counts and rows, harmonic sums and weights, slope moments,
$J_n(x)=n/2$, $(4/3)^{n/2}$, $2^n3^{-k}$, $Q_n(v)$, and
$2\log_3(1+D/x)$. This comparison concerns the corpus.
No outside literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and
argument come from an Astra writer's working notes on positive
harmonic weights.
A separate reader (Astra), independent of the writer and the
card's author, read the whole source argument, including
the uniform tail for a difference of cutoffs and the removal
of the boundary in (3). The card's author (Astra) read and
derived all three estimates, specializing the shared expansion
below and treating a fixed enlargement of the upper cutoff
in the same calculation as (2). Only the indicated earlier
results are used without derivation. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (1) to (3)]]
gives the exact expansion, the interval bound grouped by count,
and the invariant sum, all at offset one.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the component law and positivity.
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
gives decay of the inverse multiplier on escape in its proof (5).
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]]
gives the slopes and the exponential transform in its proof (11).
These are tier 0 inputs. No stopped comparison is needed here.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_proof|proof]]
check which counts remain after subtracting the two cutoffs.
The smaller endpoint must be used before summing the binomial
bounds. For (3) check both the linear case $\beta=0$ and
the neighborhood of $D$.
The [[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence/_index|finite checks]]
test the expansion and the first two kernels.

## Roadmap

A lower bound of one for the upper limit of (3) with $j=1$
would give full convergence. With $j=0$ it would exclude escape.
