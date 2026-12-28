---
name: theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier
desc: |
  Four checkable hypotheses at the fixed point of an expanding branch
  and an integer coordinate a at the base q make every inverse word
  legal at the anchor non-contracting. Then, if n>=a starts with j
  steps of that branch, no smaller integer reaches T^j(n) within
  s*j+ord_q(n-a) divisions, and every finite catalogue of fixed word
  pairs misses a residue class. For 3x+1 this holds at a=0,1,3. It
  holds as well for 3x-1 and 5x+1 and gives nothing toward L526, L527
  or L528.
tags: []
sources: []
id: L15211
statement: |
  Let p,q>=2 be coprime integers. A native system T has finitely
  many branches r, each with integers s_r,b_r>=0, c_r and a class
  r mod p^(b_r); every integer lies in exactly one class, p^(b_r)
  divides q^(s_r)r+c_r, and T(x)=f_r(x)=(q^(s_r)x+c_r)/p^(b_r) on
  the class of r. The letter of r is g_r(y)=(p^(b_r)y-c_r)/q^(s_r).
  A finite word u of letters, applied left to right, is legal at a
  rational y if every value it meets, y and the endpoint included,
  has reduced denominator prime to q; sigma(u) is the sum of the
  s_r of its letters. For an integer x, ord_q(x) is the largest k
  with q^k | x, infinite at 0. Fix a branch * with residue r*,
  b*>=1 and lambda=q^(s*)/p^(b*)>1, put D=q^(s*)-p^(b*) and
  rho=-c*/D, the fixed point of f*, and call an integer n on the
  j-cylinder if p^(b* j) divides Dn+c*. Let a>rho be an integer and
  assume
  (F1) g_r(rho)<=rho for every r;
  (F2) g_r(y)>=g*(y) for every r and every real y>=f*(a);
  (F3) b_r>=b* for every r;
  (F4) for every r and integer y>=a, if g_r(y) is an integer then
  g_r(y)>=a.
  Then:
  (i) For j>=0 and every word u legal at f*^j(a), the map
  F=u o f*^j, F(x)=delta x+beta, has F(rho)<=rho and F(a)>=a.
  Hence delta>=1, F(x)>=x for all real x>=a, and F is the identity
  if delta=1.
  (ii) An integer n is on the j-cylinder exactly when its first j
  steps use *. Let n>=a be on it and e=ord_q(n-a). If an integer h
  has T^k(h)=T^j(n) for some k>=0 and its first k steps have sum of
  s_r at most s* j+e, then h>=n. Nothing bounds k or the steps with
  s_r=0.
  (iii) For J,R>=0 the integers n on the J-cylinder with q^R | n-a
  form one class modulo p^(b* J)q^R. No n>=a in it has a j<=J and an
  integer h<n reaching T^j(n) by steps with sum of s_r at most R. So
  no finite catalogue of fixed pairs (forward word, inverse word),
  each paying a start at which its forward word is that start's own
  prefix and its inverse word has integer values ending below the
  start, pays every large integer.
  (iv) Mirror form. Let instead a<rho be an integer and assume (F3)
  and
  (F1') g_r(rho)>=rho for every r;
  (F2') g_r(y)<=g*(y) for every r and every real y<=f*(a);
  (F4') for every r and integer y<=a, if g_r(y) is an integer then
  g_r(y)<=a.
  Then (i) holds with F(rho)>=rho and F(a)<=a, so delta>=1, F(x)>=x
  for x>=rho and F is the identity if delta=1; and (ii), (iii) hold
  for integers n>=rho in place of n>=a.
  (v) For odd m>=3 and odd d let T_(m,d)(x)=x/2 for even x and
  (mx+d)/2 for odd x (p=2, q=m, * the odd branch, rho=-d/(m-2)).
  For d>0, (F1)-(F4) hold at a=0 if d<m, at a=1 if d<=m, and at a=3
  if m=3, d=1. For the shortcut map T=T_(3,1) and a in {0,1,3}: if
  n>=a is an integer with n=-1 mod 2^j, every integer h reaching
  T^j(n) with at most j+ord_3(n-a) odd steps, and any number of
  even steps, has h>=n. For 5x+1 (m=5, d=1) the same holds at a in
  {0,1}, with 2^j | 3n+1 in place of n=-1 mod 2^j and ord_5(n-a)
  in place of ord_3(n-a).
  For 3x-1, T_(3,-1), the mirror form holds at rho=1 and a in
  {0,-1,-3}: for integers n>=1 with n=1 mod 2^j, every integer h
  reaching T^j(n) with at most j+ord_3(n-a) odd steps has h>=n.
  (vi) For S(x)=(3x+1)/2 on odd x, 3x/4 on x=0 mod 4 and (x-2)/4 on
  x=2 mod 4, with * the odd branch and rho=-1, (F1)-(F4) hold at a
  in {0,1,3}: for integers n>=a with n=-1 mod 2^j, every integer h
  reaching S^j(n) using at most j+ord_3(n-a) steps of the first two
  kinds has h>=n.
  (vii) For p>=2 let T_[p] send x to ((p+1)x+1)/p for x=-1 mod p and
  to floor(x/p) otherwise (q=p+1, rho=-1, T_[2]=T). (F1)-(F4) hold at
  a=kp+i for all 0<=k<=i<=p-1.
  (viii) None of (F1)-(F4) can be dropped. Over (2,3) with a=0:
  X1 = (x-80)/4 on 0 mod 4, *(3x+1)/2 on odd x, (x-2)/4 on 2 mod 4
  fails only (F1), and 79 reaches 81 with four odd steps (j=0, e=4);
  X2 = x/4 on 0 mod 4, *(3x+1)/2 on odd x, (9x+14)/4 on 2 mod 4
  fails only (F2), and 2 reaches T^2(3)=8 with two divisions
  (budget 3); X3 = (3x+4)/2 on even x, *(9x+11)/4 on 1 mod 4,
  (x-3)/4 on 3 mod 4 fails only (F3), and 5 reaches T(9)=23 with
  three divisions (budget 4); X4 = T_(3,3) fails only (F4), and 1
  reaches 3 with one division (budget 1).
  [map: native systems over coprime p,q; shortcut T, 3x-1, 5x+1,
  T_(m,d), the section map S and T_[p]]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/_proof|_proof]]: Undo a legal word from the shadow of the anchor. Its values keep
only powers of p in their denominators, stay above the fixed
point by a factor of the slope until they are integers, and then
stay at least a. The price map is at most its argument at the
fixed point and at least it at a, so its slope is at least one.
A within-budget word from an actual start is legal at the shadow.

[[theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence/_index|evidence/]]: Decide the hypotheses exactly, walk the legal words at the anchors
and test every small start, with controls that must fail.

***

**At the fixed point of an expanding branch, paired with an integer
coordinate at the base $q$ that passes four checkable tests, no
inverse word contracts, so no smaller integer joins the orbit of the
start within its budget and no finite catalogue of fixed word pairs
covers the integers.**

## Statement

Let $p,q\ge2$ be coprime integers. A *native system* $T$ has finitely
many branches $r$, each with integers $s_r,b_r\ge0$, $c_r$ and a class
$r\bmod p^{b_r}$. Every integer lies in exactly one class,
$p^{b_r}\mid q^{s_r}r+c_r$, and
$$
 T(x)=f_r(x)=\frac{q^{s_r}x+c_r}{p^{b_r}}\quad\text{on the class of }r .
$$
The *letter* of $r$ is $g_r(y)=(p^{b_r}y-c_r)/q^{s_r}$. A finite word
$u$ of letters, applied left to right, is *legal* at a rational $y$ if
every value it meets, $y$ and the endpoint included, has reduced
denominator prime to $q$; $\sigma(u)$ is the sum of the $s_r$ of its
letters, its number of divisions by $q$. For an integer $x$,
$\operatorname{ord}_q(x)$ is the largest $k$ with $q^k\mid x$, and is
infinite at $0$.

Fix a branch $*$ with residue $r_*$, $b_*\ge1$ and
$\lambda=q^{s_*}/p^{b_*}>1$. Put $D=q^{s_*}-p^{b_*}$ and
$\rho=-c_*/D$, the fixed point of $f_*$. An integer $n$ is *on the
$j$-cylinder* if $p^{b_*j}\mid Dn+c_*$. Let $a>\rho$ be an integer and
assume

- **(F1)** $g_r(\rho)\le\rho$ for every $r$;
- **(F2)** $g_r(y)\ge g_*(y)$ for every $r$ and every real
  $y\ge f_*(a)$;
- **(F3)** $b_r\ge b_*$ for every $r$;
- **(F4)** for every $r$ and every integer $y\ge a$, if $g_r(y)$ is an
  integer then $g_r(y)\ge a$.

The fixed point $\rho$ lies in the class of $*$ without any
assumption: $Dr_*+c_*=(q^{s_*}r_*+c_*)-p^{b_*}r_*$ is divisible by
$p^{b_*}$ because the system is native.

Then the following hold.

**(i)** For $j\ge0$ and every word $u$ legal at $f_*^j(a)$, the map
$F=u\circ f_*^j$, $F(x)=\delta x+\beta$, has $F(\rho)\le\rho$ and
$F(a)\ge a$. Hence $\delta\ge1$, $F(x)\ge x$ for all real $x\ge a$,
and $F$ is the identity if $\delta=1$.

**(ii)** An integer $n$ is on the $j$-cylinder exactly when its first
$j$ steps use $*$. Let $n\ge a$ be on it and
$e=\operatorname{ord}_q(n-a)$. If an integer $h$ has $T^k(h)=T^j(n)$
for some $k\ge0$ and its first $k$ steps have sum of $s_r$ at most
$s_*j+e$, then $h\ge n$. Nothing bounds $k$ or the steps with $s_r=0$.

**(iii)** For $J,R\ge0$ the integers $n$ on the $J$-cylinder with
$q^R\mid n-a$ form one class modulo $p^{b_*J}q^R$. No $n\ge a$ in it
has a $j\le J$ and an integer $h<n$ that reaches $T^j(n)$ by steps
with sum of $s_r$ at most $R$. A pair (forward word $w$, inverse word
$u$) pays a start $n$ when $w$ is the word of the first $|w|$ steps of
$n$ and $u$ has integer values from $T^{|w|}(n)$ ending below $n$. So
no finite catalogue of such fixed pairs pays every large integer: it
misses all $n\ge a$ of the class with $J$ its longest forward word and
$R$ its largest $\sigma(u)$.

**(iv) Mirror form.** Let instead $a<\rho$ be an integer and assume
(F3) and

- **(F1')** $g_r(\rho)\ge\rho$ for every $r$;
- **(F2')** $g_r(y)\le g_*(y)$ for every $r$ and every real
  $y\le f_*(a)$;
- **(F4')** for every $r$ and every integer $y\le a$, if $g_r(y)$ is
  an integer then $g_r(y)\le a$.

Then (i) holds with $F(\rho)\ge\rho$ and $F(a)\le a$, so
$\delta\ge1$, $F(x)\ge x$ for $x\ge\rho$, and $F$ is the identity if
$\delta=1$. Clauses (ii) and (iii) hold for integers $n\ge\rho$ in
place of $n\ge a$.

**(v)** For odd $m\ge3$ and odd $d$ let $T_{(m,d)}(x)=x/2$ for even
$x$ and $(mx+d)/2$ for odd $x$, with $p=2$, $q=m$, $*$ the odd branch
and $\rho=-d/(m-2)$. For $d>0$ the hypotheses hold at $a=0$ if $d<m$,
at $a=1$ if $d\le m$, and at $a=3$ if $m=3$ and $d=1$.

- For the shortcut map $T=T_{(3,1)}$ and $a\in\{0,1,3\}$: if $n\ge a$
  is an integer with $n\equiv-1\pmod{2^j}$, every integer $h$ that
  reaches $T^j(n)$ with at most $j+\operatorname{ord}_3(n-a)$ odd
  steps, and any number of even steps, has $h\ge n$.
- For $5x+1$ ($m=5$, $d=1$, $\rho=-1/3$) the same holds at
  $a\in\{0,1\}$, with $2^j\mid3n+1$ in place of $n\equiv-1\pmod{2^j}$
  and $\operatorname{ord}_5(n-a)$ in place of
  $\operatorname{ord}_3(n-a)$.
- For $3x-1$, $T_{(3,-1)}$, the mirror form holds at $\rho=1$ and
  $a\in\{0,-1,-3\}$: for integers $n\ge1$ with $n\equiv1\pmod{2^j}$,
  every integer $h$ that reaches $T^j(n)$ with at most
  $j+\operatorname{ord}_3(n-a)$ odd steps has $h\ge n$.

**(vi)** Let $S(x)=(3x+1)/2$ on odd $x$, $3x/4$ on $x\equiv0\pmod4$
and $(x-2)/4$ on $x\equiv2\pmod4$, with $*$ the odd branch and
$\rho=-1$. The hypotheses hold at $a\in\{0,1,3\}$: for integers
$n\ge a$ with $n\equiv-1\pmod{2^j}$, every integer $h$ reaching
$S^j(n)$ with at most $j+\operatorname{ord}_3(n-a)$ steps of the first
two kinds has $h\ge n$.

**(vii)** For $p\ge2$ let $T_{[p]}(x)=((p+1)x+1)/p$ for
$x\equiv-1\pmod p$ and $\lfloor x/p\rfloor$ otherwise, so $q=p+1$,
$\rho=-1$ and $T_{[2]}=T$. The hypotheses hold at $a=kp+i$ for all
$0\le k\le i\le p-1$.

**(viii)** None of (F1) to (F4) can be dropped. Each system below is
over $(2,3)$, the starred branch is $*$, $a=0$, and it satisfies every
hypothesis but one:

| System | Fails | Witness against (ii) |
| --- | --- | --- |
| $X_1$: $(x-80)/4$ on $0\bmod4$, $*(3x+1)/2$ on odd $x$, $(x-2)/4$ on $2\bmod4$ | (F1) | $79\to119\to179\to269\to404\to81$: four divisions, budget $0+4$ |
| $X_2$: $x/4$ on $0\bmod4$, $*(3x+1)/2$ on odd $x$, $(9x+14)/4$ on $2\bmod4$ | (F2) | $2\to8=T^2(3)$: two divisions, budget $2+1$ |
| $X_3$: $(3x+4)/2$ on even $x$, $*(9x+11)/4$ on $1\bmod4$, $(x-3)/4$ on $3\bmod4$ | (F3) | $5\to14\to23=T(9)$: three divisions, budget $2+2$ |
| $X_4=T_{(3,3)}$ | (F4) | $1\to3$: one division, budget $0+1$ |

## What it says

Clause (i) is a statement about rational shadows only. Clause (ii)
reads it at actual integers. The number $s_*j+\operatorname{ord}_q(n-a)$
is the *budget* of the anchor $(\rho,a)$ at the start $n$: an integer
below $n$ that joins the orbit of $n$ after $j$ steps of the expanding
branch must divide by $q$ more often than that. The length of the
incoming path and its steps without division are free.

For $3x+1$ the three anchors give three budgets at one start. At
$n=111$, with $111\equiv-1\pmod{16}$ and
$111\to167\to251\to377\to566$, one has
$\operatorname{ord}_3(111)=1$, $\operatorname{ord}_3(110)=0$ and
$\operatorname{ord}_3(108)=3$. So the anchor $a=3$ gives the budget
$4+3=7$ at $T^4(111)=566$, where $a=0$ gives $5$ and $a=1$ gives $4$.
More generally, on $n\equiv3\pmod{3^k}$ with $k\ge2$ one has
$\operatorname{ord}_3(n)=1$, while the anchor $a=3$ gives at least
$j+k$.

Clause (iii) turns this into the barrier: a finite list of fixed
forward words and inverse words has a longest forward word $J$ and a
largest number $R$ of divisions, and the Chinese remainder theorem
gives one residue class of starts that none of them pays. Clause (viii)
shows that the hypotheses are not decoration, and clause (vii) shows
that the theorem reaches beyond the $3x+1$ family: it gives $T_{[p]}$
the $p(p+1)/2$ anchors $kp+i$ with $0\le k\le i\le p-1$.

## What it does not give

It proves nothing toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
or [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]],
and it obstructs none of them. The same barrier holds for $3x-1$,
which has the positive cycles through $5$ and through $17$, and for
$5x+1$, which has the positive cycles through $13$ and through $17$;
so it cannot separate a map with nontrivial cycles from one without
them. It concerns finite paths into one start and says nothing about
an infinite orbit.

At a start $n\ne a$ the budget is finite, at most
$s_*j+\log_q|n-a|$, and over it the claim says nothing. At $n=a$ it is
infinite: if $a$ is on the $j$-cylinder, no smaller integer reaches
$T^j(a)$ at all. The budget is sharp at $a=0$, $e=0$ for $3x+1$: for
every integer $n\ge0$ with $n\equiv-1\pmod{2^j}$ and
$n\equiv2\pmod3$, the integer $h=(2n-1)/3<n$ reaches $T^j(n)$ with
$j+1$ odd steps.

It rules out only finite lists of fixed word pairs. It does not rule
out families whose words grow with the start, parameterised or
recursive certificates, or a path that exceeds the budget.

For $T_{(m,d)}$ with $d>0$ the hypotheses hold at no integer $a\ge0$
outside the list of clause (v), by Section 6 of the
[proof](_proof.md). So for $3x+1$ they hold at $0,1,3$ only, and for
$d>m$ at no $a\ge0$. Clause (v) treats no $d<0$ other than $d=-1$,
$m=3$. For $3x+1$ some of the other integers $a$ are settled in other
ways. At $a\equiv2\pmod3$ the odd letter $g_O(y)=(2y-1)/3$ is
legal with slope $2/3$, and at $a\equiv4\pmod9$ the word
$a\to2a\to(4a-1)/3\to(8a-5)/9$ is legal with slope $8/9$. At $a=7$
no legal word contracts, by
[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|L6039 at the ternary coordinate 7]],
although (F4) fails there: the odd letter takes $8$ to $5$. That is a
bound on the slope, and the budget of clause (ii) is not claimed at
$a=7$. Whether the remaining $a$ give anchors with no contracting word
is not decided here.

Clause (viii) shows that none of (F1) to (F4) can be deleted. It does
not show that they are necessary at a given anchor, and for clause (ii)
at $j=0$ they are not.
[[theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/_index|L5856 proves that bound for S at a=7]],
where (F4) fails for the same reason.

Anchors over cycles longer than a fixed point, such as $-5$ and $-17$
for $3x+1$, are outside the theorem; they need the separate arguments
of
[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483, a cycle potential at the anchors (-5,0) and (-5,3)]],
[[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_index|L8233, a phase inequality at -17]]
and
[[theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_index|L8239, a finite phase certificate]].
At $-5$ three more texts have the slope bound:
[[theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum/_index|L8397 at the ternary coordinate 0]],
L6039 at the coordinates $3$ and $7$, since the word along that cycle
repeats two odd steps and one even step, and, as a report without a
tier,
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/mixed_start_rays|the page on two formal rays at the ternary coordinate 93]],
which also treats the coordinate $63$ over $-11/3$, a point that enters
that cycle after one step.

## What was on file and what is new

Several special cases are on file, all at tier 0, and the proof scheme
is theirs: an affine coefficient, a lower bound by the expanding
branch while denominators clear, and closure above the anchor after.

- **$3x+1$ at $a=0$.**
  [[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|L8230 proves clause (v) at a=0 and the catalogue consequence]],
  for positive $h$, with the same budget $j+e$.
  [[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_index|L5251 has the starts 3^d at j=1, with the budget d+1]].
  [[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|L5484 gives the same budget q+ord_3(n) at the anchor 0 for forward words of a wider grammar that contains the all-odd words]].
  [[theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_index|L5153 bounds the paths into T^(r+1)(H) with at most r odd steps, for H=2^r v-1]],
  which is the budget without its valuation term, read one even step
  after the run.
- **$3x+1$ at $a=1$.**
  [[theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_index|L5159 proves the bound for i odd steps from t-1 with t=2 mod 3^D]],
  which is clause (v) at $a=1$ for the start $t-1$, and
  [[theory/models_computation/L12008_joint_initial_odd_obstruction/_index|L12008 proves it again with the table consequence for ternary units]].
  [[theory/g1_tower/L3914_unbounded_inverse_return_budget/_index|L3914 has the case of an empty forward word]],
  and so has
  [[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827 at beta=1, where the start alpha n+1 is 1 modulo the power of 3 dividing n]].
  Its partners $\alpha n+\beta$ with $\beta\ge2$ are compared with
  $n$, not with their own start.
  [[theory/g1_tower/L832_inverse_spine_localization/_index|L832 proves the anchors 0 and 1 for the accelerated map]];
  its proof also compares with $-1$, the fixed point itself, to control
  the carries along the run.
- **$3x+1$ at $a=3$ and $a=7$, the slope only.**
  [[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|L6039 proves at the fixed ternary coordinates 3 and 7 that no guarded inverse word has a larger clock than the forward word it follows]],
  for every prefix of a word made of blocks of at least two odd steps
  and one even step. The clock of a word is the slope of its forward
  map, and an all-odd word is such a prefix. So this is $\delta\ge1$
  in clause (i) at $a=3$, and the same bound at $a=7$. The argument is
  another one, a discrepancy induction and two finite lists of
  positive sources. It uses
  [[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|L6038, which has the bound at every ternary coordinate for inverse words with at most as many odd steps as the forward word, and equality only for the word that undoes it]].
  So a word legal at $a=3$ with $\delta=1$ gives the identity, and
  with Lemma 2 of the proof every fixed pair pays at most finitely many
  starts of the class of clause (iii) at $a=3$. Neither card states
  $F(3)\ge3$ or a bound that holds from $n=3$ on.
  [[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_index|L6024 proves for the all-odd forward words that a set of positive measure of ternary coordinates divisible by 3 has no contracting guarded word]];
  it names no integer in that set.
- **$S$ at $a=0$, $a=1$ and $a=7$.**
  [[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053 proves clause (vi) at a=0 with its horizon corollary]]
  and treats $3x-1$ by reflection.
  [[theory/models_computation/L5829_mixed_guard_cover_barrier/_index|L5829 proves at the point (-1,1) that every legal certificate has slope at least 1, with equality only for the identity]],
  which is clause (i) for $S$ at $a=1$. L5856, named above, has the
  case of an empty forward word at $a=7$, outside the hypotheses, and
  [[theory/models_computation/recursive_capture/L5864_packet_trit_lifting/_index|L5864 has the ternary coordinate 7 after the packets that start at q8^t-3]],
  whose forward words are not runs of the odd branch.
- **The transfer.** Lemma 2 of the proof is the comparison of
  [[theory/models_computation/L15007_three_adic_anchor_transfer/_index|L15007, which states it for p=2, q=3 and any forward word]],
  written here for any coprime $p,q$. That card also lists the cards
  that use the comparison at other anchors, each with its own argument
  there.

New here are the single theorem for native systems over any coprime
$p,q$ with the four hypotheses, its mirror form, the budget at $a=3$
for $3x+1$, the anchor $a=3$ for $S$, the anchors of $T_{(m,d)}$ for
$m\ge5$ and for $d>1$, the family $T_{[p]}$, and the four examples of
clause (viii). For $3x+1$ itself the new content is the inequality
$F(3)\ge3$, with a short proof from (F1) to (F4). It gives $h\ge n$ for
every $n\ge3$ with $n\equiv-1\pmod{2^j}$ within the budget
$j+\operatorname{ord}_3(n-3)$, where the slope bound of L6039 gives it
for each pair of words only from some $n$ on. That no finite catalogue
pays every large $n$ with $\operatorname{ord}_3(n)=1$ is already on
file. It follows from L6039 as above, because $n\equiv3\pmod9$ has
$\operatorname{ord}_3(n)=1$. It follows in the same way from L6024 with
L6038, at an unnamed ternary coordinate of valuation $1$, where L15007
gives the comparison because the coordinate need not be an integer.
Among the coordinates divisible by $3$, those of valuation $1$ have
measure $2/3$, and those with a contracting word have measure below
$626/12500$. L5483 proves it at the ternary point $3$ over the binary
coordinate $-5$ of a cycle of length three.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, the theory and research pages and the library cards
were searched for four groups of terms.

- Phrases on lists of words: finite catalogue, finite catalog, finite
  list of, finite table, fixed finite table, fixed-word, finite cover.
- Phrases on anchors and budgets: product-adic, mixed-adic,
  fixed-point anchor, strong anchor, native system, ternary reserve,
  inverse reserve, ternary start, odd budget, odd barrier, smaller
  ancestor, smaller inverse ancestor, integral inverse word.
- The anchors themselves: the strings `(-1,0)`, `(-1,1)`, `(-1,3)` and
  `(-1/3`, the valuations `v_3(n-3)` and `v3(n-3)`, and the congruence
  `n=3 mod 3^k`.
- Words for the same comparison at independent coordinates: ternary
  coordinate, guarded, relative clock, gain, tight, tightness,
  backbone, all-ones, shadow.

The ledger rows that name an inverse word, an ancestor or a
predecessor were also filtered for a bound on odd steps or divisions
together with a power of three, and for $5x+1$, $3x-1$ and $mx+d$. The
rows found by the last group were filtered for a statement on every
inverse or incoming word. No literature search was made beyond the
library's cards.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims, extended it to native systems over coprime $p,q$, and
wrote the proof out in full. A second reader checked the statement
and its instances by exact computation; that reading is not a review.
No review under `docs/verification.md` is filed.

**Dependency roles.** None. The proof is self-contained and uses only
the arithmetic of the branches. The cards named under "What was on
file" are special cases, parts of them, or the same comparison in one
base, not premises; all of them stand at tier 0, and this claim does
not confirm their arguments. The statement that no legal word
contracts at $a=7$ is L6039's and is no part of this claim. The cards
and proofs of L8230, L5053, L5159, L12008, L5829, L832, L3914, L5484,
L5864, L6024, L6038, L6039 and L15007 were read, and the proof of the
clause of L5251 compared above; of L5153, L5483, L5856, L827, L8233,
L8239 and L8397 the cards only.

## How to verify

Read the [proof](_proof.md). The points to check are Claim 2 of
Section 3, that (F3) clears the powers of $p$ in the denominators
after $j$ letters, Claim 3, that (F2) is used only while the value is
at least $f_*(a)$, and Lemma 2, that a division budget of
$s_*j+\operatorname{ord}_q(n-a)$ keeps the shadow legal. Then run the
[exact checks](evidence/_index.md) from the repository root:

```sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/relational_induction/L15211_fixed_point_anchor_barrier/evidence/main.py
```

## Roadmap

Nothing is open in the stated claim. Three questions lie next to it.

- Which integers $a\ge0$ other than $0,1,3$, and $7$, where
  [[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|L6039 proves it]],
  give an anchor $(-1,a)$ of $3x+1$ at which no legal word contracts.
  The classes $a\equiv2\pmod3$ and $a\equiv4\pmod9$ are excluded by the
  two words above. L6024 gives the property at a set of positive
  measure of ternary coordinates divisible by $3$, which decides no
  given integer.
- Whether every cycle of $3x+1$ through negative integers has a point
  $c$, as $-5$ is, such that the forward words along the cycle from
  $c$, taken with the ternary coordinate $0$, admit no contracting
  pair. At $-5$ this is the half of L5483 at coordinate $0$, which
  L8397 also gives. The half of L5483 at coordinate $3$, and L8233,
  would remain separate.
- For $T_{(m,d)}$ with $d>m$, which integers $a\ge0$ give an anchor
  $(\rho,a)$ at which no legal word contracts. The class
  $2a\equiv d\pmod m$ is excluded: there the odd letter is legal at
  $a$ with slope $2/m$.

The
[[research/models_computation/relational_induction/_index|relational induction sketch]]
already records, from L8230, that finite catalogues of fixed word pairs
cannot close its coverage gap. Its
[[research/models_computation/relational_induction/failures|page of failed inferences adds that a finite recursive proof with parameterized clocks need not be such a catalogue]].
This claim does not touch proofs of that kind.
