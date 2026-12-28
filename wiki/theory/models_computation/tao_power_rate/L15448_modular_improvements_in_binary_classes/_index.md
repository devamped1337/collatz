---
name: theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes
desc: |
  Count strict improvements over the reciprocal caps, uniformly
  in binary and ternary classes of growing precision. The first
  improving modulus has a uniform limiting law. This gives no
  individual bound on the modulus needed at a given label.
tags: []
sources: []
id: L15448
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers.
  H is the first visit to 1 from date 0, infinite on a miss,
  rho the density of visitors. Logs are binary. For bits xi_i
  of departures, put J_i=sum_(j<i)xi_j, D_i=2J_i-i,
  C_i=2^D_i, P_k=sum_(i<k)C_i, theta=log 3,
  gamma=1-theta/2, c=sqrt(2 gamma/pi).
  For odd q>=81 put B=q+1, v=log B. Let W_q be the greatest
  nonnegative vector on 1,...,q capped by 1/B at 1 and 1/d
  at d>1 with W_q(d)<=W_q(d/2)/2+2W_q((3d+1)/2) at every
  label, using modular division and q for zero.
  Let N(q,a,k) be 3^ell times the count of 2<=d<=q with
  d W_q(d)<1, d=a mod 2^k and d=b mod 3^ell, suppressing b,ell.
  On infinite words use mu,Z of L15447. Put lambda_i=3^J_i/2^i,
  (a_i,beta_i)=(1,1) on ones and (4,3) on zeros,
  F(u)=sum_(i>=0) a_i u C_i/(1+beta_i u lambda_i).
  For Z finite there is a unique U in (0,1) with F(U)=1.
  Set I(nu)=integral U(nu omega) dmu(omega), I0=I(empty).
  For k>=1 let nu be the first k bits of a, P=P_k, r=P/C_k,
  w=log(B lambda_k/P), H0(r)=integral r/(r+Z) dmu,
  E(r,w)=2 Phi(sqrt(gamma/w) H0(r))-1 for standard normal Phi.
  Uniformly as q tends to infinity over all classes with
  k+ell<=eta v, eta=min(1/64,e_64/64) using e_A of L15447,
  N(q,a,0) ~ rho c I0 B/sqrt(v) and for k>=1,
  N(q,a,k) ~ rho B 2^(-k) I(nu) E(r,w)/H0(r).
  H0(r)=log r+O(1) for r>=1 and
  P I(nu)=H0(r)(1+O(P^(theta-2)))/3.
  For k=0 the law of (d/B,d W_q(d)) on these labels in units
  B/sqrt(v), retaining the ternary multiplier, tends weakly to
  the image of rho c [F(u)<1] du dmu, 0<u<=1, by (u,F(u)).
  For k+ell<=eta v/2 and a uniformly chosen improved label in
  the classes, its least improving odd modulus >=max(81,d)
  divided by q tends in law to uniform on [0,1].
  The same holds for d W_q(d) if k>=1 and P tends to infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150, L14438, L15447]
created: 2026-12-26T08:13:37Z
updated: 2026-12-26T09:12:48Z
---

# theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_proof|_proof]]: The true path determines the weight. Split off a parity word,
then count suffixes below a ceiling depending on the word
and on the rescaled label. Small labels require a separate
uniform bound.

[[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence/_index|evidence/]]: Compare the greatest modular vector with the true path
costs and count improved labels through the suffix classes
with exact rational arithmetic.

***

**The number of labels strictly below their reciprocal caps has
a relative asymptotic in every allowed binary and ternary class,
including classes whose parity words have large odd excess.**

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Count
the first visit $H$ to one from date zero and write $H=\infty$
on a miss. Write $\rho>0$ for the natural density of visitors.
All logarithms are binary. Put $\xi_i=T^i a\bmod 2$ for the
departure bit at date $i$ from a start $a$ and write
$$
 J_i=\sum_{j<i}\xi_j,\quad D_i=2J_i-i,\quad
 C_i=2^{D_i},\quad P_k=\sum_{i<k}C_i,\quad
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad c=\sqrt{2\gamma/\pi}.
$$

For odd $q\ge81$ put $B=q+1$ and $v=\log B$. Among
nonnegative vectors on $1,\ldots,q$ take the coordinatewise
greatest $W_q$ satisfying
$$
 W_q(1)\le1/B,\quad W_q(d)\le1/d\quad(d>1),\qquad
 W_q(d)\le\tfrac12W_q(d/2)+2W_q((3d+1)/2)\quad(1\le d\le q).
$$
Use modular division in the arguments, representing zero by $q$.

For integers $k,\ell\ge0$ and any classes $a\bmod 2^k$,
$b\bmod3^\ell$ write
$$
 N(q,a,k)=3^\ell\#\{2\le d\le q:
 dW_q(d)<1,\ d\equiv a\bmod2^k,\ d\equiv b\bmod3^\ell\}.
$$
The arguments $b,\ell$ are suppressed. The factor $3^\ell$
lets us compare directly with the count with $\ell=0$.
Use any positive representative of $a$. Its first $k$
departure bits $\nu$ depend only on its class.

### The constants

Use the walk measure of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]]. With bits coding steps
$+1,-1$ for one and zero, write $S_i$ for the height after
$i$ steps from zero and $Z=\sum_{i\ge0}2^{S_i}$. On each
length $n$ word the measure $\mu_K$ gives mass
$2^{-n}[\,\max_{i\le n}S_i\le K\,]\,(K+1-S_n)$. Write
$\mu=\lim_{K\to\infty}\mu_K$ for the increasing limit.

For finite or infinite words put $\lambda_i=3^{J_i}2^{-i}$.
Use $(a_i,\beta_i)=(1,1)$ at odd departures and $(4,3)$ at
even departures. For $Z<\infty$ let $U$ be the unique root
in $(0,1)$ of
$$
 F(U)=1,\qquad
 F(u)=\sum_{i\ge0}\frac{a_i u C_i}{1+\beta_i u\lambda_i}.
$$
For any fixed word $\nu$, including the empty word, put
$$
 I(\nu)=\int U(\nu\omega)\,d\mu(\omega),\qquad
 I_0=I(\varnothing),\qquad c_*=cI_0 .
$$
These integrals are finite and positive. For $k\ge1$ use
the data of the length $k$ word to define
$$
 P=P_k,\quad C=C_k,\quad r=P/C,\quad w=\log(B\lambda_k/P),
 \quad \mathcal H(r)=\int \frac r{r+Z}\,d\mu,\quad
 E(r,w)=2\Phi\big(\sqrt{\gamma/w}\mathcal H(r)\big)-1
$$
with $\Phi$ the standard normal distribution function and
$w>0$ in the range below. Then $\mathcal H(r)=\log r+O(1)$
for $r\ge1$, and uniformly in the word,
$$
 \mathcal H(r)/4\le PI(\nu)\le\mathcal H(r)/2,\qquad
 PI(\nu)=\frac{\mathcal H(r)}3(1+O(P^{\theta-2})).
$$

### Counts and thresholds

Take $\eta=\min(1/64,\epsilon/16)$ with $\epsilon$ from
[[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]]. Uniformly as $q\to\infty$, for all the stated
classes with $k+\ell\le\eta v$,
$$
 N(q,a,0)\sim\frac{\rho c_* B}{\sqrt v},\qquad
 N(q,a,k)\sim\frac{\rho B}{2^k}I(\nu)\frac{E(r,w)}{\mathcal H(r)}
 \quad(k\ge1).
$$
At $k=0$ give each improved label in the prescribed ternary
class mass $3^\ell\sqrt v/B$. The law of $(d/B,dW_q(d))$
then converges weakly to the image of
$$
 \rho c [F(u)<1]\,du\,d\mu,\qquad 0<u\le1,
$$
by $(u,\omega)\mapsto (u,F_\omega(u))$.

For $k+\ell\le\eta v/2$ choose a label uniformly among
the strict improvements in the classes. Let $q_d$ be the
first odd $q'\ge\max(81,d)$ with $dW_{q'}(d)<1$. Then
$q_d/q$ tends in law to uniform on $[0,1]$. If also $k\ge1$
and $P\to\infty$, the same holds for $dW_q(d)$.

## What it says

For each fixed binary word $\nu$ the share of improvements
in its class tends to $2^{-k}I(\nu)/I_0$. The quantity
$\log r$ can become comparable to the square root of the
remaining logarithmic height $w$. At that scale the full
normal distribution function enters the count. The law
is relative even for words with $P$ nearly $2^k$.

## What it does not give

A miss would have no improving modulus.
The uniform law applies after conditioning on improvement.
The limit at $k=0$ gives a different description of
$dW_q(d)$ from that at $P\to\infty$. Neither result
decides whether every start reaches one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] gives an exact threshold and a certificate
for a single coordinate. It also controls maximizers as the
modulus changes. [[theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_index|L13870]] takes minima of two other
objectives on a ternary class. [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] and [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index|L15342]]
compare shortest inverse paths, normalized costs and ties.
Here the observable is the count of all coordinates strictly
below their caps. Its leading factor depends on the whole
binary word through $I$, with a further correction that is
uniform down to small class sizes. The proof includes a
simultaneous ternary restriction on the original label.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library Markdown pages were searched for L14438,
improved labels and lifts, modular caps and weights, strict
improvement, greatest nonnegative vectors, $W_q(d)$ and
$dW_q(d)$. The comparison concerns that corpus. No outside
priority is claimed.

## Standing

Author-recorded at tier 0. An Astra working text supplied
the binary count, root estimates and threshold law. The card
author (Astra) read the text, rederived the tests and all
ceiling regimes and carried the count through a simultaneous
ternary restriction. An Astra reader independent of both
writer and card author read the text and the reconstruction,
checking the restricted progression and normalization.
Earlier claims were read at the scope used below and taken
at their own standing without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] supplies the modular
formula, bounds, monotonicity and real threshold. The
elementary bound in [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] controls the sum of
reciprocals on a distinct pre-hit segment. [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]]
supplies the visitor limits, including the occupation sum
and the walk measure in the same ternary range.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_proof|proof]] follow one progression after
$k$ steps. Its spacing is $3^{J_k+\ell}$. Check the
dyadic estimate near $dP/B=0$, the derivative bound
for bounded $P$ and the distinction between bounded,
slowly growing and larger ceilings. For the threshold
law compare the count at the last odd modulus below a
fixed fraction of $q$. The [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence/_index|finite checks]]
compare the modular inequalities directly with the
path formula and a separate count by suffix classes.

## Roadmap

The stated counts are proved. The corresponding fixed-start
limits and their implications for cycles and escape are in
[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_index|L15449]].
