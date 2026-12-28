---
name: theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_proof
desc: |
  Condition on permanent disagreement, integrate the normal
  count law across the reading date, and compare the adjacent
  bits at a common uniform angle.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_index|L16156]] with the notation of the
[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_proof|proof of L16155]].
In particular $\tau$ is the first common shortcut date with
equal sites and odd counts, $m$ is the high-prefix cutoff,
$J_t$ counts odd departures before $t$, and $\gamma=c/2$.
We may work along any sequence with $\xi$ converging to a
finite value, retaining the symbol $\xi$ for the limiting
threshold when evaluating limiting probabilities. This gives
uniformity on compact sets by subsequences and continuity.

## 1. The joint law at the center

As in L16155 Section 1, outside probability $o(C_k/\sqrt N)$,
a finite $\tau$ gives identical bits at both reading dates.
The relative density of the logarithmic weight with respect
to the uniform law is $1/((x/X)\ln 2)+o(1)$ uniformly.
Thus the discarded mass is negligible also for this weight.
Under the uniform law $\Pr(\tau=\infty)\sim C_k/\sqrt N$.

Put $y_1=x$, $y_2=x+k$ and
$$
 r_i=(2J_m(y_i)-m)/\sqrt N.
$$
Given $\tau=\infty$, the joint limit of $r_1,r_2$ has density
$$
 \frac{\sqrt\pi}{2}|u-v|\phi(u)\phi(v).                         \tag{2}
$$
They are jointly independent in the limit of the two draws
of the finite labels described in Section 2 of L16155 and
of the uniform initial ratio $x/X$ on $[1,2]$. The two labels
are independent of each other and of the ratio.

For $k=1$ these are
[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115 (1)–(3)]].
For varying shifts use the integer law of
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
at two rows and
[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412, Sections 1 and 3]]
under the stated Subspace Theorem. The shift size
$1+\log(1+k)=o(N/\log N)$ permits dropping the initial
count-sum term of Section 3. In decreasing order the two
limits are $(G+R_*)/\sqrt2,(G-R_*)/\sqrt2$, with $G$
standard normal and $R_*$ independently of density
$r\exp(-r^2/2)$ on $r>0$. The higher row is a fair choice
independent of these variables, with the two independent
labels also present. The orthogonal change of variables
and the factor $1/2$ for orientation give (2).

For the position assertion in this second case, keep the
same integer $k$ when changing the octave by any fixed
factor. The permissible range persists, $C_k$ is unchanged,
and $m,N$ change by bounded amounts. Hence the scaled counts
change by $o(1)$ at the same starts, while the labels and
permanent disagreement do not change. Take a bounded
Lipschitz test of counts and labels restricted to that
event. For $1<a<2$, subtract the sums on octaves starting
at $X/2^l$ from those starting at $aX/2^l$, and sum over
$1\le l\le H$. This gives the sum on $[X,aX)$ minus the
one on $[X/2^H,aX/2^H)$. After multiplying by
$\sqrt N/(XC_k)$ the omitted part costs $O(2^{-H})$
in upper limit by the survival law on the last octave.
The main sums tend to the common conditional expectation
times $(a-1)(1-2^{-H})$. Sending $H$ to infinity proves
the asserted independence by intervals.

It follows that under logarithmic weights the survival
asymptotic is unchanged. The limiting $\log(x/X)$ is uniform
on the circle independently of the other variables.
So is the angle
$$
 t=\{\log x+j\theta\}
$$
in the limit, by taking subsequences of $\log X+j\theta$
modulo one. The second row uses this same angle up to
$O(k/X)=o(1)$.

## 2. Which rows have arrived?

The arrival laws just cited give the first count at a
visit through $K_0$ on row $i$ as
$$
 N/2+r_i\sqrt N/c+o_{\Pr}(\sqrt N)
$$
taking $X$ first and then $K_0$ to infinity, with a missing
visit counted as an error. The bounded density ratio of the
two sampling laws preserves this estimate. The probability
that $r_i$ lies within a small fixed distance of $\xi$
can be made arbitrarily small by (2). Else a row with
$r_i<\xi$ has visited through $K_0$ well before the reading,
and one with $r_i>\xi$ will do so well after it, outside
the stated errors. This applies at both adjacent dates.

From (2) the probability of one arrival on each side is
$$
 \sqrt\pi\int_{u<\xi<v}(v-u)\phi(u)\phi(v)\,du\,dv
 =\sqrt\pi\,\phi(\xi)=S.
$$
For two earlier arrivals integrate instead over
$u<v<\xi$. The result is
$$
 \sqrt\pi\int_{-\infty}^{\xi}
       \big(v\Phi(v)+\phi(v)\big)\phi(v)\,dv
 =\Phi(\sqrt2\,\xi)-S\Phi(\xi)=A
$$
by integration by parts. These events are independent
of the limiting angle and labels.

## 3. The two bits on each side

Let $f(t)=\mathbf1_{\{\{t\}<c\}}$. Before arrival the bits
are given in the limit by $f(t),f(t+\theta)$. Indeed all
odd sites before the first bounded visit are distinct if
the visit occurs. Otherwise a repeated site would have
prevented the first visit. For the sites preceding that
visit and exceeding $K_0$, the dyadic sum in Section 2 of
L16155 bounds the correction by $O(K_0^{-\eta})$ for
some $\eta>0$. This also applies up to the reading and the
two subsequent floor indices, since the gap in counts
grows outside the discarded band.

After arrival a cyclic row already reads from its cycle.
Its two bits are at consecutive positions of a uniform
odd phase. An escaping row reads $f(t+u),f(t+\theta+u)$
with escape mark $u$. To justify these replacements, fix
first a finite collection of cycles and a cutoff $K_1$
for the finite approximation of $u$ in Section 2 of L16155.
The discarded cyclic mass and the mark error can be made
arbitrarily small. Take $K_0$ separately for the visit
estimate. At fixed $K_0$, the finitely many continuations
from visited sites reach their cycles or approximate their
total escape corrections within any fixed tolerance after
a bounded number of odd steps. The gap in counts therefore
suffices as $X$ increases. The phase of each retained cycle
can be translated by $j$ since along a further subsequence
$j$ is fixed modulo the finitely many odd periods. Its
uniform law is unchanged.

For any fixed finite approximation the limiting angle is
uniform independent of these data. The cost of being within
distance $a$ of a required floor boundary is $O(a)$ after
summing over labels, since there are at most a fixed number
of boundaries per label. Choose a small $a$, make the
correction errors smaller than $a$, and pass to the limit
at fixed cutoffs before removing the truncations. This
justifies the three bit rules and their joint use without
any uniform label theorem in a growing alphabet.

## 4. Opposite signs

No row has adjacent ones since $R^2(y)/y>9$ while two ones
would require growth below eight. The only nonzero adjacent
product of the differences is therefore $-1$. It occurs
when the row words are $10,01$ in either order.

Two rows before arrival agree. In a split pair opposite
signs against a cyclic row have integrated probability
$2c\lambda_A$ on cycle $A$, since each position has
mean $\lambda_A$ and the other row uses an independent
uniform angle. Against an escape shifted by $u$ the probability
is $K(\theta+u)+K(\theta-u)$ with
$K(s)=(c-\operatorname{dist}(s,\mathbb Z))_+$.
By L16155 Section 4, the escape support lies in
$[0,136923/1000000]$ with upper endpoint below $1-2c$.
On this interval $K(\theta+u)=u$ and $K(\theta-u)=0$.
The total split contribution before multiplying by $S$ is
therefore $2cM+\int u\,d\mu(u)$.

With both arrivals earlier, conditional on $t$ the two
draws are independent. The two marginal probabilities of
a one on a draw are
$$
 m(t)=M+\int f(t+u)\,d\mu(u),\qquad m(t+\theta).
$$
The opposite-sign probability is $2m(t)m(t+\theta)$.
Averaging gives
$$
 2\left(M^2+2ceM+\iint K(\theta+v-u)\,d\mu(u)\,d\mu(v)\right).
$$
The last kernel equals $(v-u)_+$ on the support. Symmetry
therefore gives half the integral of $|u-v|$. Multiplying
by $A$, adding the split term, and using the survival
normalization proves (1).

An extra cycle implies $M>0$ by the positive component
masses and the cycle bound of L16155. If a row escapes,
then $e>0$. The natural mass of starts with no visit
through $K_0$ tends to zero as $K_0$ grows. Indeed for
fixed $K_0$ its indicator is a finite label invariant above
$K_0$. L16115 identifies its natural mass with its limiting
marginal on permanent disagreement at shift one. The
bounded-visit estimate there makes that mass tend to zero.
Thus for sufficiently large fixed $K_0$ at least $e/2$
of the natural mass consists of escapes visiting through
$K_0$. Each such start has an odd site at most $K_0$, hence
$F\ge\log(1+1/(3K_0))$. The first moment is positive by
boundedness of $F$ and convergence of its restricted law.
Since $S$ is strictly positive on compact intervals, this
proves the strictness assertion. If all starts visit one,
both terms vanish. Finally the uniform and logarithmic
probabilities are bounded by constant multiples of each
other, giving the uniform-octave criterion.
