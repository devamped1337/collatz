---
name: theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows
desc: |
  When the window exponent grows faster than the square
  root of the remaining height, the permanent class count
  has a deterministic leading term. With one vote per class
  the time position is uniform and independent of the label.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16150
statement: |
  Assume the rational Subspace Theorem at infinity, 2, 3.
  Use T(2x)=x, T(2x+1)=3x+2, binary logs, theta=log 3,
  gamma=1-theta/2, beta=gamma/theta. Let p_* in (1/2,1/theta)
  solve H_2(p_*)=theta p_* with binary entropy H_2.
  Set C=1/(1-theta p_*), z_-=-1/2, z_+=beta(C-1/gamma),
  w=z_+-z_-, c=2 sqrt(gamma/pi). Draw x uniformly among
  integers in [2^b,2^(b+1)). For positive integers b,L with
  limsup L/b<142/(95 C), B=b-L and f=L/sqrt(B) tending to
  infinity as b grows, take all integers y in [x,x+2^L).
  Join starts agreeing in site and cumulative odd count at
  some common date. Write h for the first date minimizing
  2^(t/16) T^t y, Lambda=T^h y, and t_F for the first hit
  of fixed finite F, missing on avoidance. Let W be the
  first site in F or in D={z:Lambda(z)=z}. The record is W
  and the date, site, count triples at h,t_F.
  The numbers of permanent classes, distinct (h,Lambda)
  and distinct records divided by f all tend to c w in
  probability. All but o_P(f) classes have a common record
  within each and a minimizing date unique to the class.
  Taking one vote per class, per distinct (h,Lambda) or
  per record with arbitrary representatives, the empirical
  law of (beta(h-b/gamma)/L,W) converges weakly in probability
  to uniform on [z_-,z_+] times the natural W law. The
  same holds substituting t_F for h on hits. Uniformly over
  the window, the first t with t-theta J_t>=L, J_t counting
  odd departures, is finite with high probability and differs
  from h-B/gamma by o_P(L). The maximum Lambda is at most
  f^a with high probability for every fixed a>1/eta, eta
  from landing_label_tail. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148, L16096, L16149]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/_proof|_proof]]: Cover every first contraction by dated comparison
paths and exhibit strict inverse paths at interior
dates. Trim the blocks in time to prevent counted
mergers between their retained classes.

[[theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence/_index|evidence/]]: Test first contractions and the inclusion in several
translated blocks. Count the actual classes, pairs and
records in small complete windows.

***

**The number of permanent classes in a growing window
is asymptotic in probability to a constant times the
window exponent divided by the square root of the
remaining log height.**

## Statement

Assume the rational Subspace Theorem at $\infty,2,3$.
Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
All logarithms are binary except $\ln$. Let $J_t(y)$
count odd departures before date $t$. Put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 \beta=\gamma/\theta,\qquad
 H_2(p)=-p\log p-(1-p)\log(1-p)
$$
with $0\log0=0$. For the unique $p_*$ in $(1/2,1/\theta)$
with $H_2(p_*)=\theta p_*$ put
$$
 \begin{aligned}
 C&=(1-\theta p_*)^{-1},&
 z_-&=-1/2,& z_+&=\beta(C-1/\gamma),\\
 c&=2\sqrt{\gamma/\pi},&
 w&=z_+-z_-=\beta(C-1).
 \end{aligned}
$$
Draw $x$ uniformly on the integers in $[2^b,2^{b+1})$
and use $\mathcal W=[x,x+2^L)\cap\mathbb Z$. Take
positive integers $b,L$ with
$$
       b\to\infty,\quad \limsup L/b<142/(95C),\quad
       B=b-L,\quad f=L/\sqrt B\to\infty .
$$

Two starts belong to the same permanent class if their
$(T^t y,J_t(y))$ agree at some common $t\ge0$. Let $h(y)$
be the earliest minimizer of $2^{t/16}T^t y$ over
integers $t\ge0$ and put $\Lambda(y)=T^{h(y)}y$.
For any fixed finite set $F$ of positive integers,
possibly empty, use the first time $t_F$ in $F$ or
a missing symbol. Let $W$ be the first site in
$F\cup D$, $D=\{y:\Lambda(y)=y\}$. The record of a
start consists of $W$ and both triples $(t,T^t y,J_t(y))$
at $t=h,t_F$, with a missing triple on avoidance.
Visits include time zero. Write $\mu$ for the limiting
law of $W$ on uniform positive starts through $X\to\infty$.

**(a) Class counts and labels.** Each of the following
counts divided by $f$ tends in probability to $cw$.

- The number of permanent classes.
- The number of distinct pairs $(h,\Lambda)$.
- The number of distinct records.

All but $o_{\Pr}(f)$ permanent classes have a common
record within each and a minimizing date unique to the
class. Take one arbitrary representative per class,
or per distinct pair, or per distinct record, giving
each chosen representative one vote. In each case the
empirical probability law of
$$
                    (q_y,W(y)),\qquad
         q_y=\beta\,\frac{h(y)-b/\gamma}{L}                      \tag{1}
$$
converges weakly in probability to uniform measure on
$[z_-,z_+]$ times $\mu$, using discrete labels. One can
substitute $t_F$ for $h$ on hits. In particular the
label can report the minimizing site, the first site
of $F$ with a miss symbol, or the first site with the
meeting component on a miss. A component groups starts
whose orbits intersect at possibly different times.

**(b) Uniform dates and sites.** With probability tending
to one all first contractions
$\tau(y)=\min\{t:t-\theta J_t(y)\ge L\}$ are finite.
Moreover
$$
 \max_{y\in\mathcal W}|h(y)-\tau(y)-B/\gamma|=o_{\Pr}(L),
 \qquad
 \Pr\!\left(\max_{y\in\mathcal W}\Lambda(y)>f^a\right)\to0        \tag{2}
$$
for every fixed $a>1/\eta$, with $\eta$ the positive
exponent of `landing_label_tail` in the paper. Set the
maximum of date errors to infinity if any contraction
is missing.

## What it says

A label occurring with positive natural probability
occurs on a positive fraction of the permanent classes
if it can be read from $W$. This includes any fixed
function $g$ with $g(Ty)=g(y)$ off a finite set, by
including that set in $F$. The class counts use one
vote regardless of how many starts reach each class.

## What it does not give

There is no estimate here of the expected count on
exceptional windows. Equal minimizing dates can fail
to identify classes on a small part of the sample.
The limiting law supplies no rate for first visits
to a finite set along every path.

## What was on file and what is new

L14552 bounds survival of several classes, L15498
studies matching and exceptional fractions, and L16096
gives entropy rates and deviations at prescribed dates.
Here the number of permanent classes grows, the
normalization is linear in $f$ and the limit includes
one mark per class. This comparison is within the corpus.

## Standing

A GPT-6 card author derived this result from the working
arguments on many blocks of comparison paths. The
proof obtains the needed Brownian averaging by truncation
on unit intervals. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/_index|L16096(c)]]
bounds the latest contraction.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies strict inverse paths at a constant profile.
[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_index|L16149]]
gives the marked block limit, natural label law,
second moments and two tails. The common input is
the rational Subspace Theorem at $\infty,2,3$ with
fixed forms in each fixed dimension at least two, via
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier, p. 741]]
for L16096(c) and
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
for the block limit. The library checked the statements.
Their proofs are assumed.

## How to verify

Read the [proof](_proof.md). In particular check that a
witness need not have first contracted on its date, and
that two blocks can represent the same permanent class.
Run the [finite checks](evidence/_index.md).

## Roadmap

The counts and empirical laws are proved under the
specified inputs. Independence of the actual blocks
is unnecessary.
