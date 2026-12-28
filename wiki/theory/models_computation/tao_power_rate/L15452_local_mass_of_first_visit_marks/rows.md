---
name: theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows
desc: |
  Compare two logarithmic starting points up to their
  respective stops. Retain the counts before a fair restart
  and the limiting mark on agreement.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/rows

***

This part of the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|proof of L15452]]
computes moments before taking the first-visit mixture. We use
the finite-place hypothesis of [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|the statement]].
Logs are binary unless written $\ln$.

## Stopping on the way to the minimum

For $n\ge1$ let $h$ be the first date minimizing $2^{i/16}T^in$
and $\Lambda=T^h n$. Put $\mathcal H=\{z:h(z)=0\}$. Fix any
finite set $F$ of positive integers, possibly empty. Stop at
the first visit to $\mathcal H\cup F$ and record the date $t$,
site $z$, and odd count $j=J_t(n)$. Since the earliest minimum
on every suffix through $h$ is the same,
$$
 0\le h-t=h(z)\le\max_{v\in F\cup\{1\}}h(v),\qquad h\le16\log n.
$$
These conventions and the mass estimates below use
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and `label_facts`, `landing_law`, and `landing_law_upper_bound`
in `paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

Write $D=n3^j2^{-t}/z$. These paths are simple. By the elementary
occupation bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]],
the sum of $1/u$ over sites $u>R$ of any simple path is
$O(R^{-\delta})$ for some absolute $\delta>0$, by summing over
octaves. Thus all marks lie in $[D_*,1]$ with $D_*>0$ absolute,
by multiplying $3u/(3u+1)$ at the odd departures. For a prefix
of length $l<h$ there is the sharper estimate
$$
 0\le\log\frac{2^l T^l n}{3^{J_l(n)}n}
 \ll \sum_{i<l}(T^i n)^{-1}\ll 2^{-(h-l)/16},                 \tag{1}
$$
since $T^i n>2^{(h-i)/16}\Lambda$ for $i<h$.

Choose integers $A,B,C,D_0$ with $AD_0-BC=1$. Set
$$
 L=A+B\theta>0,\qquad \rho=C+D_0\theta,\qquad
 \alpha=\rho/L,\qquad Q=Aj+Bt,\qquad a=\gamma^{3/2}/L .
$$
Since $A\rho=\theta+CL$ and $B\rho=-1+D_0L$, the angle on
the unit circle is
$$
 s(n)=\{\log(zD)/L\}=\{\log n/L+\alpha Q(n)\}.
$$
For bounded complex $f$ on the stopping sites, let $\lambda_f$
be the weak limit of $X^{-1}\sum_{n\le X} f(z(n))\delta_{s(n)}$.
Write $\lambda_z$ for the single-site measure and $p_z$ for its mass.

Here is existence, also for the corresponding real marks.
The first-visit laws used in
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]],
in particular `first_visit_series` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
give atomless limits at each fixed target. First stop on a
finite list. For a nonperiodic target $z$ exclude the visitors
to each other listed site that reaches $z$. Such a visit must
precede $z$. The excluded sets are nested or disjoint, so
subtract just the maximal ones, scaling each mark by that of
the remaining segment to $z$. For periodic $z$, discard starts
already on the cycle, of limiting mass zero. Split by the last
site off the cycle. These sites are finitely many, nonperiodic,
and their visitor sets are disjoint. The fixed final segment
either rules out the branch or gives its scale. Use the previous
subtraction before that segment. Finally truncate $\mathcal H$
at $R$. An earlier omitted stop forces $\Lambda>R$, of probability
$O(R^{-\delta})$ by the landing law, decreasing $\delta$ if
needed. The same bound truncates a sum over stopping sites.
This proves existence. The limiting mark at each stop is a
submeasure of the first-visit law to that site.

## Bounds at one height

Take uniform integers in a fixed interval of positive length
scaled by $2^H$, with endpoints comparable to $2^H$. We may
also use the floors of log-uniform points there. Upper bounds
transfer by domination and limits by endpoint subtraction
and partial summation. For $r>0$, with $c=(A/2+B)/\gamma$,
$$
 \begin{aligned}
 \mathbb E\left(|h-H/\gamma|^r+|Q-cH|^r\right)&\ll_r H^{r/2},\\
 \mathbb E\left[\mathbf1_{z(n)=z}
        (1+H^{-r/2}|Q-c(H-\log z)|^r)\right]&\ll_r 1/z.          \tag{2}
 \end{aligned}
$$
Constants here and below may depend on the fixed list, basis,
and interval. The $h$ estimate is `arrival_split_moments`
in `paper/parts/p01_one_random_start/arrival_time.tex`.
For the second bound, outside the fixed list the arrivals
to $z$ are strict, with $t=h$. By `arrival_head_rows` there,
their reciprocal weight at $(t,j)$ is bounded for every $K$ by
$$
 \frac{C_K}{z\sqrt{1+t}}
       \left(1+\frac{|2j-t|}{\sqrt{1+t}}\right)^{-K}.
$$
Here $v=t-\theta j=H-\log z+O(1)$ by the mark bound and
$t/16\le v\le t$ by strictness. Thus for each $t$ only boundedly
many $j$ occur, $1+t\asymp1+|H-\log z|$, and
$2j-t=2(\gamma t-v)/\theta$. Sum the majorant on this square
root scale with $K>r+2$. Reciprocal weight dominates sampling
probability up to a constant. The fixed list uses the first
bound, where the estimate on $Q$ follows from the same identity
for $v$, the bounded date adjustment, and the tail of $\Lambda$.
In particular $|Q|\ll H$ deterministically.

## Comparing two clocks

Suppose $u$ is sampled as above and
$$
 v=\lfloor3^m2^{-\ell}u\rfloor+O(1),\qquad
 \theta m-\ell=O(1),\qquad m/\sqrt H\to\lambda>0
$$
with integral $m,\ell$. Rounding can depend on the sample. Put
$E=Q(v)-Q(u)+Am+B\ell$. The event
$$
 z(v)=z(u),\quad t(u)-t(v)=\ell,\quad j(u)-j(v)=m               \tag{3}
$$
has probability tending to $\operatorname{erfc}(\gamma^{3/2}\lambda)$,
where $\operatorname{erfc}(x)=2\pi^{-1/2}\int_x^\infty e^{-v^2}\,dv$.
On it the limiting joint law of $z(u),s(u)$, without normalization,
is the same multiple of $(\lambda_z)_z$. On the complement,
$E/\sqrt H$ has an atomless limiting subprobability on $(0,\infty)$.
In particular an exact nonzero value of $E$, even a moving one,
has vanishing probability.

We adapt [[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_proof|L14553 §§1–3]]
to keep dates, counts, and marks. Expose $u=2^\ell x+r$.
Let $i=J_\ell(u)$ and $y=T^\ell u=3^i x+C_r$. The low bits
are fair up to exponentially small error. Their parity word
is uniform since the two lifts at each step have opposite
next parities. Thus $i=\ell/2+O(H^{7/20})$ off vanishing
probability. Then
$$
 d=m-i\sim\gamma\lambda\sqrt H,\qquad
 v=3^d y+I_r+O(1),\qquad \log(2+|I_r|)=O(\sqrt H).
$$
Indeed $C_r=T^\ell r\le 3^\ell$ with $T0=0$, by the affine
formula. Given $r$, under uniform integer sampling the low
$\lfloor H/4\rfloor$ bits of $3^d y$ are fair up to exponentially
small error by its odd step. At these dates
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at zero gap gives agreement in both site and count with every
one of the bounded number of roundings, except with probability
$o(1)$. Equality at equal counts depends only on the low bits
because the slopes agree. Log weights can first be approximated
in first norm by step weights over the initial interval.

Test only the suffix from this observation date, retaining
the counts and restoring the prefix times. The original $u,v$
stop later with probability tending to one by (2), since the
bounded rounding gives bounded multiplicity and the date for
$u$ is only $\ell+\lfloor H/4\rfloor$. Formula (1) permits using
the suffix angle with vanishing error in probability. These
exceptions are charged before conditioning on the exposed bits.
Apply [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
to $y,3^d y$ at the observation date, to replace the progression
of step $3^i$ by the full spanned interval. Its log length is
$H+O(\sqrt H)$ and both log modulus and log slope are $O(\sqrt H)$,
so the time exceeds $(\log 3^i)/\gamma$ by a fixed linear margin.
This preserves both sites and counts at cost $o(1)$ in total
variation. It suffices now to treat a full octave of height
$w=H+O(\sqrt H)$. Subtract cumulative intervals and divide
each into octaves, truncating the geometrically small remainder.
Errors here are uniform along the specified sequences.

We detail one comparison for the upper input, also used
at the next restart. Let $Y$ be uniform on an octave of
height $W$, $g\ge0$ integral, $g+\log(2+|I|)=o(W)$.
Then $3^gY+I$ and $\lfloor3^g(Y+U)\rfloor$, $U$ independent
uniform on $[0,1)$, agree in site and count after
$\lfloor W/5\rfloor$ steps with probability $1-o(1)$.
Condition on $\lfloor3^gU\rfloor$ and use L14135 at zero gap
and the odd step again. The latter input is uniform on the
scaled octave up to negligible endpoint error. Before this
date both paths have log size at least $3W/4$ for large $W$.
By (2) and the landing tail the common future attains a
tilted log value $(1/(16\gamma)+o_{\Pr}(1))W<W/2$ with
probability tending to one. Neither path has stopped early
there, since $F$ is fixed. They therefore have the same
terminal record and the same marginal concentration up to
vanishing probability. We use $o_{\Pr}$ for convergence in
probability after division by the indicated scale.

Put $b=\lfloor H\rfloor$, $n=\lfloor(b-b^{9/10})/\gamma\rfloor$,
and $r_0=\lfloor b^{21/25}\rfloor$. On the full octave both
stops are later than $n+r_0$ by a margin tending to infinity
in probability by (2) and the upper-input comparison.
Use `pair_law_cutoff` in
`paper/parts/p02_two_starts/pair_law.tex` with initial gap $d$,
intercept zero, $|w-b|=O(\sqrt b)$, and $n$ fair steps. Its
hypothesis $d\le2b^{51/100}$ holds eventually. It compares
unconditional expectations of bounded tests from $n+r_0$
onward, retaining both counts, at cost $O(b^{-17/25})$.
We do not condition the integer sample on the fair history.

On the fair bits put $G=d+J_n(3^d y)-J_n(y)$. By L14553 §1
the probability of agreement in site and adjusted count tends
to $\operatorname{erfc}(\gamma^{3/2}\lambda)$, since
$d/\sqrt n\to h_0=\gamma^{3/2}\lambda$. On survival the
unnormalized limit of $G/\sqrt n$ has density
$$
 \pi^{-1/2}(e^{-(v-h_0)^2}-e^{-(v+h_0)^2})\mathbf1_{v>0}.      \tag{4}
$$
In the comparison experiment the lower site at $n$ is fresh
uniform on an octave of height
$$
 W=w-n+\theta\min(J_n(y),d+J_n(3^d y))
   =b^{9/10}+O(b^{27/50})
$$
on the retained histories. The upper site is $3^{|G|}Y+I$
with $|I|\le b^{20}(1+3^{|G|})$. These bounds are the good
event in `pair_law_cutoff`, with excluded mass $o(1)$.
On agreement the sites coincide. The delay $r_0=o(W)$
does not alter the limiting law of the common stop and mark
by (1) and (2). Restoring $i,\ell$ gives exactly (3).
When $y_0\in F$, we may also test the full first visit to
$y_0$ and its real mark on this event. No such visit precedes
the stop and the discarded log correction tends to zero by
(1), whatever the length of the eventual suffix. The common
fresh integer gives the full first-visit law.

On survival retain $b^{12/25}\le G\le b^{53/100}$ at vanishing
cost by (4). Apply the upper-input comparison at height $W$.
The remaining time and count differences are respectively
$\theta G/\gamma+O_{\Pr}(\sqrt W)$ and
$\theta G/(2\gamma)+O_{\Pr}(\sqrt W)$ by marginal concentration.
Thus
$$
 \begin{aligned}
 t(v)-t(u)+\ell&=\theta G/\gamma+o_{\Pr}(\sqrt H),\\
 j(v)-j(u)+m&=G/\gamma+o_{\Pr}(\sqrt H),\\
 E&=LG/\gamma+o_{\Pr}(\sqrt H).
 \end{aligned}                                                \tag{5}
$$
These expressions describe the restarted experiment. Since its
survival part has asymptotically no mass at zero, the exact
terminal equalities (3) identify its agreement contribution
up to $o(1)$ and transfer the assertion to the original sample.
Diffuseness and tightness also give the assertion about moving
nonzero integers. Interchanging two inputs obtained by scaling
a common real variable gives the reflected law for negative
$m$, since the scale ratio stays bounded above and below.
