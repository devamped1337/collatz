---
name: theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence
desc: |
  Two coefficients of a visit polynomial distinguish other
  cycles from escape. Marking tilted minima gives a determinant
  test for all starts. Its eventual sign would give a power
  bound on delays. The sign fails after one change of the map.
tags: []
sources: []
id: L16021
statement: |
  Use positive shortcut T, or F replacing 3x+1 by 3x+35
  only at x=1201. Let U be odd return, x_i=U^i x, tau
  the first odd date at one, infinite on misses, and use
  the heads and weights w_v of L16020 for 1/16<=a<=53/256.
  Let b,b_c,b_e sum w_v on hits, other cycles including
  transients, and escape. Their sum is kappa=ln(4/3)/2,
  each weight positive iff its type occurs.
  For integers n,r>=1 put G_(n,r)(p) equal to the coefficient
  of z^(r-1) in the sum over odd x through 2^(12n) of
  p(x_n)/x times the product of 1-p(x_i)+z p(x_i) for i<n.
  For 0<=p(y)<=min(1/2,C/y) the row by x_n differs in
  sum norm by O_C(r^(-1/2)+(5/64)^n) from the w-weighted
  law of the site of independent mark r by date n, with
  probability p per visit. At p(y)=1/(3y+1) ranks ceil(n/6)
  and ceil(sqrt(n)) tend to b and b+b_c. For r>=n/8 the
  coefficient is E sum_(tau(v)<=n+1-S_r) w_v + O(n^(-1/2))
  with S_r the number of independent trials of success
  probability 1/4 through success r.
  Instead put p=1/2 at one, 1/8 at other heads, zero
  elsewhere. Write H=G(p), and D for the sum of 1/x
  when stamp 8r occurs at n, issuing 8p stamps per visit.
  Both equal kappa+O_P(n^(-P)) for every P>0 uniformly
  at 1<=r<=n/512 and tend to b for r/n tending to any
  s in (1/8,1/2). In the low range both endpoint rows
  differ in sum norm by O_P(n^(-P)) from the w-weighted
  law of the site of mark r or stamp 8r, uniformly in a.
  At j=floor(n/512), k=floor(n/5) and
  r=j+k or j+2k the sum over n>=512 of abs(H-D)/sqrt(n)
  is finite. The same weighted sum is finite for the
  difference of the determinants, defined for X=H,D by M_n(X)=
  X_(n,j) X_(n,j+2k)-X_(n,j+k)^2. Its limit b(kappa-b)
  is zero iff all positive starts hit one. With b_T,b_F
  distinguished, 0<b_F<b_T. At a=1/16 on F using T heads,
  both triples tend to (kappa-b_T+b_F,b_F,b_F).
  For each map with its own heads, let P(t) sum 1/v over
  heads with tau(v)>t, beta=ln(2)/ln(763/251).
  For any lambda>0, (M_n(H))_+=O(n^(-lambda)) implies
  P(t)=O(t^(-min(lambda,beta)) ln(2+t)^[lambda=beta]),
  and P(t)=O(t^(-lambda)) implies abs(M_n(H))=O(n^(-lambda)).
  [map: positive shortcut T and its change at 1201]
status: proved
tier: 0
depends_on: [L16020]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_proof|_proof]]: Remove marks on the strict prefix by summing the variation
between adjacent mark numbers. For head marks, estimate the
delay tail at two different scales and iterate.

[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence/_index|evidence/]]: Count the changed cycle and its heads. Compare mark polynomials
with all subsets of dates and stamps with shifted first visits.

***

**Two mark numbers at one date separate other cycles
from escape. Marking visits to heads gives a sign test
for all positive starts.**

## Statement

On positive integers let $T(2x)=x$, $T(2x+1)=3x+2$.
Use either $T$ or the rule $F$ changing only the odd
numerator at $u=1201$ to $3u+35$. Let $U$ be the return
to the odds, $x_i=U^i x$, retaining the loop at one, and
$\tau(x)=\inf\{i\ge0:x_i=1\}$ with $\inf\varnothing=\infty$.

Fix $1/16\le a\le53/256$. Use the first minimizing
date of $2^{at}T^t x$, or the same minimum with $F$. A head is a site minimizing at
date zero. For odd starts the reciprocal mass cut at head
$v$ after $i$ odd departures is $A_i(v)$, of limit $w_v$
as in L16020. Write $b,b_c,b_e$ for the sums of $w_v$ over
heads reaching one, reaching any other cycle, and escaping,
respectively. Their sum is $\kappa=\ln(4/3)/2$. Each type
has positive weight exactly when it occurs.

### 1. A mark at the observation date

For integers $n,r\ge1$ and a table of probabilities $p$ set
$$
 G_{n,r}(p)=[z^{r-1}]
 \sum_{\substack{1\le x\le2^{12n}\\x\ {\rm odd}}}
 \frac{p(x_n)}x\prod_{i=0}^{n-1}(1-p(x_i)+zp(x_i)).
$$
Group by $x_n$ for the vector $\mathbf G_{n,r}(p)$.
On the odd path from $v$ mark visits independently, each
with the probability of its site. Let $T_r$ be the date of
mark $r$, infinite if absent. Uniformly for
$0\le p(y)\le\min(1/2,C/y)$, allowing different tables
for different $n,r$,
$$
 \left\|\mathbf G_{n,r}(p)-
 \sum_v w_v\Pr_v(T_r\le n,\ U^{T_r}v\in\cdot)\right\|_1
 \ll_C r^{-1/2}+(5/64)^n.                                    \tag{1}
$$
The norm sums absolute masses. At $p(y)=1/(3y+1)$,
$$
 G_{n,\lceil n/6\rceil}(p)\to b,\qquad
 G_{n,\lceil\sqrt n\rceil}(p)\to b+b_c.                       \tag{2}
$$
Let $W(j)=\sum_{\tau(v)\le j}w_v$ and let $S_r$ count the
independent trials through success $r$ at probability
$1/4$. For the same table, uniformly at $r\ge n/8$,
$$
 G_{n,r}(p)=\mathbb E W(n+1-S_r)+O(n^{-1/2}).                 \tag{3}
$$

### 2. Marks and stamps at heads

Now take $p(1)=1/2$, $p(y)=1/8$ at other heads and zero
elsewhere. Write $H_{n,r}=G_{n,r}(p)$. Alternatively issue
$c(y)=8p(y)$ stamps on each visit. With
$N_n(x)=\sum_{i<n}c(x_i)$ count stamp $8r$ by
$$
 D_{n,r}=[z^{8r-1}]
 \sum_{\substack{1\le x\le2^{12n}\\x\ {\rm odd}}}
 \frac{z^{N_n(x)}}x\sum_{\ell=0}^{c(x_n)-1}z^\ell .
$$
For $X=H,D$ and every $P>0$,
$$
 \begin{aligned}
 X_{n,r}&=\kappa+O_P(n^{-P}) &&(1\le r\le n/512),\\
 X_{n,r}&\to b &&(r/n\to s,\quad 1/8<s<1/2).
 \end{aligned}                                                \tag{4}
$$
In the first line this also holds by endpoint. Place
each summand at $x_n$ and replace $\kappa$ by the sum
against $w_v$ of the law from $v$ of the site at mark
$r$ for $H$ or stamp $8r$ for $D$. The error in sum norm
is $O_P(n^{-P})$, uniformly in $a$.

Put $j=\lfloor n/512\rfloor$, $k=\lfloor n/5\rfloor$
for $n\ge512$. For $r=j+k$ and for $r=j+2k$,
$$
 \sum_{n\ge512}\frac{|H_{n,r}-D_{n,r}|}{\sqrt n}<\infty.
                                                                    \tag{5}
$$
The same sum is finite for the difference of the determinants
$$
 M_n(X)=X_{n,j}X_{n,j+2k}-X_{n,j+k}^2
       \longrightarrow b(\kappa-b).                          \tag{6}
$$
Thus $\liminf_n M_n(X)\le0$ is equivalent to convergence
of every positive start to the cycle through one. Distinguish
$b_T,b_F$ for the two maps. Then $0<b_F<b_T$.
At $a=1/16$ on $F$ with the original $T$ table, the three entries for either row
instead tend to $(\kappa-b_T+b_F,b_F,b_F)$.

### 3. What an eventual sign would imply

Use the map's own table. For real $t\ge1$ put
$$
 P(t)=\sum_{v\ {\rm head},\ \tau(v)>t}\frac1v,\qquad
 \beta=\frac{\ln2}{\ln(763/251)}.
$$
For every $\lambda>0$,
$$
 \begin{aligned}
 (M_n(H))_+\ll n^{-\lambda}
 &\ \Longrightarrow\
 P(t)\ll t^{-\min(\lambda,\beta)}
             (\ln(2+t))^{[\lambda=\beta]},\\
 P(t)\ll t^{-\lambda}
 &\ \Longrightarrow\ |M_n(H)|\ll n^{-\lambda}.
 \end{aligned}                                                \tag{7}
$$
In particular eventual nonpositivity implies
$P(t)\ll t^{-\beta}$. These implications concern the
random marks.

## What it says

One coefficient in (2) reads the mass at one. The difference
of the two limits gives the mass reaching other cycles.
The remaining mass measures escape. The determinant test
uses three interior coefficients of a second polynomial.
It admits a version using only integer counts of stamps.

## What it does not give

These comparisons do not give $b_T=\kappa$. The bound
(1) compares with a finite-time probability. The argument
gives no rate for (2). For the modified rule (4) and log-concavity
of each individual path polynomial hold, yet (6) has a
strictly positive limit.

## Comparison

[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
separates cycles and escape using differences of reciprocal
endpoint rows on two disjoint intervals. Here (2) uses a
single observation date, a mark at that date, and two
degrees. Equation (7) concerns an eventual upper bound on
a determinant of the head polynomial.

## Standing

Proved, tier 0. The card author (GPT-6) read the working
arguments on marking visits and on deterministic mark dates
and derived the comparisons here, including the delay
iteration and the calculation for the changed rule. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
supplies the reciprocal estimates at first minima, positivity
on heads prime to three, and first visits to head targets
for both rules. Its exponential moment for the gap to the
next head is used in (7). This input is tier 0.

## How to verify

In the [proof](_proof.md) check deletion of marks before
the minimum in sum norm, the first-visit difference at
$1201$, and the smaller argument of the tail in the
iteration. The
[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence/_index|finite checks]]
include the altered cycle and the stamp formula.

## Roadmap

The remaining comparison for $T$ is to bound the lower
limit in (6) from above by zero. Any argument using only
(4) and log-concavity on each path also applies to $F$
and cannot supply that bound.
