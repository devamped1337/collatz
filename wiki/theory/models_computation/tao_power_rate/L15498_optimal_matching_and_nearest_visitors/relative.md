---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/relative
desc: |
  Prefix conditioning gives a relative estimate below the
  critical scale. The same count range fixes the leading
  coefficient of the capped mean of one charge run.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/relative

***

Use [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|the notation of the card]] and the reductions in
[the window argument](windows.md), including S, $s_0$ and $n$.
Here $L\to\infty$ and $L=o(\sqrt b)$. We will prove
$$
 \begin{aligned}
 \Pr(D_s\ge2^{-vL})
     &\sim\frac{2|K_v|}{\sqrt{\pi\alpha_*}}\frac L{\sqrt b},\\
 \Pr(x\notin A,\ D\ge2^{-vL})
     &\sim 2p(1-p)\sqrt{\gamma/\pi}\,|K_v|\frac L{\sqrt b}.
 \end{aligned}                                                   \tag{9}
$$
The second holds also with the colors exchanged. An additive
$o(1)$ error at an intermediate step could exceed either answer.

## 1. Two paths chosen from a prefix

At any deterministic $a=o(b)$ condition on the low $a$ bits of
$x$. Choose two starts in $W$ by their offsets using those bits.
Their sites at $a$ have the form
$$
 3^{j_i}u+c_i,\qquad u=\lfloor x/2^a\rfloor,\quad
 |c_i|\le2^{O(a+L)},
$$
where $j_i$ are the counts. This follows by the affine formula
with the parity words fixed. They have stayed above the defects.
Order the paths by count and put
$$
 d=j_2-j_1,\quad I=c_2-3^dc_1,\quad
 \Gamma=\sqrt{|I|/(1+3^d)}.
$$
The two states already agree for $(d,I)=(0,0)$. Otherwise use
`pair_absolute_gap` in `paper/parts/p02_two_starts/pair_law.tex`.
Write $L_{d,I}$ for the limiting expected absolute gap of
adjusted counts on common fair bits starting at $y,3^dy+I$
with initial counts $0,d$. Then
$$
 \max(1,d)\le L_{d,I}\le d+O(\sqrt{\ln(2+\Gamma^2)}).
$$
For any fixed $C_1$ and $d\le C_1\sqrt b$, conditional on the
prefix, the probabilities of distinct states at $s$ and of
different colors are respectively
$$
 \begin{aligned}
 &(1+o(1))\operatorname{erf}(L_{d,I}/\sqrt{\alpha_*b}),\\
 &(2p(1-p)+o(1))\operatorname{erf}(L_{d,I}\sqrt{\gamma/b}).
 \end{aligned}                                                   \tag{10}
$$
Either prescribed order of different colors has the second
estimate with $p(1-p)$ in place of $2p(1-p)$. The estimates are
uniform by applying the argument to arbitrary sequences of
prefixes and pairs in range.

Indeed the lower-count site is uniform in one ternary class
modulo $3^{j_1}$ on the octave with log height
$w=b-a+\theta j_1$, up to $2^{-b+o(b)}$ total variation on
removing the translation $c_1$ while retaining the class.
Here $w\sim b$, $j_1=o(b)$ and $\ln(2+|I|)=o(b)$. Thus L14401
applies for permanent disagreement and for marks. Use the
octave calculation in the proof of `pair_law_fixed_shift`
in the same file, or subtract the two endpoint counts, whose
leading probabilities differ by a relative $o(1)$. The mark
is a function of the first visit to the finite defect set or
the eventual component on avoiding it. Conditional on permanent
disagreement the labels become independent with the natural
law. Unequal labels on finite agreement contribute a lower
order term.

For $\alpha<1$ the unread bits give the fair experiment through
$s-a$ exactly by the odd multiplier. Apply `pair_absolute_gap`
at that duration. For $1\le\alpha<1/\gamma$ reset
$b'=\lfloor w\rfloor$ and put
$$
 r=\lfloor(b')^{0.84}\rfloor,\qquad m=s-a-r .
$$
Then $b'/2\le m\le n_*(b')$ eventually. In
`pair_long_intercept` use this $b'$ and the preceding ternary
class. The comparison at $m+r$ costs $O((b')^{-0.68})$. On the
retained fair histories the counts at $m$ differ from their
initial values plus $m/2$ by at most $(b')^{0.54}$. The restart
height in bits is therefore $w-\gamma m+O((b')^{0.54})=\Omega(b)$.
The fresh lower site on its octave gives $r$ fair low bits up to
exponentially small error. Discarded fair histories cost
$O((b')^{-9})$. The combined error is negligible even at
$L_{d,I}=1$. This gives the fair probability at $s-a$ to the
required accuracy. For $\alpha\ge1/\gamma$ bound the probability
below by permanent disagreement and above by disagreement at a
fixed earlier ratio tending upwards to $1/\gamma$. Concavity of
the error function on the positive axis justifies all these
relative squeezes, including when the argument tends to zero.

## 2. Upper bound with exceptional prefixes included

Use the low $n$ bits of $x$ for all the tests through §2 of
[the window argument](windows.md), before any grid comparison.
Include $|J_n(x)-n/2|\le n^{2/3}$ in the good event. The
exceptional prefixes have probability $o(1)$. We bound the
conditional chance of **any** disagreement at $s_0$ even on
such prefixes.

We use S, `short_intervals_family`, with unread input
$u=\lfloor x/2^n\rfloor$ and $\zeta=x/2^n-u$. At $i$ further
steps write each site of adjusted count $j$ as
$3^j2^{-i}(u+\zeta)+w$. Keep one copy of each distinct state.
Let $N_i$ be their number, $R_i$ the count range and $\Sigma_i$
the sum of $\sqrt{|w|}$ over them. They depend only on the bits
read so far. For the entire family at $n$, $R_0=O(L)$ and
$N_0+\Sigma_0\le2^{O(L)}$. Thus the initial duration
$i_0=O(\ln(2+N_0+\Sigma_0))$ and $A_0=1+R_0+i_0$ of S are
$O(L)$. The bound $\mathbb E(N_{i_0+j}-1)\ll A_0/\sqrt j$
at $i_0+j=s_0-n$ gives conditional probability $O(L/\sqrt b)$.
The available bits are fair through this date. Equality then
forces equal colors and agreement at $s$. Averaged over the bad
prefixes this costs $o(L/\sqrt b)$.

On a good prefix use only the retained states at $n$ together
with the center. The center itself lies in the retained family
if it passes the exponent test. Even if discarded there, it
must have offset at $n$ at most $2^{O(n^{2/3})}$ by (8) and
the simultaneous continuation bounds for all stops. The range
and size therefore satisfy
$$
 R_0\le (|K_{v+\delta}|+o(1))L,\qquad
 N_0+\Sigma_0\le2^{o(L)} .
$$
Indeed $0\in K_{v+\delta}$ and each of $n+1$ counts permits
only $2^{O(n^{2/3})}$ distinct shifts. Thus $i_0=o(L)$ and
$A_0=O(L)$. Run $l=\lfloor L^{3/2}\rfloor$ further bits. S gives
$$
 \mathbb E R_l\le R_0+o(L),\qquad
 \mathbb E(N_l+\Sigma_l)=o(L).
$$
For the first, $\sqrt l+\sqrt L\,l^{1/4}=o(L)$. For the second,
at half-time the expected number is $O(1+L/\sqrt l)$ and the
expected sum of square roots is $O(L)$. Apply
`short_intervals_step` over the remainder, which multiplies
that sum by a geometrically decreasing factor and adds at most
a constant times the half-time number. The number cannot increase.

Now condition on the low $a=n+l=o(b)$ bits. Order the resulting
representatives by count. If the fraction disagreeing with the
center reaches $2^{-vL}$, at least one adjacent pair disagrees.
This holds for either state or color, using the strict bound on
the discarded fraction. By (10) and the tangent bound for the
error function an adjacent pair contributes at most
$$
 \frac{2/\sqrt{\pi\alpha_*}+o(1)}{\sqrt b}
       \big(d+O(1+\Gamma)\big)
$$
for states. For different colors replace $2/\sqrt{\pi\alpha_*}$
by $4p(1-p)\sqrt{\gamma/\pi}$. Choose $C_1$ large enough that
these bounds hold trivially for $d>C_1\sqrt b$ as well.
The gaps add to $R_l$. In each pair $I=w_2-3^d w_1$ because
the common real reference cancels. Thus the $\Gamma$ terms
sum to at most $2\Sigma_l$. Sum, average, then send
$\delta\downarrow0$. This proves the upper bound for states
and the combined upper bound for the two ordered color events.

## 3. Lower bound and separate orientations

Choose rational $0<q_-<1/2<q_+<q_*$ with $I(z(q_\pm))<v$.
Write $z_\pm=z(q_\pm)$ here. Use the two block selections of
[§3 of the window argument](windows.md), with slack small enough
to give a fraction at least $2^{-vL}$ each. Increase $C$ in the
definition of $n$ if needed. Use all selected sites in $W$ for
each word condition. When nonempty choose a representative by
offset, using only the low $t$ bits at the corresponding
deterministic block date $t$.

The probability of any disagreement inside either selection at
$s_0$ is $O(\sqrt L/\sqrt b)=o(L/\sqrt b)$. Indeed condition on
the low $t$ bits and apply S, `short_intervals_family`, through
$s_0$ with the reference $\zeta$ at this date. All initial counts
are the same and all shifts are bounded in absolute value by
$2^{O(\sqrt L)}$, so the number of distinct shifts has this bound
as well. Thus $A_0=O(1+\sqrt L)$.

After selection each representative separately has fair bits
through $n$ by its odd slope. With probability $1-o(1)$ over
the low $n$ bits both selections have the required sizes and
the counts at $n$ of the left representative, center, and right
representative are respectively
$$
 n/2+z_-L+o(L),\qquad n/2+o(L),\qquad n/2+z_+L+o(L).
$$
Use tolerance $n^{2/3}$ on the fresh binomial deviations.
Conditional on any such prefix the correction to each count
gap in $L_{d,I}$ is $O(\sqrt L)$ by the intercept bound.
Apply (10) at $a=n$. The two representatives disagree at $s$
with probability asymptotic to
$2(z_+-z_-)L/\sqrt{\pi\alpha_* b}$. Their disagreement forces
one selection to differ from the center, apart from the internal
errors already bounded.

For colors, twice the chance that both representatives differ
from the center equals the sum of their two mismatch probabilities
against the center minus their mutual mismatch probability.
The leading terms from (10) cancel since the two gaps add, so
the intersection costs $o(L/\sqrt b)$. Use the ordered estimate
in (10) for each representative against the center and subtract
at most this intersection. This gives both ordered lower bounds
with $z_+-z_-$ in place of $|K_v|$. Average over the good
prefixes and approach the endpoints from inside. The combined
upper bound proves both equivalents separately.

This proves (9). Since $\operatorname{erf}(u)\sim2u/\sqrt\pi$
at zero, (9) and [the critical argument](windows.md) give (c)
on every subsequence with $L/\sqrt b$ convergent and finite.
At $v=1$ the wider case proved there gives the assertion also
on subsequences with infinite limit.

## 4. The two count extremes and the mean of a run

Use an input $x$ with independent fair bits from the low end,
interpreting each finite count via residues. For offsets
$0\le y\le h$ put
$$
 M_h^\pm=\lim_{t\to\infty}
 \mathbb E\max_{0\le y\le h}\{\pm(J_t(x+y)-t/2)\}.
$$
The centered counts are martingales in the common bits, so
expected maxima are nondecreasing by convexity. Each is at most
the expected range because the center has expectation zero.
That range is bounded for fixed $h$ by the sum of the expected
absolute gaps of neighboring pairs, each bounded by
$L_{0,1}$ by `pair_absolute_gap`. We claim
$$
 M_h^+\sim z_*\log_2 h,\qquad M_h^-\sim\tfrac12\log_2 h .         \tag{11}
$$

First take $h=2^L-1$. The low-bit reductions apply exactly in
this model. The two selected counts at $n$ for $v=1$ give the
two lower bounds separately, approaching the endpoints from
inside. The exceptional event costs $o(L)$ since every count
at $n$ is $O(L)$. Use convexity for all later dates.

To bound the sum, on each good prefix retain everything at $v=1$.
After $l$ further bits, the future expected range conditional
on the bits so far is at most the sum of the limiting expected
absolute gaps of pairs adjacent in current order. Indeed every
later range is bounded by the sum of the absolute successive
differences in this order. Since the lower slope in each pair
is odd, the common fair experiment applies conditionally.
As in §2 the sum is at most $R_l+O(N_l+\Sigma_l)$, of expected
size at most $(|K_{1+\delta}|+o(1))L$. For bad prefixes use
all states after $i_0=O(L)$ fresh bits instead. There
$\mathbb E(N_{i_0}+\Sigma_{i_0})\ll A_0=O(L)$ by S, and the
range is at most the starting range plus $i_0$. Thus their
total contribution is $o(L)$. Let $\delta\downarrow0$.
The two lower bounds sum to the resulting upper bound since
$|K_1|=z_*+1/2$. Monotonicity in $h$ fills the gaps between
powers of two, proving (11).

Finally take the limiting run length $H_c$ from L14502 and S,
`charge_runs`. A visitor to one has charge $t-2J_t$ at a visit
date $t$, unchanged by subsequent circuits. In the octave of
log height $N$ sample one maximal run of consecutive sites with
charge $\ell$ uniformly over runs. The limiting law for
$\ell/\sqrt{N/\gamma}\to c$ defines $H_c$.
For a standard normal $Z$ let $G(c)=\mathbb E|Z+c|$.
The identity following `charge_range` in S gives
$$
 \mathbb E\min(H_c,h)
 =\frac{(1-c/G(c))M_h^-+(1+c/G(c))M_h^+}{L_{0,1}}
 \sim
 \frac{(1-c/G(c))/2+(1+c/G(c))z_*}{L_{0,1}}\log_2 h .
$$
Both weights are nonnegative and sum to two. Thus (11) gives
the equivalent uniformly in $c\in\mathbb R$ for these limiting
laws. A uniform estimate for finite input heights would require
a separate argument.
