---
name: theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof
desc: |
  An unsynchronized neighbor bounds the cost of a cover.
  A block of bounded residuals covers a point many times.
  Two adjacent rows give separated points of the support.
tags: []
sources: []
created: 2026-12-25T19:39:25Z
updated: 2026-12-25T19:39:25Z
---

# theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|the statement]]. This proof uses
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]], [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]], and the estimates from [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|the first-visit proof]].
The argument is also given in
`paper/parts/p04_backward_tree/arrival_profiles.tex`,
under “How much of an interval lies near a terminal mark?”

## The inputs at first visits

Write $P(y)$ for the set of visitors to $y$. The results labeled
`first_arrivals_uniform_size`, `first_visit_series`, and `first_visit_minima` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
give the following facts. The marks are in $[D_*,1]$ with
$D_*>0$ absolute. The empirical measures converge on intervals
uniformly over intervals and targets, and
$\mu_y(I)\ll |I|^\eta$ for some absolute $\eta>0$. The part
coming from paths missing $[1,R]$ up to and including the first
visit has upper limiting mass $O(R^{-\eta})$, reducing $\eta$
if necessary. Indeed all cut sites exceed $R$ and each costs
$O(1/z)$ at cut site $z$. Starts already on the target cycle
cost zero in the limit for each fixed target. By `arrival_support` (a)
in the arrival profiles section, at $3\nmid y$ every visitor
$z\ge y$ prime to three gives a mark in the support.

## Counting a cover

Put $a(z)=D(z)/z$ and fix an absolute $L\ge1$. In each group
of odd $z\le Q$ with the same positive number $p$ of odd
departures to the first visit, form the union $U_p$ of
$[D(z)-La(z),D(z)]$. We show that uniformly in $I,y$,

$$
 \sum_p |U_p\cap I|\ll L\sqrt{\ln Q}\,(\mu_y(I)+o(1)).
 \tag{1}
$$

Adapt [[../library/burda_2026_collatz_error_spectrum/lemma_4|Burda's Lemma 4]].
For a covered point take a witness of least duration in its group.
On $2^h\le z<2^{h+1}$ set $k=\lfloor\alpha h\rfloor$ with a
small fixed $\alpha>0$. At most $O(2^k)$ sites have $z$ or $z+1$
visiting $y$ by time $k$, since there are at most two inverse
choices at each step. Elsewhere agreement of the state and odd
count by that time gives the same first visit time and odd count.
For $j=v_2(z+1)$ the odd start $(z+1)/2^j\le z$ then gives

$$
 [D(z)+(1-2^jL)a(z),D(z)+a(z)]\supseteq [D(z)-La(z),D(z)].
$$

It has shorter duration, a contradiction. The failure of agreement
depends only on the class modulo $2^k$: each count is fixed and,
for equal counts, the final displacement is fixed. By
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] with $d=0$, $I=1$ these classes have fraction
$O(h^{-1/2})$.

In any class with $i$ odd steps the first $k$ steps map the starts
to one class modulo $q=3^i$ in an interval of $N=q2^{h-k}$
integers beginning at $N+O(q)$. This follows by incrementing the
start by $2^k$ and using the affine formula. For
$l=\lfloor h/4\rfloor$, [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] compares the state after
$l$ further steps with the state from uniform sampling on that
interval, with $o(1)$ total variation error: $l\gg\ln N$ and
$q$ is a sufficiently small power of $N$ for small $\alpha$.
The fraction of visits during the discarded prefixes is
$O(2^{k+l}/2^{h-k})$ by the inverse count. Every site in either
prefix is at least $2^{h-k-l}$, so discarding it changes a mark
by $O(h2^{-h+k+l})$. Use the uniform first-visit estimate at
both ends of the full interval. It follows that the fraction of
the original class visiting $y$ with mark in $I$ is
$\mu_y(I)+o(1)$, uniformly. Widening by $L2^{-h}$ to count
intervals meeting $I$ has the same error order.

Each start contributes to only one group. The cost per octave
is thus

$$
 O(L2^{k-h})+O(Lh^{-1/2})(\mu_y(I)+o(1)).
$$

Include the last octave in full and sum, treating bounded $h$
by a constant. This proves (1).

## A positive fraction of the dates

Start a real recursion at $V=e^{bm}$ and apply $m$ independent
fair bits, taking $v\mapsto (3^ev+e)/2$ on bit $e$. For some
absolute $L\ge1$ and $b,c>0$, except with probability $O(e^{-cm})$,
at least $bm$ odd steps have input at most $L$.

Indeed let $N$ count these steps. For small $s>0$ the mean
ratio of $(1+v)^s$ after one step to its initial value tends to
$(1+3^s)/2^{1+s}<1$ as $v\to\infty$. For $v\le L$ penalize
an odd step by $e^{-1}$, giving mean ratio at most
$(1+e^{-1}(3/2)^s)/2<1$. Choose $L$ large so the common
bound is $\rho<1$. Then
$\mathbb E[e^{-N}(1+v_m)^s]\le\rho^m(1+V)^s$.
Take $b$ with $e^{b(1+s)}\rho<1$.

In octave $h$ use $m=\lfloor h/2\rfloor$. At most $O(2^he^{-c'h})$
visitors are bad, meaning their first visit takes fewer than $m$
steps or their first $m$ bits fail this test. This follows from
the inverse count and the bijection of low binary classes and
parity words, obtained by lifting one bit at a time.

## On a single path

Shift $I\cap(K_y)_\epsilon$ to the left by $3\epsilon$. At any
resulting $r$, choose a first-visit path $z_0,\ldots,z_n=y$
with $\epsilon<D(z_0)-r<5\epsilon$. Here $r>0$ for small
$\epsilon$. Put $u_i=(D(z_i)-r)/a(z_i)$ and $g(u)=\ln(1+1/(3u))$.
By cancellation of the common suffix, as in
[[../library/burda_2026_collatz_error_spectrum/lemma_4|Burda (3.2)]], we have

$$
 u_{i+1}=(3^{e_i}u_i+e_i)/2,\qquad
 \ln\frac{D(z_{i+1})-r}{D(z_i)-r}=e_i g(u_i),
 \quad e_i=z_i\bmod2 .
$$

The full sum is at most $H$. Discard $[1-\sqrt\epsilon,1]$ and
$[D(z)-\sqrt\epsilon,D(z)]$ at visitors $z\le\epsilon^{-1/4}$,
of total length $O(\epsilon^{1/4})$. Until $D(z_i)-r$ first
crosses $\sqrt\epsilon$, the contributing sites are larger
and the sum through the crossing is at least $H/2-\ln5$.

The contribution of bad sites up to that crossing is bounded
by summing over all bad visitors above the cutoff, since a first
visit has no repetition. The integral of each term is

$$
 a(z)\int_0^z g(u)\,du\ll(1+\ln z)/z.
$$

Summing the exponential bound over octaves gives $O(e^{-c''H})$.
Discard the points where this majorant exceeds one.

For a good input $u_i>V$ choose one of the successful dates $j$
in its block. The affine map to that date has nonnegative
intercept and sends $V$ to a value at most $L$. Hence
$u_j\le Lu_i/V$ and

$$
 g(u_i)/g(u_j)\le (3u_j+1)/(3u_i)\le(L+1)/V .
$$

In octave $h$ any date serves at most $m$ inputs. Charging to
the original sum on the whole path, the contribution of these
large inputs before the crossing is bounded by
$(L+1)H\sum_{h\ge H/(4\ln2)-1}me^{-bm}=o(1)$.

Some good site before the crossing therefore has $u_i\le V$.
By monotonicity its block gives $\gg H$ odd departures with
$u_j\le L$. Since $\epsilon<a(z_j)u_j$, all have
$z_j\le L/\epsilon$. Their remaining odd counts are distinct.
Apply (1) to $I-3\epsilon$ with $Q=L/\epsilon$ and divide by
this multiplicity. The interval estimate absorbs the translation.

## The lower estimate and uniformity

First fix a target prime to three. Choose $q$ least with
$\ell=(3/4)^q/y\le\epsilon$. By `first_arrivals_uniform_row`
in the first-visit source, with test $u\mathbf1_J(u)$, the
number of visits with $(t,j)=(2q,q)$ and mark in $J$ is

$$
 \frac{1}{\ell\sqrt{\pi q}}
 \left(\kappa\int_J u\,d\mu_y(u)+o(1)\right),
 \qquad \kappa=\tfrac12\ln(4/3).
$$

Indeed $D(x)=\ell x$ cancels the reciprocal weight in that row.
For even starts the first halving gives row $(2q-1,q)$ with
twice the mark spacing, hence half the main term. All starts
and their halves here exceed $y$ for large $q$. The errors are
uniform in $J$. Odd starts have mark spacing at least $2\ell$.
The marks of their next sites increase by $\ell/3$ and are in
the support since the sites are prime to three and exceed $y$.
Trim $2\epsilon$ at each end of $I$ to get $J$. Intervals of
radius $\ell$ around the new marks lie in $I$ and have disjoint
interiors. Use $D_*\le u$ and $H/q\to\ln(4/3)$ to get the lower
bound with an absolute constant for each fixed target. For a
multiple of three the limiting mass is zero.

For fixed $R$, targets unreached from $[1,R]$ have total mass
$O(R^{-\eta})$ by the cut estimate. Only finitely many periodic
targets are reached from $[1,R]$. For any other reached target $y$, let
$w$ be the earliest common site on the path of the least member
of $P(y)\cap[1,R]$ reached by all its members. There are only
finitely many such $w$ for fixed $R$, since each is determined
by a subset. Every visitor to $w$ first reaches $y$ via $w$,
as $y$ is nonperiodic. All paths meeting $[1,R]$ by the first
visit are among them. With $\lambda=D(w)\ge D_*$,

$$
 \lambda K'_w\subseteq K'_y,\qquad
 0\le\mu_y(I)-\mu_w(I/\lambda)\ll R^{-\eta}.
$$

Apply the fixed-target bound at $w$ with radius $\epsilon$
and scale the resulting set by $\lambda\le1$. Let
$\epsilon\downarrow0$ at fixed $R$ and then let $R\to\infty$.
