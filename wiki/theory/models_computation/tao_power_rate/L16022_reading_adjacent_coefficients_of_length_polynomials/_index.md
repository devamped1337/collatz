---
name: theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials
desc: |
  Three consecutive coefficients formed from binary lengths
  give a determinant test for convergence. A second choice
  recovers discrete masses by cycle slope and a jump for
  escape. The exceptional masses are not evaluated.
tags: []
sources: []
id: L16022
statement: |
  Use positive shortcut T or F changing the odd numerator
  to 3x+35 at x=1201 only. Use odd return U and the first
  tilted minimum of L16020 with tilt 1/16, reached after
  i(x) odd steps at v(x). Let w be its limiting reciprocal
  weights, kappa=ln(4/3)/2 their total, b their mass on
  heads reaching one. For integers L,m>=1 put N=L+m-1.
  Give each head v binary marks e_t(v) for 0<=t<m with
  M_t(v) their count strictly before t. Sum e_t(v) z^M_t(v)/x
  on odd x through 2^(12(N+1)) with L<=i(x)<=N, taking
  v=v(x), t=N-i(x). For coefficient C_r at degree r-1
  the sum over r>=1 of abs(C_r-sum_v w_v[M_m(v)>=r])
  is O_B(L^(-B)) for every B>0 uniformly in m and marks.
  Let R(y)=3y+c 2^v_2(y), with c=1 except c=35 for F
  when oddpart(y)=1201. For m=2h mark even dates and
  odd dates t>=3 with all three preceding binary length
  increases along R from v equal to two. For h>=3 the
  coefficients at h,h+1,h+2 are kappa,F_h,F_(h-1) with
  errors O_B(L^(-B)), F_h the weight marked at 2h-1.
  F_h increases weakly to b. As h,L tend to infinity
  C_h C_(h+2)-C_(h+1)^2 tends to b(kappa-b),
  positive for F and zero iff all starts reach one.
  With L=0, N=2h and m=2h+1, the coefficients at
  h+1,h+2,h+3 tend to b plus the reciprocal sum of missing
  heads, b, b respectively. That sum is at least 1/m_0
  for a least positive miss m_0. For L>=1 instead put
  alpha=log_2(3)-1,
  h_m=ceil(m alpha) and M_t=floor(log_2(R^(m+t)(v)/R^m(v))
  -t+h_m-m alpha). As m,L tend to infinity C_(h_m) tends
  to kappa, C_(h_m)-C_(h_m+1) to escaping mass, and C_m
  to b. Give slope alpha to escape and A/q-1 to cycles
  of q odd returns in A shortcuts. Label jump C_r-C_(r+1)
  for 1<=r<=m by alpha at r=h_m, otherwise by the unique
  rational in (alpha,1] within m^(-2/3) of r/m with
  denominator <=m^(1/4), or residual without uniqueness.
  Total jumps by label converge in sum norm to the w-masses
  by slope. For any fixed rational s in (alpha,1], along
  factorial m the jump at ms tends to its mass.
  [map: positive shortcut T and its change at 1201]
status: proved
tier: 0
depends_on: [L16020, L16021]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/_proof|_proof]]: Sum over the possible dates of one mark number. Read the
last two eligible dates from three length differences,
or use a common phase to distinguish escape.

[[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence/_index|evidence/]]: Compare finite coefficient lists by starts and by first
minimum. Test the two length rules on both dynamics and
on all rotations of the changed cycle.

***

**Three consecutive coefficients read the mass reaching
one. With a second choice of marks, adjacent differences
read the mass on escape and at each rational cycle slope.**

## Statement

Let $T$ halve evens and send odd $x$ to $(3x+1)/2$ on
positive integers. Use $T$ or $F$ with the sole change
$F(1201)=(3\cdot1201+35)/2$. Call the chosen rule $S$
and its odd return $U$, retaining $U1=1$. Take the first
minimum of $2^{t/16}S^t x$ over $t\ge0$. Write $i(x)$
for the number of odd departures up to that minimum and
$v(x)$ for its site. The minimum is attained by
$\lceil16\log_2 x\rceil$. Heads are sites minimizing at
date zero. Use the head weights $w_v$ of L16020. Let
$\kappa=\ln(4/3)/2$ be their total and $b$ the weight
of heads reaching one.

### 1. Counting marks in one row

For integers $L,m\ge1$ put $N=L+m-1$. Give each head
$v$ a sequence $e_t(v)\in\{0,1\}$ for $0\le t<m$,
common to all starts cut at $v$. Write
$M_s(v)=\sum_{0\le t<s}e_t(v)$. Use $i=i(x)$, $v=v(x)$,
and $t=N-i$ in
$$
 C_r=[z^{r-1}]
 \sum_{\substack{x\le2^{12(N+1)},\ x\ {\rm positive\ odd}\\
                 L\le i(x)\le N}}
             \frac{e_t(v)z^{M_t(v)}}x,\qquad r\ge1 .
$$
For each $B>0$, uniformly in $m$ and in the sequences,
which may depend on $L,m$,
$$
 \sum_{r\ge1}
 \left|C_r-\sum_v w_v[M_m(v)\ge r]\right|
         \ll_B L^{-B}.                                       \tag{1}
$$

### 2. A test with three consecutive coefficients

For $d=2^{\nu_2(y)}$ set
$$
 R(y)=3y+c(y/d)d,\qquad
 c(u)=\begin{cases}35&S=F,\ u=1201,\\1&\text{otherwise}.\end{cases}
$$
From $v$ write $\ell_i=\lfloor\log_2 R^i(v)\rfloor$,
$b_i=2+\ell_i-\ell_{i+1}$. Mark each even date and each
odd $t\ge3$ for which $b_{t-3}=b_{t-2}=b_{t-1}=0$.
For $m=2h$, $h\ge3$, let $F_h$ be the weight of heads
marked at $2h-1$, also defining $F_2$ by this rule. Then
$F_h\uparrow b$, and for each $B>0$
$$
 \begin{aligned}
 (C_h,C_{h+1},C_{h+2})&=(\kappa,F_h,F_{h-1})+O_B(L^{-B}),\\
 C_h C_{h+2}-C_{h+1}^2
 &= F_h(\kappa-F_h)-\kappa(F_h-F_{h-1})+O_B(L^{-B}).
 \end{aligned}                                                \tag{2}
$$
As $L,h\to\infty$ in any relation the determinant tends
to $b(\kappa-b)$. This is strictly positive for $F$.
For either map a nonpositive lower limit along one such
sequence is equivalent to all positive starts reaching one.

Alternatively, set $L=0$, $m=2h+1$, and $N=2h$ in the
polynomial. With $E$ the sum of $1/v$ over all heads
missing one,
$$
        (C_{h+1},C_{h+2},C_{h+3})\to (b+E,b,b).              \tag{3}
$$
If a least positive miss $m_0$ exists then $E\ge1/m_0$.

### 3. Jumps at escape and at rational slopes

Return to $L\ge1$. Let $\alpha=\log_2 3-1$,
$h_m=\lceil m\alpha\rceil$, and $\eta_m=h_m-m\alpha$.
Choose a different marking rule by setting
$$
 M_t(v)=\left\lfloor
 \log_2\frac{R^{m+t}(v)}{R^m(v)}-t+\eta_m\right\rfloor,
 \qquad e_t(v)=M_{t+1}(v)-M_t(v).
$$
The counts use $0\le t\le m$, and the marks $0\le t<m$.
Give slope $\alpha$ to escape and slope $A/q-1$ to
eventual cycles of $q$ odd steps in $A$ shortcuts. Write
$\mu(s)$ for the total weight of heads with slope $s$.
Then, as $L,m\to\infty$ in any relation,
$$
 \begin{aligned}
 C_{h_m}&\to\kappa,&
 C_{h_m}-C_{h_m+1}&\to\mu(\alpha),\\
 C_m&\to b,&
 C_{h_m+1}-C_m&\to\kappa-\mu(\alpha)-b .
 \end{aligned}                                                \tag{4}
$$
The last limit is the mass on other cycles. Along factorial
values of $m$, $C_{ms}-C_{ms+1}\to\mu(s)$ for every fixed
rational $s\in(\alpha,1]$.

For arbitrary $m$, assign the signed jump $C_r-C_{r+1}$
at each $1\le r\le m$ to a label, with $C_{m+1}=0$.
Use $\alpha$ at $r=h_m$. Otherwise take a rational in
$(\alpha,1]$ within $m^{-2/3}$ of $r/m$ and of reduced
denominator at most $m^{1/4}$ if unique, or a residual
label otherwise. Let $J_{L,m}(s)$ total the jumps assigned
to $s$. With zero target mass on the residual label,
$$
              \sum_s|J_{L,m}(s)-\mu(s)|\to0.                \tag{5}
$$

## What it says

The three ranks in (2) are adjacent. At finite $h$
the term $F_h-F_{h-1}$ measures the weight first
detected at the last odd date.
The second polynomial counts increments of a logarithm
over a shifted interval. Its jumps recover the discrete
distribution even when the interval length runs through
all integers.

## What it does not give

The proof does not bound the lower limit of (2) for
$T$ from above by zero. It gives no rate in (5)
and does not distinguish cycles with equal slopes.
The argument permits signed finite jumps.

## Comparison

[[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_index|L15524]]
uses adjacent harmonic and sine grids to recover continuous
tests of slopes with natural basin weights. Here (5)
uses individual coefficient differences and tilted head
weights. Equation (2) has the same limit as the separated
coefficients of L16021 with a different polynomial.

## Standing

Proved, tier 0. The card author (GPT-6) read the working
argument on adjacent length coefficients and derived the
sum norm estimate, the two choices of marks, the result
without a lower cutoff, and the changed-rule calculation
here. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
gives the reciprocal rows, head tail, and detection of
misses. [[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|L16021]]
supplies the changed cycle and its positive mass, the
inverse estimate (10) of its proof, and the simple-path
bound (12) there. Both inputs are tier 0.

## How to verify

In the [proof](_proof.md) check that one start supplies at
most one monomial, that three consecutive length increases
of two force arrival at one, and that the slope label
eventually stabilizes on each fixed head. The
[[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence/_index|finite checks]]
compare complete coefficient lists on restricted sets of
starts and test all rotations of the altered odd cycle.

## Roadmap

The limit in (2) makes an upper bound of zero on one
subsequential limit sufficient for $T$. Such a bound
requires information that fails for the rule changed
at $1201$.
