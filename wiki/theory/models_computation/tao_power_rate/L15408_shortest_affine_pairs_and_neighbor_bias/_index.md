---
name: theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias
desc: |
  Only four group elements attain the shortest nonzero
  coalescence length. At an odd center the right neighbor
  has strictly more permanent disagreement than the left.
  Under the rational Subspace Theorem a third of split
  triples isolate the center. Signed length and bit limits
  test whether every positive start reaches one. The triple
  test at primes needs a prefix comparison.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513–590, equation (1.1)"
id: L15408
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, J_t counting odd inputs before t.
  For g=(d,b): x->3^d x+b with integer d and b in Z[1/3] use
  the metric psi(gh^(-1)), psi(g)=lim E|d+J_t(gx)-J_t(x)| on
  Haar Z_2. Let L(b)=psi(0,b), A=psi(1,-1), C=psi(1,2).
  A=psi(1,0), C=psi(1,1), 2L(1)=2L(1/3)=A+C,
  5A-7C>=(C+1)/512, A<=2C-1/2. For d>=1, psi(d,b)>=C+d-1.
  The minimum off identity is C exactly at (1,1),(1,2), and
  their inverses. Within any positive uniform error there are
  continuum many other proper right-invariant metrics agreeing
  on all pairs of nonnegative degree and integral intercept
  and violating the one-step equation at (0,1/3).
  Take x uniform on odd integers in (X,2X], integer X tending
  to infinity, theta=log_2 3, gamma=1-theta/2, B=log_2 X,
  N=floor(B/gamma). Let k>=1 be odd with log k=o(B) and
  y_-=x-k, y_0=x, y_+=x+k. Agreement means equal sites and
  counts at a common date. Put A_+/-=psi(1,(1-/+3k)/2),
  u=L(k)/sqrt(pi N). A_+ + A_-=2L(k), |A_+ - A_-|<=2A+L(1).
  Permanent disagreement for center and right or left has
  probability ~2A_+/-/sqrt(pi N), for outer rows ~2u.
  At k=1 right to left ratio tends to A/C in (7/5,2) and
  right to unrestricted integer right ratio to A/L(1) in (7/6,4/3).
  For the rest assume the finite-place rational Subspace Theorem
  at infinity, two, and three. Partition the rows by agreement at
  N or eventual agreement. The partitions differ with probability
  o(u) and three classes have probability o(u). In either case
  a split S into >=2 classes has probability ~3u. Given S the
  probability of isolating only the center tends to 1/3. For
  right and left it is (2A_+/-/L(k)-1)/3+o(1), with limits in
  (4/9,5/9),(1/9,2/9) at k=1, both tending to 1/3 for k->infinity.
  Use R(y)=3y+2^v_2(y), ell_j(y)=floor(log_2 R^j(y)),
  H_i=1_{20 ell_N(y_i)>=39 N}. Let d_E be the density of
  component E under meeting at any dates, d that of one.
  Set a_E=(p_E/q_E-theta)/(2 gamma) for a least lap of p_E
  steps with q_E odd inputs, zero on escape.
  K=2 sqrt(gamma/pi) sum_(E,F) d_E d_F sqrt(|a_E-a_F|).
  Pr(H_-=H_+!=H_0 given S) -> 2d(1-d)/3, at least
  2(2^(-3750000001))^2/(3 y_*) if least start y_* misses one.
  At k=1 put D_+/-=sqrt(|ell_N(x+/-1)-ell_N(x)|).
  E D_+ -> KA, E D_- -> KC, sqrt(N) Pr(H_0!=H_+/-) ->
  4A_+/- d(1-d)/sqrt(pi), E(D_+-D_-) -> K(A-C), and
  X^(-1) sum_(X<x<=2X) (-1)^(x+1) D_+(x) over all integers
  tends to K(A-C)/2. Each signed limit, scaled mismatch, and
  conditional bit limit vanishes iff all positive starts reach one.
  The partition and conditional bit results hold also on uniform
  prime centers P if the following comparison to odd centers O
  holds. Take r=2 floor(10^(-5)B/2),
  n0=2 floor((1-0.0004)B/(2 gamma))+r. Uniformly for sets E of
  odd classes mod 2^r of odd mass mu>=B^(-1), and tests |f|<=1
  of x mod 2^r and (T^n0 y_i,J_n0(y_i)) for all three rows,
  assume |E_P 1_E f-E_O 1_E f|=o(mu) along the given shifts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14401, L15406, L15410, L15413]
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_proof|_proof]]: Locate the last possible state before agreement and use
an eleven-step triple for strictness. After one odd-center
step the two directional costs add to twice the translation
length. Three separated records have smaller probability.

[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence/_index|evidence/]]: Check both children of seven states, an eleven-step
residue class, lifted lengths, and exact eventual partitions
of odd and prime triples through the octave at 2^20.

***

**At an odd center the right neighbor has a strictly higher
asymptotic rate of permanent disagreement than the left, while
one third of separated triples isolate the center under the
rational Subspace Theorem.**

## Statement

Use $T(2x)=x,\ T(2x+1)=3x+2$ and let $J_t$ count odd inputs
before $t$. For $g=(d,b)$ acting by $gx=3^dx+b$ with
$d\in\mathbb Z,\ b\in\mathbb Z[1/3]$, use the right-invariant
metric $\psi(gh^{-1})$ given by
$$
 \psi(d,b)=\lim_{t\to\infty}\mathbb E_{\rm Haar}
       |d+J_t(gx)-J_t(x)|,\qquad L(b)=\psi(0,b).
$$

### Shortest distances and nonuniqueness

Put $A=\psi(1,-1)$ and $C=\psi(1,2)$. Then
$$
 A=\psi(1,0),\quad C=\psi(1,1),\quad L(1)=L(1/3)=(A+C)/2,
 \qquad 5A-7C\ge(C+1)/512,\quad A\le2C-1/2.
$$
For $d\ge1$, $\psi(d,b)\ge C+d-1$. The shortest nonzero
length is $C$, attained only at $(1,1),(1,2)$, and their
inverses. In particular
$$
 \frac75<\frac AC<2,\quad \frac76<\frac A{L(1)}<\frac43,
 \quad\frac13<\frac{A-C}{L(1)}<\frac23 .
$$
For every $\epsilon>0$ there are continuum many other proper
right-invariant metrics within uniform distance $\epsilon$ of
this metric agreeing with it on every pair of maps of
nonnegative degree and integral intercept. They can all be
chosen to violate the one-step equation at $(0,1/3)$.

### The two directions and the three records

Take positive integer $X\to\infty$ and put
$$
 B=\log_2 X,\qquad \theta=\log_2 3,\qquad
 \gamma=1-\theta/2,\qquad N=\lfloor B/\gamma\rfloor .
$$
Let $x$ be uniform on the odd integers of $(X,2X]$. For a
positive odd $k$ with $\log_2 k=o(B)$, put
$$
 y_-=x-k,\quad y_0=x,\quad y_+=x+k,\qquad
 A_\pm(k)=\psi(1,(1\mp3k)/2),\qquad u=L(k)/\sqrt{\pi N}.
$$
Two starts agree at a date if both their sites and their
odd counts agree then. Denote by $\tau_{ij}$ their first
agreement date, infinity if none. Then
$$
 A_+(k)+A_-(k)=2L(k),\qquad
 |A_+(k)-A_-(k)|\le2A+L(1),
$$
and the permanent disagreement probabilities satisfy
$$
 \Pr(\tau_{0\pm}=\infty)\sim\frac{2A_\pm(k)}{\sqrt{\pi N}},
 \qquad \Pr(\tau_{-+}=\infty)\sim2u .
$$
At $k=1$ the right to left probability ratio tends to $A/C$.
The ratio of the right probability to that for the same pair
at an unrestricted integer center tends to $A/L(1)$.

Assume the finite-place rational Subspace Theorem at infinity,
two, and three for the remaining results. Partition the rows
by agreement at $N$ or by eventual agreement. Write $S$ for
at least two classes and $I_i$ for the event that both other
rows belong to the same class and $i$ lies outside it.
The partitions differ with probability $o(u)$. Three distinct
classes have probability $o(u)$. For either partition,
$$
 \Pr(S)\sim3u,\qquad
 \Pr(I_0\mid S)\to\frac13,\qquad
 \Pr(I_\pm\mid S)=\frac{2A_\pm(k)/L(k)-1}{3}+o(1).
 \tag{1}
$$
At $k=1$ the right and left limits are in $(4/9,5/9)$ and
$(1/9,2/9)$ respectively. When $k\to\infty$ both tend to $1/3$.

### A bit and a signed variation

For positive $y$ put
$$
 \mathcal R(y)=3y+2^{v_2(y)},\quad
 \ell_j(y)=\lfloor\log_2\mathcal R^j(y)\rfloor,\qquad
 H_X(y)=\mathbf1_{\{20\ell_N(y)\ge39N\}} .
$$
Components are defined by meeting at possibly different dates.
Let $d_E$ be the natural density of component $E$ and $d$
the density of the component of one. On a cyclic component
with least shortcut lap of $p_E$ steps and $q_E$ odd inputs
set $a_E=(p_E/q_E-\theta)/(2\gamma)$. Set $a_E=0$ on escape.
Write
$$
 K=2\sqrt{\gamma/\pi}\sum_{E,F}d_Ed_F\sqrt{|a_E-a_F|}.
$$
For $H_i=H_X(y_i)$ at either partition above,
$$
 \Pr(H_-=H_+\ne H_0\mid S)\longrightarrow\frac{2d(1-d)}3 .
 \tag{2}
$$
If the least positive start missing one is $y_*$, this limit
is at least $2c_*^2/(3y_*)$ for $c_*=2^{-3750000001}$.

At $k=1$ write
$D_\pm(x)=\sqrt{|\ell_N(x\pm1)-\ell_N(x)|}$.
For the odd law,
$$
 \mathbb E D_+\to KA,\qquad \mathbb E D_-\to KC,\qquad
 \sqrt N\Pr(H_0\ne H_\pm)\to\frac{4 A_\pm(1)}{\sqrt\pi}d(1-d).
$$
In particular
$$
 \mathbb E(D_+-D_-)\to K(A-C),\qquad
 \frac1X\sum_{X<x\le2X}(-1)^{x+1}D_+(x)\to K(A-C)/2
 \tag{3}
$$
where the sum is over **all** integer centers. Each limit in
(2)–(3) and each scaled mismatch limit is zero exactly when
every positive start reaches one.

### Conditional prime comparison

The triple conclusions (1)–(2), including the partition error
bounds, also hold for uniform prime centers in $(X,2X]$ under
the following additional hypothesis. Put
$$
 r=2\lfloor10^{-5} B/2\rfloor,\qquad
 n_0=2\lfloor(1-0.0004)B/(2\gamma)\rfloor+r.
$$
Use $P,O$ for the prime and odd laws. For a set $E$ of odd
classes modulo $2^r$ of odd mass $\mu_E\ge B^{-1}$ assume
$$
 \left|\mathbb E_P\mathbf1_E f-\mathbb E_O\mathbf1_E f\right|
       =o(\mu_E)
$$
uniformly in $E$ and tests $|f|\le1$ of
$x\bmod 2^r$ and $(T^{n_0}y_i,J_{n_0}(y_i))_{i=-,0,+}$
along the indicated sequences of $k$. The error is relative
to the prefix mass.

## What it says

The first step from an odd center produces two different affine
pairs. The shortest nonzero distance occurs on the left at unit
spacing. A single residue class of eleven-step histories makes
the asymmetry strict. It also ensures that subtracting the two
absolute length variations retains a nonzero coefficient.
The alternating sum implements this subtraction on all centers.

## What it does not give

Permanent disagreement concerns equality at a **common** date
with equal counts. It can occur for two starts both reaching
one. The one-third fraction alone gives no bound on $d$.
The length and bit limits are unevaluated. The conditional
prime comparison is assumed and no error bound for extrapolating
a finite sample is claimed.

## What was on file and what is new

L14682 gives the one-step relations and uniqueness subject to
them. Its second roadmap question asks whether right invariance
and the values on the monoid suffice. The answer here is
negative. L14659 excludes the middle split for two different
affine triples. L14401 gives pair probabilities and labels.
L15410 and L15413 give the family and length inputs. Here we
locate every minimizer, prove strict bounds between the two
directions, and calculate the isolation fractions and the
signed and threshold tests at odd centers.

**The search behind "new".** On 2026-12-26 the ledger, theory
and research pages, and library were searched for the shortest
nonzero distance, right-invariant extensions, the constants
$L(1,-1),L(1,2),L(0,1/3)$, signed variation, neighbor bias,
isolating the center, neighboring binary lengths, and the
threshold $39/20$. Related cards on affine constants, triples,
and labels were read for comparison. No outside literature
search was made.

## Standing

Author-recorded, tier 0. The metric, extension, and neighbor
arguments came from working texts written by Astra. A separate
Astra reader read those sources independently of the writer
and the card's author, checking the source argument and the
outline including the weighted extension. The card's author,
Astra in another context, derived the proof including the
eleven-step class, extension by weighted words, restriction to
odd centers, partition identities, and transfer under the stated
hypothesis. The bounded difference of the two affine constants
and the consequence at growing $k$ were derived by the card's
author after that reading. These roles use the same model
family. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
supplies properness, the metric, restart, departure identity,
and the pair bound of its proof.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies fair survival, permanent disagreement, and the product
law for labels with empty target set at the three affine pairs.
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
controls the probability of three distinct records and the
late finite tail on integer samples.
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
gives the individual length profiles at index $N$ and the
separated slopes.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at exponent zero gives a positive density lower bound by a
fixed odd target prime to three. These results were read and
used as stated. The label, family, and profile clauses assume
the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
at $K=\mathbb Q$, places infinity, two, and three, with fixed
forms and dimension in those inputs. The library records
claims checked at statement level. The theorem's proof was
not verified here. No prime equidistribution input is taken
as proved on this card.

## How to verify

In the [proof](_proof.md) check that (1) splits a nonnegative
count at the first visit, and that the eleven-step endpoints
agree in both site and count. In the triple calculation retain
the three-class term before bounding its probability. Check
that bit differences imply separation at $N$ and every prime
test transferred vanishes off the specified prefix event.
The [[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence/_index|finite computations]]
check the restarts, lifted lengths, and observed partitions.

## Roadmap

Find tighter bounds on $A/C$. Give a quantitative error for
the conditional bit test that can be compared with the bound
from a least counterexample.
