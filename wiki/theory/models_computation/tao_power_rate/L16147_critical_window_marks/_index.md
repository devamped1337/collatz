---
name: theory/models_computation/tao_power_rate/L16147_critical_window_marks
desc: |
  At the square root scale in log height the full list of
  tilted minima and first visits converges to a marked
  Brownian image. Exact times distinguish permanent classes.
  A Fredholm Pfaffian gives the probability of a constant mark.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16147
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2x)=x, T(2x+1)=3x+2, J_t odd departures before t,
  theta=log_2 3, gamma=1-theta/2, M_b=sqrt(b)/(2 sqrt(gamma)),
  sigma_b=theta M_b/gamma. For integers b,L tending to infinity
  with L/sqrt(b)->lambda in (0,infty), take x uniform on the
  integers in [2^b,2^(b+1)) and the window x,...,x+2^L-1.
  Join starts permanently when site and count agree at some
  common date. Let h be the earliest minimizer of 2^(t/16) T^t y,
  Lambda=T^h y, t_F first visit to a fixed finite positive set F
  (time zero allowed), missing on avoidance. W is the first site
  in the union of F and {y:Lambda(y)=y}.
  With probability tending to one equality of h gives the
  permanent partition, W and the triples (time,site,J_time)
  at h,t_F are constant per block including missing symbols,
  and hitting blocks have distinct t_F. Take one entry per block
  ordered by h, using the least start for each and to break ties.
  Mark each entry with W, the site Lambda, the first F-site or
  component on a miss, and t_F-h on a hit. For t=h,t_F include
  clocks (t-b/gamma)/sigma_b and (gamma J_t-b/2)/M_b where
  present. The list converges jointly with the block of x.
  Put z_-=-1/2, z_+=(p_*-1/2)/(1-theta p_*), where H_2(p_*)=
  theta p_* and 1/2<p_*<1/theta. Run coalescing standard
  Brownian motions from the interval I=2 sqrt(gamma) lambda
  [z_-,z_+] until time one. The limiting list is its ordered
  distinct endpoints U, identifying the image of zero. Each
  takes an independent W of its natural law, independent of
  the endpoints, with all its marks read from W. All present
  clocks equal that endpoint. In particular the probability
  all visit one by b/gamma+s sigma_b tends to
  E[rho^|U| 1_{max U<=s}] for its visitor density rho.
  Write A=length(I). For 0<=p<=1, 0^0=1, E[p^(|U|-1)]=
  P_A(p)=Pf_[0,A](J-(1-p)K), with K(x,y) for x<y the two
  rows (g,-g'), (g',-g'') at y-x, g(r)=erfc(r/2), diagonal
  blocks (0,1;-1,0)/sqrt(pi), other blocks by skew symmetry.
  For any binary f with f(Tx)=f(x) outside a finite set and
  natural mean p the probability all values are one tends
  to p P_A(p). For 0<p<1 the log_2 of the first positive
  shift changing f(x), infinity on absence, divided by sqrt(b)
  has a proper limiting law of survival p P_A(p)+(1-p) P_A(1-p)
  at lambda. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L16096, L16146]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16147_critical_window_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/_proof|_proof]]: Compare all paths to a fixed grid and realize each interior
grid point with an actual start. Restore the elapsed clocks.
The joint coalescence probabilities on a finite grid solve
the heat equation and yield the Pfaffian by differencing.

[[theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence/_index|evidence/]]: Iterate every offset of small windows at three lifts. Check
the first crossing and the common phase. Compare the two
Pfaffian expansions on every subset of a finite grid.

***

**A whole window has a finite limiting list of landing times.
One independent label at each time describes the tilted minimum
and visits to a fixed finite target.**

## Statement

Assume the rational Subspace Theorem at $\infty,2,3$.
Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $J_t$ for the odd departures before time $t$. Set
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 M_b=\frac{\sqrt b}{2\sqrt\gamma},\qquad \sigma_b=\theta M_b/\gamma .
$$
Take integers $b,L\to\infty$ with $L/\sqrt b\to\lambda\in(0,\infty)$.
Draw $x$ uniformly on the integers $2^b\le x<2^{b+1}$ and consider
$\mathcal W=\{x,\ldots,x+2^L-1\}$. A permanent class consists of
starts whose sites and odd counts agree at some common date.

For $y\in\mathcal W$ let $h$ be the earliest time minimizing
$2^{t/16}T^t y$, and $\Lambda=T^h y$. Fix a finite set $F$ of
positive integers, possibly empty. Let $t_F$ be the first hit time
of $F$, missing on avoidance, and $W$ the first site in
$F\cup\{v:\Lambda(v)=v\}$. All visits include time zero.

**Exact records.** With probability tending to one, equality of
$h$ gives the permanent partition. Within each class, $W$ and
the triples $(t,T^t y,J_t(y))$ for $t=h,t_F$ are constant,
including a missing triple on avoidance. Distinct hitting classes
have distinct first hit times.

**List law.** Give each permanent class one entry, using its least
start, and order by $h$, breaking ties by that start. Record the
class of $x$. Each entry gives $W,\Lambda$, the first site in $F$
or the meeting component on a miss, and $t_F-h$ on a hit. Two
sites are in the same component if their paths ever intersect,
possibly at different dates. Include the clocks
$$
             \frac{t-b/\gamma}{\sigma_b},\qquad
             \frac{\gamma J_t(y)-b/2}{M_b}
                     \qquad(t=h,t_F),                             \tag{1}
$$
using separate missing symbols for absent values.

Let $p_*$ be the root of $H_2(p)=\theta p$ with $1/2<p<1/\theta$,
where $H_2$ is binary entropy. Put
$$
 z_-=-1/2,\qquad z_+=\frac{p_*-1/2}{1-\theta p_*},\qquad
 I=2\sqrt\gamma\,\lambda [z_-,z_+],\qquad A=|I|.
$$
Run standard Brownian motions from a countable dense set of $I$
including both ends and zero. They are independent until meeting
and move together afterwards. Let $U$ be the set of their distinct
positions at time one. It is almost surely finite.

The list converges in distribution to the following experiment.

- Use the endpoints $U$ in increasing order and identify the image
  of zero as the entry for $x$.
- At each endpoint draw a label $W$ independently of the other
  labels and of the motions, from its limiting law on uniform
  initial intervals. Read the remaining marks from $W$ as in L16146.
- All present clocks at that entry have the endpoint value.

Use the disjoint union over finite lengths, ordinary convergence for
the clocks, and discrete coordinates for marks, indices and missing
symbols. In particular the normalized least and greatest $h$ have
limiting normal laws of variance one and respective means the two
ends of $I$. For the natural density $\rho$ of visitors to one,
$$
 \Pr(\text{all visit one by }b/\gamma+s\sigma_b)
     \longrightarrow\mathbb E\bigl(\rho^{|U|}1_{\{\max U\le s\}}\bigr)
                       \qquad (s\in\mathbb R).                     \tag{2}
$$

**Mark probabilities.** Write $g(r)=\operatorname{erfc}(r/2)$.
For $a<c$ define
$$
 K(a,c)=\begin{pmatrix} g(c-a)&-g'(c-a)\\ g'(c-a)&-g''(c-a)\end{pmatrix},
 \qquad K(a,a)=\frac1{\sqrt\pi}\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad K(c,a)=-K(a,c)^{\mathsf T}.
$$
For $0\le p\le1$ use $0^0=1$. The Fredholm Pfaffian below is
defined by the series in [Section 4](_proof.md). One has
$$
 P_A(p):=\mathbb E p^{|U|-1}
          =\operatorname{Pf}_{[0,A]}(J-(1-p)K).                    \tag{3}
$$
If $f$ is binary with $f(Ty)=f(y)$ outside a finite set and
natural mean $p$, the probability it is one on the whole window
tends to $pP_A(p)$. Take $0<p<1$ and let $H$ be the least
positive shift with $f(x+H)\ne f(x)$, infinite on absence. Then
$\log_2 H/\sqrt b$ has a proper limiting distribution with survival
at $\lambda$ equal to
$$
               pP_A(p)+(1-p)P_A(1-p).                             \tag{4}
$$

## What it says

The chance that all starts ever visit one tends to
$\mathbb E\rho^{|U|}$. A single block has probability
$P_A(0)=\operatorname{erfc}(A/2)$. Even on several blocks the
landing times and marks need only a finite random list.

## What it does not give

The result does not determine $\rho$ or rule out other components.
The convergence fixes $\lambda$ and the target set. It gives no
uniform approximation as the interval $I$ grows.

## What was on file and what is new

The ledger search covered short intervals, permanent classes,
coalescing paths and marks. L14552 gives survival estimates for
many classes. L15498(b,c) gives mark and disagreement probabilities,
including the expectation form of a constant-color probability.
Here the full list keeps the clock of every class, the distinguished
start, joint labels and exact ties. Formula (3) evaluates the
generating function by the coalescing Brownian kernel. For related
Brownian results see Glinyanaya and Fomichov,
[cluster counts, equation (2)](https://arxiv.org/pdf/1712.05098),
and FitzGerald, Tribe and Zaboronski,
[derived kernels, equations (7)–(9) and Section 3.2](https://arxiv.org/pdf/2107.14504).
The proof derives (3) directly. No priority for the Brownian
identity is claimed.

## Standing

A GPT-6 card author read the working argument on critical windows,
derived the two grid inclusions from the stated counts and proved
the Pfaffian formula by finite differences. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(b,e)]]
supplies first contraction and count support.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares close exponents.
[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_index|L16146]]
gives finite lists with adjusted counts and the sparse set bound.
The [proof](_proof.md) uses the representing-family lemma
`short_intervals_grid` in
`paper/parts/p02_two_starts/short_intervals.tex` for the coverage
of all shifted sites at an early date.
The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
enters through the word and partition estimates of L16146 over
the rationals at $\infty,2,3$ with fixed forms in each fixed
dimension. The library checked its statement and assumes its proof.

## How to verify

Check the exponent and clock shifts in [Sections 1–3](_proof.md).
Then check the mixed difference signs, including two adjacent cells
in Section 4, and the extra factor $p$ in Section 5. Run the
[finite tests](evidence/_index.md).

## Roadmap

The argument approximates the list with arbitrarily fine fixed
grids. Rates for the entire list would require quantitative
bounds through that approximation.
