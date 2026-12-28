---
name: theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments
desc: |
  The first m loss terms D_j of the Syracuse law sum to the sum
  over odd starts x of (1-b_m(x))/x, b_m the survival weight of
  m steps. With L15049 the centered harmonic sum G(R_m) is
  m ln(4/3)/2 minus that sum. Signed forms by the class of x
  modulo 3, and the forms for 3x-1 and 3x+5. Inequality (8) of
  item 9 becomes a lower bound for the lifetime sum and stays
  open.
tags: []
sources: []
id: L14723
statement: |
  Let S x=(3x+1)/2^(a(x)), a(x)=v_2(3x+1), on the positive odd
  integers. Every sum over x or y runs over positive odd
  integers. Take independent gaps g_i with P(g=k)=2^(-k), k>=1,
  H_i=g_1+...+g_i, Y_j=sum_(1<=i<=j) 3^(i-1) 2^(-H_i) modulo 3^j,
  R_j(y)=3^j P(Y_j=y mod 3^j), R_0=1, u_j(y)=R_j(y)/y,
  b(x)=3x/(3x+1), (A f)(y)=sum_(S x=y) b(x) f(x),
  D_j=sum_y u_j(y)/(3y+1), b_m(x)=prod_(0<=i<m) b(S^i x),
  H_m(x)=sum_(0<=i<m) a(S^i x), Lambda_m=sum_(0<=n<m) b_n,
  lambda=ln(4/3), eps=R_1-1, which is -1, 0, 1 on the classes
  0, 1, 2 modulo 3, G as in L15049 and
  Q_m=sum_(y<=3^m) (R_m(y)-1)/y. Let j, m, n, K>=0.
  (a) u_(j+1)=A u_j. D_j=sum_x (b_j(x)-b_(j+1)(x))/x.
  sum_(j<m) D_j=sum_x (1-b_m(x))/x
  =sum_x (1/x-3^m/(2^(H_m(x)) S^m x)), all terms nonnegative.
  Also sum_(k<K) D_(j+k)=sum_x u_j(x)(1-b_K(x)).
  (b) D_0=ln 2-(3/4) ln 3+pi/(4 sqrt 3). The limit as X tends to
  infinity of sum_(x<=X) eps(x) b_n(x)/x exists and equals
  lambda/2-D_n.
  (c) By the increment identity of L15049 at offset 1:
  G(R_m)=m lambda/2-sum_x (1-b_m(x))/x;
  G(R_(j+K))-G(R_j)=K lambda/2-sum_x u_j(x)(1-b_K(x));
  u_j(y)(1-b_K(y))<=K lambda/2+G(R_j)-G(R_(j+K)) for every y;
  for 0<=k<m, G(R_m)-G(R_k) is the limit as X tends to infinity
  of sum_(x<=X) (R_(k+1)(x)-R_k(x)) Lambda_(m-k)(x)/x, the weight
  at k=0 being eps; and -1<=G(R_m)-Q_m<=3/2, hence
  Q_m<=m lambda/2+1.
  (d) For d in {-1,5} let S_d x be the odd part of 3x+d,
  beta_d(x)=3x/(3x+d), R_j^(d) as in L15049,
  D_j^(d)=d sum_x R_j^(d)(x)/(x(3x+d)), and b_m(x) the product of
  beta_d along the first m sites of the S_d orbit of x. For d=-1,
  sum_(j<m) D_j^(-1)=sum_x (1-b_m(x))/x with every term at most
  zero, and by L15049,
  G(R_m^(-1))=m lambda/2-sum_x (1-b_m(x))/x. For d=5 put
  rho_j=R_j^(5)(-1). Then
  sum_(j<m) D_j^(5)=sum_x (1-b_m(x))/x+
  (3/2) sum_(i<m) rho_i (1-(3/8)^(m-1-i)), and by L15049,
  G(R_m^(5))=m lambda/2-sum_x (1-b_m(x))/x+
  (3/2) sum_(i<m) rho_i (3/8)^(m-1-i).
  Clauses (a) and (b) use no other claim.
  [map: odd Syracuse S and the offsets 3x-1, 3x+5]
status: proved
tier: 0
depends_on: [L15049]
created: 2026-12-27T06:56:47Z
updated: 2026-12-27T06:56:47Z
---

# theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_proof|_proof]]: Condition on the first gap to move the law one step along the
odd map. Exchange the sum over sites with the sum over starts,
which telescopes. Two elementary integrals give the first signed
sum. The increment identity of L15049 turns the sums into the
centered harmonic sum. For 3x+5 the inverse site -1 adds a source
at 1.

[[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/_index|evidence/]]: Exact tests of the law, the transport identity for the offsets
1, -1 and 5, the inverse sites and the partial fractions.
Double precision tests of every identity of the statement to
depth 15 and on the odd starts below 2*3^15, with the computed
values quoted on the card.

***

**The loss terms of the Syracuse law, summed over the first $m$
depths, equal the sum over all odd starts $x$ of $(1-b_m(x))/x$,
where $b_m(x)$ is the weight that survives $m$ steps of the
discounted walk from $x$. With L15049 this turns the centered
harmonic sum $G(R_m)$ into $m\lambda/2$ minus that sum.**

## Statement

Let $Sx=(3x+1)/2^{a(x)}$ with $a(x)=v_2(3x+1)$ on the positive
odd integers. Every sum over $x$ or $y$ runs over positive odd
integers. Take independent gaps $g_1,g_2,\dots$ with
$\Pr(g=k)=2^{-k}$ for $k\ge1$, put $H_i=g_1+\dots+g_i$ and
$Y_j=\sum_{1\le i\le j}3^{i-1}2^{-H_i}$ modulo $3^j$, and
$$
 R_j(y)=3^j\Pr(Y_j\equiv y\bmod 3^j),\qquad R_0=1,\qquad
 u_j(y)=\frac{R_j(y)}{y}.
$$
Put $\lambda=\ln(4/3)$, $b(x)=3x/(3x+1)$,
$(Af)(y)=\sum_{Sx=y}b(x)f(x)$ and
$$
 D_j=\sum_y\frac{u_j(y)}{3y+1},\qquad
 b_m(x)=\prod_{0\le i<m}b(S^ix),\qquad
 H_m(x)=\sum_{0\le i<m}a(S^ix),\qquad
 \Lambda_m(x)=\sum_{0\le n<m}b_n(x).
$$
Let $\epsilon=R_1-1$, so $\epsilon(x)=-1,0,1$ for
$x\equiv0,1,2\bmod3$. For a function $f$ on the integers of period
$3^j$ and mean one let $G(f)=\lim_{X\to\infty}\sum_{x\le X}(f(x)-1)/x$,
as in
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]],
and put $Q_m=\sum_{y\le3^m}(R_m(y)-1)/y$. The integers $j$, $m$,
$n$ and $K$ are nonnegative.

**(a) The lifetime form.** $u_{j+1}=Au_j$, and
$$
 D_j=\sum_x\frac{b_j(x)-b_{j+1}(x)}{x},\qquad
 \sum_{j<m}D_j=\sum_x\frac{1-b_m(x)}{x}
 =\sum_x\Bigl(\frac1x-\frac{3^m}{2^{H_m(x)}S^mx}\Bigr),
$$
with all terms nonnegative. More generally
$\sum_{k<K}D_{j+k}=\sum_xu_j(x)(1-b_K(x))$.

**(b) The signed form.**
$D_0=\ln2-\tfrac34\ln3+\pi/(4\sqrt3)$, and for every $n$
$$
 \lim_{X\to\infty}\sum_{x\le X}\frac{\epsilon(x)\,b_n(x)}{x}
 =\frac\lambda2-D_n .
$$

**(c) With the increment identity of L15049.** That identity is
$G(R_{j+1})-G(R_j)=\lambda/2-D_j$. It gives
$$
 G(R_m)=\frac{m\lambda}2-\sum_x\frac{1-b_m(x)}{x},\qquad
 G(R_{j+K})-G(R_j)=\frac{K\lambda}2-\sum_xu_j(x)\,(1-b_K(x)),
$$
the inequality
$u_j(y)(1-b_K(y))\le K\lambda/2+G(R_j)-G(R_{j+K})$ for every $y$,
and for $0\le k<m$
$$
 G(R_m)-G(R_k)=\lim_{X\to\infty}\sum_{x\le X}
 \frac{(R_{k+1}(x)-R_k(x))\,\Lambda_{m-k}(x)}{x},
$$
where the weight at $k=0$ is $\epsilon$. Also
$-1\le G(R_m)-Q_m\le3/2$, so $Q_m\le m\lambda/2+1$.

**(d) The offsets $-1$ and $5$.** For $d\in\{-1,5\}$ let $S_dx$
be the odd part of $3x+d$, $\beta_d(x)=3x/(3x+d)$, $R_j^{(d)}$ the law
of L15049, $D_j^{(d)}=d\sum_xR_j^{(d)}(x)/(x(3x+d))$, and $b_m(x)$
the product of $\beta_d$ over the first $m$ sites of the orbit of $x$
under $S_d$. For $d=-1$,
$$
 \sum_{j<m}D_j^{(-1)}=\sum_x\frac{1-b_m(x)}{x},\qquad
 G(R_m^{(-1)})=\frac{m\lambda}2-\sum_x\frac{1-b_m(x)}{x},
$$
where every term $1-b_m(x)$ is at most zero and the second
identity uses L15049. For $d=5$ put $\rho_j=R_j^{(5)}(-1)$. Then
$$
 \sum_{j<m}D_j^{(5)}=\sum_x\frac{1-b_m(x)}{x}+
 \frac32\sum_{i<m}\rho_i\bigl(1-(3/8)^{m-1-i}\bigr),
$$
and, using L15049,
$$
 G(R_m^{(5)})=\frac{m\lambda}2-\sum_x\frac{1-b_m(x)}{x}+
 \frac32\sum_{i<m}\rho_i\,(3/8)^{m-1-i}.
$$

Clauses (a) and (b) use no other claim. Clause (c), and the two
formulas for $G$ in (d), use the statement of L15049.

**Computed values.** These are computed in double precision and
are not part of the proved statement. $\lambda/2-D_j$ is negative
for $j\le12$ and equals $0.000668733...$, $0.007317682...$ and
$0.011762969...$ at $j=13,14,15$. $Q_{14}=-1.291880823...$ and
$Q_{15}=-1.284547785...$. The separate computation of $Q_m$
gives $Q_{13}<Q_{14}<Q_{15}$. The table compares the two sides
of (a) with the sum over starts cut at $x<2\cdot3^{15}$.

| $m$ | $\sum_{j<m}D_j$ | sum over $x<2\cdot3^{15}$ |
|---|---|---|
| 1 | 0.3226378... | 0.3226377... |
| 2 | 0.6225335... | 0.6225334... |
| 3 | 0.9380640... | 0.9380637... |
| 4 | 1.2179069... | 1.2179055... |
| 6 | 1.7576192... | 1.7576070... |
| 8 | 2.2566794... | 2.2566144... |

## What it says

Let a walk start at an odd $x$, follow $x,Sx,S^2x,\dots$, and be
killed at each visited site $z$ with probability $1/(3z+1)$. Then
$b_m(x)$ is the probability that the walk is alive after $m$
steps. Clause (a) says that the loss $D_j$ at depth $j$ is the
harmonic mass of the starts killed at step $j$ exactly, and that
the total loss through depth $m$ is the harmonic mass of the
starts killed within $m$ steps. The proof is one exchange of
sums: the law $u_j$ is the harmonic weight $1/x$ transported $j$
steps by $A$.

By (c), $G(R_m)=m\lambda/2-N(m)$ with $N(m)=\sum_x(1-b_m(x))/x$.
Since $\sum_{x\le X}1/x=\tfrac12\ln X+c_0+o(1)$ with
$c_0=(\gamma+\ln2)/2$ and Euler's constant $\gamma$,
$$
 G(R_m)+c_0=\lim_{X\to\infty}\Bigl(\sum_{x\le X}\frac{b_m(x)}{x}-
 \frac12\ln\bigl(X\,(3/4)^m\bigr)\Bigr).
$$
So $G(R_m)$ compares the harmonic mass of the starts alive at
time $m$ with the harmonic mass of the starts above $(4/3)^m$.
Inequality (8) of
[[research/kills_and_linear_floor/open_leads|item 9 on divergent orbits]]
asks for $\sum_{j<m}D_j\ge m\lambda/2-O(1)$ along a sequence of
$m$. By (a) it is the lower bound $N(m)\ge m\lambda/2-O(1)$ for
the mass killed within $m$ steps, and by (c) it is an upper bound
for $G(R_m)$.

Clauses (b) and (c) give the same quantities as harmonic sums of
the survival weight against the class of the start modulo $3$.
In (c) the weight $\Lambda_m(x)$ is the expected number of the
first $m$ steps that the walk from $x$ survives to take.

The inequality in (c) bounds the mass at one site: at $y=1$,
where $b_K(1)=(3/4)^K$, it reads
$R_j(1)(1-(3/4)^K)\le K\lambda/2+G(R_j)-G(R_{j+K})$.

For $3x-1$ the transport and lifetime identities in (d) hold
with $\beta_{-1}>1$ and $1-b_m\le0$. By L15049,
$G(R_m^{(-1)})$ grows on the scale $(3/2)^m$. For $3x+5$ the
inverse site with gap $1$ at $y=1$ is $-1$. This adds a source
at $1$. The uncorrected lifetime identity first fails at $m=2$,
when the two sides differ by $15/16$.

## What it does not give

The claim leaves inequality (8) of item 9 open. That inequality
asks for a uniform upper bound on $Q_m$ along an unbounded
sequence of depths. It is equivalent to a lower bound
$\sum_x(1-b_m(x))/x\ge m\lambda/2-O(1)$ along such a sequence.
The bound $Q_m\le m\lambda/2+1$ from (c) grows with $m$.
The argument leaves
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
open.

The signed limits in (b) and (c) take the starts in increasing
order. The proof gives no rate uniform in the depth. The
computed values reach depth $15$ and give no conclusion about
larger depths.

## What was on file and what is new

L15049 gives the increment $G(R_{j+1})-G(R_j)=\lambda/2-D_j$ and
its analogues for the offsets $-1$ and $5$, with $D_j$ as a sum
over sites.
[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_index|L15382]]
(a) gives related sums with the infinite product. It groups
$((x\bmod3)-1)p(x)/x$ with $p=\lim_n b_n$ by levels of
escaping components. The total is $\lambda/2$ times the mean
of $p$. This is a different order of summation from (b). L15300 studies the mean of the same sign $(x\bmod3)-1$ on
invariant sets under the weights $(x/b_n(x))^{-8/7}$.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
and
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_index|L15434]]
hold the limit weights $R(y)/(y(3y+1))$ and their sums over
invariant sets and over the starts that miss $1$.
[[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]]
and
[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|L15866]]
hold the analogue on the shortcut clock, with the weights
$d_r(z)=z/Z_r(z)$ summed against a head measure, and state that an
upper bound on one sequence forces a finite total and no escape.
Item 9 of the open leads reports $Q_m=\sum_{j<m}(\lambda/2-D_j)+O(1)$
from a working text and asks for the terms to be grouped by
complete periods.

The proof of L13797 in Section 1 already gives the transport
and the product of the survival weights. See also
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_proof|L15105 before (1)]]
and the proof of L15382 before (7).
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]]
studies the loss at a fixed shortcut time. Clause (a) groups
the loss by starting site and telescopes over the odd steps.
Clause (b) gives a direct signed cutoff at each finite depth.
Clauses (c) and (d) compare the cutoffs and propagate the
offset-five source through the remaining steps.

**The search behind "new".** On 2026-12-26 and 2026-12-27 the
ledger was searched for lifetime, discount, killed, survival,
virial, log moment, digamma, harmonic sampling, (x mod 3)-1,
x/Z_, 1/x-1/Z and the sum of D_j. The rows of L529, L13708,
L13778, L13779, L13795, L13797, L14081, L14361, L14710, L15046,
L15047, L15049, L15300, L15319, L15320, L15382, L15383, L15434,
L15860 to L15866 and L15894 were read, and the rows of
`models_computation` numbered L15400 and above on the first date.
The theory and research pages were searched for discounted walk,
b_inf and 1-b_m. The library was searched for digamma and
harmonic sampling; its files with these words concern other
subjects. No search of the external literature was made.

## Standing

Proved at tier 0. Clauses (a) and (b), and the sums over sites in
(d), use no other claim. Clause (c) and the formulas for $G$ in
(d) are proved relative to the statement of L15049, which is at
tier 0. Claude Fable wrote the argument. A separate GPT-6 reader
checked the proof and another compared it with the related
claims. These readings confer no tier. No Lean declaration
covers the claim.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
supplies, by its statement, the increment
$G(R_{j+1}^{(d)})-G(R_j^{(d)})=\lambda/2-D_j^{(d)}$ for
$d\in\{1,-1\}$, and the same with the added term
$(3/2)R_j^{(5)}(-1)$ for $d=5$. It also supplies the definitions
of $G$ and $R_j^{(d)}$. The existence of $G$ and the comparison
with $Q_m$ are proved again on the proof page.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_proof|proof]].
Check in Section 1 that the inverse sites of $y$ are exactly the
odd $x$ with $Sx=y$; in Section 2 the exchange of sums and the
absolute convergence of the difference in (2.3); in
Section 3 the two partial fractions and the four integrals; in
Section 5 the constants $-1$ and $3/2$; and in Section 7 the
sign of every term for $d=-1$ and the single nonpositive inverse
site for $d=5$. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/_index|tests]]
check the transport identity exactly at depths up to $3$ for the
three offsets, and every identity of the statement in double
precision. They do not prove an identity over all starts: the
unsigned sums over starts are cut at a bound and compared with a
stated tolerance.

## Roadmap

- [ ] A lower bound $\sum_x(1-b_m(x))/x\ge m\lambda/2-O(1)$ along
  a sequence of $m$. This is inequality (8) of
  [[research/kills_and_linear_floor/open_leads|item 9 on divergent orbits]],
  and it would give L529. No such bound is known.
- [ ] The dictionary with the shortcut clock: decide whether
  $G(R_m)$ differs by a bounded amount from the sums $S_n$ of
  L15866, so that (8) is the finiteness of the total $\Theta$ of
  L15865. This is open.
- [ ] A proof of the increment identity of L15049 at offset $1$
  from clause (b), by comparing the cutoff over starts with the
  cutoff over sites. It would make clause (c) independent of
  L15049.
