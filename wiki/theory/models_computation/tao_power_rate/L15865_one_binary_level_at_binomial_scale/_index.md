---
name: theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale
desc: |
  Count corrected heights through one threshold. The
  error before the tilted minimum is summable over all
  octaves. One upper bound at binomial atom scale along
  a subsequence would exclude escape. The bound is open.
tags: []
sources: []
id: L15865
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2, log base two,
  theta=log 3, gamma=1-theta/2, c=gamma ln 2. Count odd
  departures J_n before time n. Put Z_n(x)=2^n T^n(x)/3^J_n(x),
  h(x)=first minimizer of 2^(t/128) T^t(x) over t>=0,
  d_r(z)=z/Z_r(z), kappa=lim_(Y to infinity)
  #{x:lim_n Z_n(x)<=Y}/Y. For real v let Y=2^v,
  B_n(v)=Pr(n-theta Bin(n,1/2)<=v), C_n(v)=
  #{x:h(x)<=n, Z_n(x)<=Y}/Y, F_n(v)=#{x:Z_n(x)<=Y}/Y-B_n(v),
  R_n=F_n-C_n. For N=n+1 and every D>0,
  abs(R_n(v))=O_D(N^(-1/2)(1+abs(v-gamma n)/sqrt N)^(-D)).
  The sum over integral k of sup_(0<=s<1) abs(R_n(k+s))
  is bounded uniformly in n. The sum over k of R_n(k+s)
  tends uniformly to a constant K. For L_i(s) the sum of
  1/b over x and b=2^(k+s) with Z_i(x)<=b<Z_(i+1)(x),
  g(s)=1/2-s-sum_(k>=0) frac(2^(k+s))/2^(k+s),
  U_n(s)=sum_(k>=0) C_n(k+s), we have
  sum_(i<n) L_i(s)=gamma n+g(s)-K-U_n(s)+o(1) uniformly
  on [0,1), hence differences have o(1) error uniformly
  in window length as the initial date grows.
  beta(z)=lim_t sum_(h(x)=t,T^t(x)=z) 1/Z_t(x) exists in
  first norm. Then a_r=sum_z beta(z)d_r(z) decreases to c kappa.
  Set Theta=sum_(r>=0) a_r and G_n(v)=sqrt(2/(pi n))
  exp(-2(v-gamma n)^2/(theta^2 n)). For every fixed A>0,
  if Theta is infinite then F_n/G_n tends uniformly to
  positive infinity on abs(v-gamma n)<=A sqrt(n ln n).
  If Theta is finite then F_n/G_n equals a bounded
  1-periodic function of (v-n)/theta plus o(1) uniformly
  on -A sqrt n<=v-gamma n<=A sqrt(n ln n). An upper bound
  F_n(v)<=O_A(G_n(v)) on one sequence n to infinity in the
  wider window forces finite Theta and no escape.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L15862]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_proof|_proof]]: Group by site and odd count before the tilted
minimum. Compare the resulting entrance law with
the binomial law at one atom and sum the positive
contributions after the minimum.

[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence/_index|evidence/]]: Check the count of crossings by date, the
signed first-step defect, and the positive
entrance sum at rational thresholds.

***

**One upper bound on the count of corrected heights at a
suitable level would rule out every escaping integer. The
allowed error is the size of one binomial atom.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Dates start
at zero. Let $J_n(x)$ count odd departures before date $n$ and set
$$
 \begin{aligned}
 Z_n(x)&=2^n3^{-J_n(x)}T^nx,& d_n(x)&=x/Z_n(x),\\
 h(x)&=\min\operatorname*{argmin}_{t\ge0}2^{t/128}T^t x,&
 Q(x)&=\lim_n Z_n(x).
 \end{aligned}
$$
The height increases weakly, possibly to infinity, and
$h(x)\le128\log x$ with binary logarithms. Set $\theta=\log 3$,
$\gamma=1-\theta/2$, and $c=\gamma\ln2$. Write $\kappa$ for
$\lim_{Y\to\infty}Y^{-1}\#\{x:Q(x)\le Y\}$. It is positive
exactly when some positive orbit tends to infinity, by
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|L15862, §4]].

For $v\in\mathbb R$, $Y=2^v$, and $X_n\sim{\rm Bin}(n,1/2)$, put
$$
 \begin{aligned}
 P_n(v)&=Y^{-1}\#\{x:h(x)>n,\ Z_n(x)\le Y\},\\
 C_n(v)&=Y^{-1}\#\{x:h(x)\le n,\ Z_n(x)\le Y\},\\
 D_n(v)&=Y^{-1}\#\{x:x\le Y<Z_n(x)\},\\
 B_n(v)&=\Pr(n-\theta X_n\le v),\\
 R_n(v)&=P_n(v)-B_n(v),\qquad F_n(v)=R_n(v)+C_n(v).
 \end{aligned}
$$
The error before the first tilted minimum satisfies, with $N=n+1$
and every fixed $D>0$,
$$
 \begin{aligned}
 |R_n(v)|&\ll_D N^{-1/2}(1+|v-\gamma n|/\sqrt N)^{-D},\\
 \sum_{k\in\mathbb Z}\sup_{0\le s<1}|R_n(k+s)|&\ll1,\qquad
 \sum_{k\in\mathbb Z}R_n(k+s)=K+o(1) .
 \end{aligned}                                                    \tag{1}
$$
The last estimate holds uniformly with a finite constant $K$
independent of $s$. For $0\le s<1$ define
$$
 \begin{aligned}
 L_i(s)&=\sum_{x\ge1,\ k\in\mathbb Z}
     2^{-k-s}[Z_i(x)\le 2^{k+s}<Z_{i+1}(x)],\\
 U_n(s)&=\sum_{k\ge0}C_n(k+s),\qquad
 g(s)=\tfrac12-s-\sum_{k\ge0}2^{-k-s}\{2^{k+s}\}.
 \end{aligned}
$$
Braces denote fractional part. The cumulative crossings satisfy
$$
 \begin{aligned}
 D_n(v)&=1-B_n(v)-F_n(v)-2^{-v}\{2^v\},\\
 \sum_{i<n} L_i(s)&=\gamma n+g(s)-K-U_n(s)+o(1),\\
 \sum_{p\le i<p+n} L_i(s)&=\gamma n-U_{p+n}(s)+U_p(s)+o(1).
 \end{aligned}                                                    \tag{2}
$$
The second line is uniform in phase as $n\to\infty$. The last is
uniform in phase and every integer length $n\ge0$ as $p\to\infty$.
Each sum uses a common phase at all dates.

There is a finite nonnegative measure on the positive integers
$$
 \beta(z)=\lim_{t\to\infty}\sum_{\substack{h(x)=t\\ T^t x=z}}
                       \frac1{Z_t(x)}
 \quad\text{in first norm},\qquad
 a_r=\sum_z\beta(z)d_r(z)\downarrow c\kappa .
                                                                    \tag{3}
$$
Use the nonnegative sum $\Theta=\sum_{r\ge0}a_r$. Write
$$
 u=v-\gamma n,\quad \xi=(v-n)/\theta,\quad
 G_n(v)=\sqrt{\frac{2}{\pi n}}\exp\!\left(-\frac{2u^2}{\theta^2n}\right).
$$
For each fixed $A>0$, as $n\to\infty$,
$$
 \begin{array}{lll}
 \Theta=\infty: & F_n(v)/G_n(v)\to+\infty
     & (|u|\le A\sqrt{n\ln n}),\\
 \Theta<\infty: & F_n(v)/G_n(v)=F(\xi)+o(1)
     & (-A\sqrt n\le u\le A\sqrt{n\ln n}).
 \end{array}                                                       \tag{4}
$$
Both conclusions are uniform in the indicated ranges. The bounded
one-periodic function $F$ is given in the [proof](_proof.md).

## What it says

An upper bound for just one integer $k=k(n)$ at each of
arbitrarily large depths, with $|k-\gamma n|\le A\sqrt{n\ln n}$,
$$
 2^{-k}\#\{x:Z_n(x)\le 2^k\}
       \le\Pr(3^{X_n}\ge2^{n-k})+O_A(G_n(k)),
$$
forces $\Theta<\infty$ by (4) and thus no escape by (3). The
left side is $1-D_n(k)$ for $k\ge0$. The same test works for real
levels with the count as written. The absolute bound in (1)
allows the worst phase to be chosen separately in each octave.

## What it does not give

The upper bound remains open. Absence of escape alone has
not been shown to force finite $\Theta$. The profile on the
finite side uses the shorter window below the center.

## What was on file and what is new

The approximation in [[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
concerns the sum of crossing weights at one date. Here the
sum runs over dates at one level. The entrance weights are
reciprocal corrected heights. L15479 uses reciprocal starts
at the tilted minimum for a signed endpoint test.

**The search behind "new".** On 2026-12-27 the ledger,
research and library indexes, and related claims were searched
for tilted minima, completed heights, binary thresholds, and
binomial atoms. The comparison is local to the corpus. No
external priority search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes. A second reader (GPT-6), independent of the writer and
card author, checked the source argument, including the entrance
estimate, the one-sided window, and the use of the phase mean.
The card author (GPT-6) derived the estimates and the profile
from the stated inputs. No verification record is filed.

**Dependency roles.** At tier 0, (2) of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] controls the initial
residue modulo three at fixed observed site and odd count.
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]] supplies the limit of
the phase integral in §1 (5) of its proof and the escape
criterion for $\kappa$ in §4.
Both are taken as inputs at that scope.

## How to verify

In the [proof](_proof.md) check the odd predecessor at a tie,
the absolute sum over sites and counts, and the square root
in the error from the entrance law. The
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence/_index|finite check]]
compares exact crossings, the predecessor formula, and the
count grouped by its first tilted minimum.

## Roadmap

The open step is the single upper bound in the wider window.
It would suffice to exhibit one sequence of levels and dates.
