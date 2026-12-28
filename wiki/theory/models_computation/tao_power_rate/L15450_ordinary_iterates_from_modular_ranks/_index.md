---
name: theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks
desc: |
  The labels of the lowest modular weights in distant intervals
  recover ordinary iterates simultaneously for many starts.
  Their count has an explicit limiting coefficient. A forced
  congruence can fail at the endpoint where the count still holds.
tags: []
sources: []
id: L15450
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
  Use mu,Z,mu_0 of L15447. Let V=3(Z-2), G(t)=mu(V<t).
  Its measure has an L2 density positive almost everywhere on
  (0,infinity). G(t)/t is nonconstant and periodic in log t with
  period one on 0<t<=18. For the characteristic function psi
  of (Z-2)/(3/2) under mu_0 in cycles, the series over integers
  m of squared moduli of psi(m) weighted by log(2+abs(m))^s
  converges exactly for 0<=s<1 among s>=0.
  Let eta=min(1/64,e_64/64) with e_A of L15447. Take integers
  k,s>=0 with k+s<=eta v, X>=B^(1/4), X 2^(k+s)/B tending
  to zero as q tends to infinity, positive integer a and
  A_k=2+3P_k(a)+6C_k(a), w*=log(X 3^J_k(a)/2^(k+s)).
  For fixed 0<t<=18 the count of X/2<d<=X, d=a mod 2^k with
  B W_q(d)<A_k+t C_k(a) 2^(-s) is uniformly asymptotic to
  rho c G(t) X/(2^(k+s+1) sqrt(w*)).
  For t<18 all these labels eventually have
  (d-a)/2^k=-3^(-J_k(a)) T^k a mod 2^s, which can fail at 18.
  The first floor(X/(2^(k+s) v)) labels in increasing weight
  order within this class and interval satisfy the congruence
  regardless of ties. For K tending to infinity, 3K<=eta v,
  take X=B/2^(4K), s=2K. These ranks determine T^k a through
  K for every 1<=a<=2^K. With common tie order and the same
  floor(X/(2^(3K) v)) initial ranks, the sets change completely
  at odd steps and stay fixed at even steps. The number of
  changes is J_K(a), hence K/2+O_a(1) on visits, at least
  K/log(3+1/a) at a least miss and >=K/theta-O_a(1) on escape.
  The ranks recover W_r at every odd 81<=r with r+1<=2^(K/5).
  For sufficiently large N, 3N<=K, 1<=a<=2^(N/10), 1<=p<=N/2,
  parity agreement at i and i+p for N<=i<2N is equivalent
  to T^(N+p)a=T^N a.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150, L14438, L15447]
created: 2026-12-26T08:13:38Z
updated: 2026-12-26T09:12:48Z
---

# theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_proof|_proof]]: A decomposition by last downward departures gives a square
integrable density. A first odd step forces an excess in the
scaled weight and excludes a wrong residue. Reading nested
classes gives the iterates and smaller weight vectors.

[[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence/_index|evidence/]]: Check low weights, rank residues, site recovery, changes
of the selected sets and an odd label at the excluded
residue threshold.

***

**The positions of the lowest modular weights in distant binary
classes recover exact ordinary iterates through a positive
multiple of the logarithm of the modulus.**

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

### Counting low weights

Use the walk measure of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]]. With bits coding steps
$+1,-1$ for one and zero, write $S_i$ for the height after
$i$ steps from zero and $Z=\sum_{i\ge0}2^{S_i}$. On each
length $n$ word the measure $\mu_K$ gives mass
$2^{-n}[\,\max_{i\le n}S_i\le K\,]\,(K+1-S_n)$. Write
$\mu=\lim_{K\to\infty}\mu_K$ for the increasing limit.

Put $V=3(Z-2)$ and $G(t)=\mu(V<t)$. Take
$\eta=\min(1/64,\epsilon/16)$ with $\epsilon$ of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]].
For integers $k,s\ge0$ with $k+s\le\eta v$ take a positive
representative $a$ of a class modulo $2^k$. Use the data of
its first $k$ parities to set
$$
 A_k=2+3P_k+6C_k,\qquad
 \lambda_k=3^{J_k}2^{-k},\qquad
 w_*=\log(X\lambda_k 2^{-s}).
$$
Let $X\ge B^{1/4}$ and $X2^{k+s}/B\to0$ as odd $q\to\infty$.
For each fixed $0<t\le18$ the number of labels with
$$
 X/2<d\le X,\qquad d\equiv a\bmod 2^k,\qquad
 BW_q(d)<A_k+t C_k2^{-s}
$$
is uniformly asymptotic to
$$
 \frac{\rho c G(t) X}{2^{k+s+1}\sqrt{w_*}} .
$$
For $0<t<18$ every one of these labels eventually satisfies
$$
 (d-a)/2^k\equiv-3^{-J_k(a)}T^k a\bmod 2^s .                   \tag{1}
$$
At $t=18$ this last conclusion can fail.

The image of $\mu$ by $V$ has an $L^2(0,\infty)$ density
positive almost everywhere. On $0<t\le18$, $G(t)/t$ is a
bounded, positive, nonconstant function of $\log t$ of
period one. For the characteristic function
$\psi(u)=\int e^{2\pi i u (Z-2)/(3/2)}\,d\mu_0$ and $\alpha\ge0$,
$$
 \sum_{m\in\mathbb Z}(\log(2+|m|))^\alpha|\psi(m)|^2<\infty
 \quad\Longleftrightarrow\quad\alpha<1 .
$$

### Recovering the ordinary sites

Sort all labels in the given interval and class by increasing
$W_q(d)$, breaking ties arbitrarily. Eventually every one of
the first $\lfloor X/(2^{k+s}v)\rfloor$ ranks satisfies (1).

Let $K\to\infty$ be integral with $3K\le\eta v$. Take
$X=B/2^{4K}$, $s=2K$. Simultaneously for every
$1\le a\le2^K$ and $0\le k\le K$, take any one such label
$d_k$ in the class of $a\bmod 2^k$ and set $t_k=(d_k-a)/2^k$.
Then
$$
 \xi_k=t_k\bmod2,\qquad
 T^k a=(-3^{\sum_{i<k}\xi_i}t_k)\bmod 2^{2K}
$$
with least nonnegative remainders.

Keep a common tie order and the same number
$\lfloor X/(2^{3K}v)\rfloor$ of first ranks at each $k$.
Passing to the next class of $a$ leaves their set unchanged
when $\xi_k=0$ and replaces the entire set when $\xi_k=1$.
The number of replacements is $J_K(a)$. It is
$K/2+O_a(1)$ on a visit, at least $K/\log(3+1/m)$ at a least
miss $a=m$, and at least $K/\theta-O_a(1)$ on escape.

The ranks determine the entire vector $W_r$ for every odd
$r\ge81$ with $r+1\le2^{K/5}$. For sufficiently large
integers $N$ with $3N\le K$, simultaneously for all
$1\le a\le2^{N/10}$ and $1\le p\le N/2$,
$$
 \xi_i=\xi_{i+p}\quad(N\le i<2N)
 \quad\Longleftrightarrow\quad T^{N+p}a=T^N a .
$$

## What it says

One uses only the labels in order. No numerical value of the
weight at the desired start enters the reconstruction. With
$K=\lfloor\eta v/3\rfloor$ the range of starts and the range
of reconstructed moduli both grow as positive powers of $q$.
At $q=2^{52}-1$ and $X=8192$, a finite example checks 840
choices of a label and precisions for (1).

## What it does not give

The forced even steps are on the path from the distant label
$d$. The start $a$ may still have any allowed continuation.
The result gives neither a speed bound for computing the order
nor a uniform time by which all starts must reach one.
The finite example samples the formulas at small precisions
outside the guaranteed asymptotic range of the constants.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] reads the weight at one coordinate from that
coordinate's ordinary path and gives a strict deadline on
improvement. [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|L15341]] and [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index|L15342]] compare shortest
sources, and [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]] and [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|L15344]] use records of
inverse levels. The rank in [[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_index|L15345]] is a matrix rank
across inverse depths. Here the positions in a sorted list
give ordinary forward iterates, including those of starts
outside the interval. The count law and the forced residue
have distinct endpoint behavior.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library Markdown pages were searched for L14438,
modular weights, lowest ranks and weights, ranks with parity
or iterates, upper occupation and $3(Z-2)$. The comparison
concerns that corpus. No outside priority is claimed.

## Standing

Author-recorded at tier 0. An Astra working text supplied
the density argument, low weight test and recovery. The
card author (Astra) read the text, rederived them, bounded
the prefix cost by the number of odd steps to enlarge the
range of $X$, and derived the endpoint counterexample.
An Astra reader independent of both writer and card author
read the text and the reconstruction, checked the sharper
bound and supplied the reduction of the endpoint count to
$t=9$. The card author checked that reduction. Both readers
recomputed the main example.
Earlier claims were read at the scope used below and taken
at their own standing without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]] gives the walk measure
and the joint visitor limits for the remaining progression.
[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]] supplies the modular formula, the lower bound
on improved weights and the deadline for the smaller
vectors. The elementary bound in [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] controls
the correction to the growth formula on escape.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_proof|proof]] check the product over runs in the
Fourier estimate and the positive density argument. Divide
the weight error by $C_k2^{-s}$ before taking limits. Compare
the first possible odd departure with the threshold $18$.
For recovery check the class displacement, common tie order
and the strict improvement deadline. The
[[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence/_index|finite checks]] compute exact weights, sort once,
check residues and recover sites and replacement counts.

## Roadmap

The rank and count laws are proved. Recovering a longer
prefix from a given modulus would require a sharper control
of the remaining ternary class or another way to read it.
