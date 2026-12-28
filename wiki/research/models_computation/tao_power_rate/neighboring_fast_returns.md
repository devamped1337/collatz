---
name: research/models_computation/tao_power_rate/neighboring_fast_returns
title: Fast returns at neighboring odd starts
desc: |
  The fraction of neighboring odd starts on which the finite
  duration test changes has the same leading term as for eventual
  visits to one. The error is smaller than the inverse square
  root of the binary height, uniformly in the allowed depth.
tags: []
sources: []
created: 2026-12-24T05:40:49Z
updated: 2026-12-24T05:40:49Z
---

# Fast returns at neighboring odd starts

***

For $T(2u)=u$, $T(2u+1)=3u+2$, let $J_t(x)$ count the odd
departures before time $t$. Let $G_N(x)$ be the time of the
odd site after $N$ odd departures, including any initial
halvings. Thus $G_0(x)$ is the first time at an odd site.
Use the combined [[research/models_computation/tao_power_rate/endpoint_duration|fast return test]]
$$
       f_N(x)=[2N-G_N(x)\ge\lceil N^{2/3}\rceil].
$$

Take $x$ uniform on the odd integers in $[2^b,2^{b+1})$
and $b$ a positive integer. Put $\theta=\log_2 3$,
$\gamma=1-\theta/2$ and let $\rho$ be the natural density
of starts visiting one. For each fixed positive integer $k$,
uniformly over integers $N\ge8b$ as $b\to\infty$,
$$
 \sqrt b\,\Pr(f_N(x)\ne f_N(x+2k))
     =4L_{0,3k}\sqrt{\gamma/\pi}\,\rho(1-\rho)+o(1).             \tag{1}
$$
Here $L_{0,3k}>0$ is the constant of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
for translation by $3k$. It sums the probabilities, on fair
low bits, that equal odd counts differ one step later.
We use the pair comparison and label law of that result,
including the finite-place rational Subspace Theorem for
the label law.

The estimate needs accuracy on a set of probability
$O(1/\sqrt b)$. An unscaled error $o(1)$ for either flag
alone would be too large. We compare the two changes only
on histories where the pair has yet to agree in site and count.

## The pair after one step

Write $q(x)$ for the indicator of missing one. The pair
after one shortcut step is $u,u+3k$, where $u=(3x+1)/2$.
The variable $u$ is uniform in the class $2$ modulo three
in the interval $[2^w,2^{w+1})$ with $w=b+\log_2(3/2)$.
Each member of the original pair has taken one step with
one odd departure. Thus the test on $u$ and $u+3k$ is
$$
             2(N-1)-G_{N-1}\ge\lceil N^{2/3}\rceil-1 .
$$
Missing one is unchanged by the step. By L14401,
$$
 \Pr(q(x)\ne q(x+2k))
  =4L_{0,3k}\sqrt{\gamma/\pi}\,\rho(1-\rho)b^{-1/2}
       +o(b^{-1/2}).
$$
Indeed apply its change of label estimate through each
endpoint of the interval and subtract. The error function
at $L_{0,3k}\sqrt{\gamma/b}$ is asymptotic to
$2L_{0,3k}\sqrt{\gamma/(\pi b)}$.

## Comparing the two changes

Set
$$
 l=\lfloor(b-b^{9/10})/\gamma\rfloor,\qquad r=\lfloor b^{84/100}\rfloor .
$$
Test whether the signed difference $f_N(x+2k)-f_N(x)$ differs
from $q(x+2k)-q(x)$. This is a test of the two sites and
counts at time $l+r$ from $u,u+3k$ and their future.
Indeed $l+r<N-1$ for large $b$, so neither path has used
its prescribed number of odd departures. The invariant label
$q$ can be read at any date.

Use [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401, Sections 2 and 3]]
with offset zero, intercept $3k$ and a single ternary digit
prescribed. Here $\lfloor w\rfloor=b$. The comparison
$$
 \text{integer test mean}
     =\mathbb E_{\rm fair}\big[1_{\mathcal G_l}\,
          \text{restarted test mean}\big]+O(b^{-0.68})
$$
holds for this test by `pair_law_cutoff` and `pair_long_intercept`
in the manuscript. The restart at $l$ retains both odd counts
$J$, each within $b^{0.54}$ of $l/2$ on the good histories $\mathcal G_l$.
On histories already equal in site and count the test vanishes.
Apart from fair mass $o(b^{-1/2})$, the remaining histories
belong to the event $E$ of Section 3, of mass $O(b^{-1/2})$.
It suffices to prove conditional error $o(1)$ uniformly there.

On such a history the two restarted sites in increasing count
order are
$$
 Y,\qquad 3^gY+I_l,\qquad b^{0.48}\le g\le b^{0.53},
$$
where $Y$ is a fresh uniform integer in $[2^v,2^{v+1})$,
$v=b^{0.90}+O(b^{0.54})$. Replace $I_l$ by an independent
uniform integer $R$ in $[0,3^g)$. By the coupling in Section 3
the upper paths agree in site **and** odd count by
$\lfloor v/3\rfloor$ more steps except with probability
$O(b^{-0.18})$. This is coalescence with offset zero between
the two versions of the upper site. The budget of remaining
departures on each path is $s=N-1-J\gg N$, so this agreement
preserves both the label and the duration test. The two new
marginals are within $O(2^{-v})$ in total variation of uniform
integer samples on $[2^h,2^{h+1})$, with $h=v,v+\theta g$
respectively, by the two incomplete endpoint cells.

For either sample $y$ the full excess is
$$
       1+2J-l+2s-G_s(y),\qquad 1+2J-l=O(b^{0.54}).
$$
If $y$ misses one then every odd departure is at least three.
Consequently $2^{G_s(y)}T^{G_s(y)}y\le(10/3)^s y$ and
$$
          2s-G_s(y)\ge(2-\log_2(10/3))s-\log_2 y\gg N.
$$
If $y$ visits one then its first visit time $t$ satisfies
$t=h/\gamma+O_{\Pr}(\sqrt h)$ among visitors, by
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
and subtraction at the octave endpoints. Thus $t<s$ except
with probability $o(1)$. From that visit the gap is always
two. Since $3^{J_t(y)}y\le2^t$,
$$
      2s-G_s(y)=2J_t(y)-t\le(2\gamma t-2h)/\theta .
$$
The positive part of this upper bound is $O_{\Pr}(\sqrt h)$.
Both this fluctuation and the prefix error are negligible
against $N^{2/3}$ since $h\asymp b^{0.90}$. Each test therefore
gives the correct label except with probability $o(1)$,
uniformly on $E$. A union bound suffices.

Multiplying by the fair mass of $E$ proves
$$
 \Pr\big(f_N(x+2k)-f_N(x)\ne q(x+2k)-q(x)\big)=o(b^{-1/2}).
$$
This gives (1).

## A count that would suffice

Fix $k=1$ and $N=8b$. Count the odd starts in the octave for
which the two duration tests differ. All positive integers
reach one if and only if this count is $o(2^b/\sqrt b)$
along some sequence $b\to\infty$. Indeed (1) determines the
limit after scaling, $L_{0,3}>0$, and
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives $\rho>0$ and a positive density for any nonempty
complement. The comparison gives a bound of order
$2^b/\sqrt b$. The improvement to little-oh remains to be shown.
