---
name: theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery
desc: |
  Two designated parity observations select one experiment
  that classifies separated count bands simultaneously.
  Projected statistics of geometric lists follow in mean
  square.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery

***

Here are applications of [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]].
For $1\le a\le2^k$ write $z_a=2^k n+a$.
By the shortcut parity bijection and affine iteration,
$$
  T^k z_a=3^{j_a}n+c_a,\qquad j_a=J_k(a),\quad c_a=T^k a.
$$
This also follows directly by induction, since a change
by $2^k n$ leaves the first $k$ parities unchanged.
As $T x\le2x$, $c_a\le2^{2k}$. The ordinary word starting
at $k+t$ on $z_a$ starts at $t-j_a$ on this row. For
integer labels of $z_a$ the first $k$ steps stay above
$F$ when $n$ is large. The only extra clock term beyond
the adjusted label is then the common $(k,0)$, preserving
the marginal uniform readings conditional on the base
labels.

## Replacing weights by initial counts

Let $k\to\infty$ with $k=o(\sqrt U)$. In either the
permanent label law ($U=B$) or ordinary word law
($U=t$) write $V$ for the observed array and $\lambda$
for the appropriate leading coefficient, respectively
$2\sqrt{\gamma/\pi}$ or $2/\sqrt{\pi c_0}$.
Let $V^{(r)}$ use two independent draws from the
corresponding limiting law, assigned by whether
$j_i>r$. For any test $g$ bounded by one, zero on
constant arrays and Lipschitz with constant one in
a weighted Hamming distance
$\sum_i p_i\mathbf1_{\{x_i\ne y_i\}}$ with $p_i\ge0$,
$\sum_i p_i=1$,
$$
 \sqrt U\,\mathbb E g(V)
     =\lambda\int_{\min j_i}^{\max j_i}
                  \mathbb E g(V^{(r)})\,dr+o(k).          \tag{1}
$$
Indeed use the limiting oriented widths, then by (4)
in [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|the proof]] replace them by the
expected widths at $s=\lceil Ck\rceil$ at cost
$O(\ell/\sqrt k)=o(k)$. A common subtraction of $s/2$
does not change the integrals. Couple the two draws
for the thresholds of $j_i$ and $C_i(s)-s/2$.
The integral of their weighted mismatch is at most
$\sum_i p_i|J_s(y_i)-s/2|$ of mean at most $\sqrt s/2$.
Repeated indices may carry separate weights.

## Two reference rows

Fix $0<\alpha<\beta<1$ and $\delta>0$.
Include references $a_\pm=2^k-2^{k-j_\pm}$ with
$j_-=\lfloor\alpha k\rfloor$ and $j_+=\lfloor\beta k\rfloor$.
Their first $k$ shortcut parities are $k-j_\pm$ zeros
then $j_\pm$ ones, since iterating $T$ on $2^j-1$
gives $3^i2^{j-i}-1$ through $i=j$.
Use the single parity $b_a$ at ordinary time $k+t$
from $z_a$, with $k=o(\sqrt t)$, and retain the trial
only if $b_{a_-}\ne b_{a_+}$. Then
$$
 \Pr(\text{retain})\sim
      \frac{8(j_+-j_-)}{9\sqrt{\pi c_0 t}}.                \tag{2}
$$
This follows from the pair law for words at $w=1$
since the intercept has log size $O(k)$, giving
$L=j_+-j_-+O(\sqrt k)$.

There is an $\eta>0$ depending only on the margins
such that, conditionally on retention, with probability
$1-o(1)$ the following assignments hold **simultaneously**
on any prescribed list of at most $2^{\eta k}$ offsets.
Those with $j_a\le(\alpha-\delta)k$ agree with the
lower reference, and those with $j_a\ge(\beta+\delta)k$
agree with the upper reference. Use the full partition
law for this statement, since a single failure can
change the test.

Indeed in a cut separating the references a wrong
assignment requires a reversal of the references, some
low row above the lower reference, or some high row
below the upper one. At $s=\lceil Ck\rceil$ none of
these is possible for a positive-width cut if all
absolute centered count increments are below
$k\min(\delta,\beta-\alpha)/4$ for large $k$. By
binomial tails this fails with exponentially small
probability for sufficiently small $\eta$. The width
is deterministically $O(k)$ there. Thus by the summed
width estimate the total limiting weight of bad cuts
is $O(\sqrt k)$. The joint probability of retention
and any error is $o(k/\sqrt t)$, proving the assertion.
The same proof for integer labels with a fixed indicator
mark of natural variance $V_0>0$ gives retention
asymptotic to $4V_0\sqrt{\gamma/\pi}(j_+-j_-)/\sqrt B$.

Take $\alpha=.52$, $\beta=.55$ and $\delta=.01$.
For sufficiently small $\eta$ every $a\le2^{\eta k}$
avoiding one through $k$ has
$$
 J_k(a)\ge(k-\log_2 a)/\log_2(10/3)\ge .57k,
$$
by the product formula for $T$ since odd departures
are at least three. Every fixed visitor has
$J_k(a)=k/2+O_a(1)$ by eventual alternation. Thus the
observed agreement with the lower reference converges
in probability under retention to the visitor indicator
$G(a)$ on every fixed finite set. For growing sets it
covers all these avoiding offsets and visitors with
$J_k(a)\le .51k$. At $t=\lceil k^2(\log_2 k)^2\rceil$
the expected number of independent trials until retention
is of order $\log k$.

## A shared experiment on geometric lists

Fix $D>4$, $k=\lceil D N\rceil$, $\omega=1-4/D$,
$\alpha=1/2+.03\omega$, $\beta=1/2+.07\omega$ and
$\delta=.02\omega$. Use one retained input for the
whole list $a_i=\lfloor q^i U\rfloor$, $1\le i\le2N$,
with $q=4/3$ and $U$ uniform on $[1,2)$ independently
of the trial. Write $Z_i=\mathbf1_{\{b_{a_i}=b_{a_-}\}}$.
Then
$$
       \sup_{1\le i\le2N}\mathbb E|Z_i-G(a_i)|^2\to0        \tag{3}
$$
with expectation over $U$ and the retained input.

For bounded $i$ use the fixed-offset result. Along any
$i\to\infty$ let $v=\log_2(2q^i)$ and let $\tau$ first
minimize $2^{s/16}T^s a_i$, with site $Y=T^\tau a_i$.
By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
we have $Y=O_{\Pr}(1)$ and
$\tau=v/\gamma+O_{\Pr}(\sqrt v)\le4N+O_{\Pr}(\sqrt N)$,
since $\log_2 q=2\gamma$. The two tightness assertions
transfer from uniform starts through $2q^i$ because the
floor law on the octave is dominated by a fixed multiple
of that law up to vanishing endpoint mass. The departures
before $\tau$ are distinct, as a repetition would reach
the minimizing site earlier. Thus
$$
 \theta J_\tau(a_i)=\tau+\log_2Y-\log_2 a_i
  -\sum_{\substack{s<\tau\\T^s a_i\ {\rm odd}}}
             \log_2(1+1/(3T^s a_i))
   =\tau-v+O_{\Pr}(1+\ln k)
$$
by the harmonic sum. Consequently
$J_\tau(a_i)-\tau/2=O_{\Pr}(\sqrt k)$.

For a fixed cutoff on $Y$ only finitely many continuations
occur. On visits to one the remaining count differs from
half the duration by a bounded amount for these sites.
On a permanent miss every odd departure is at least
eleven, by direct iteration from $1,3,5,7,9$. Hence
$J_l(Y)\ge .614l-\log_2Y$ by the same product argument
since $.614\log_2(34/11)<1$. Using tightness to remove
the cutoff, the visitor counts are $k/2+O_{\Pr}(\sqrt k)$
on visits and the miss counts are at least
$k/2+.114\omega k-o_{\Pr}(k)$ on misses. These bounds
refer to exceptional masses before any conditioning
on the respective events. They put the tested rows
beyond the reference margins up to vanishing marginal
errors. The assignment estimate applies conditionally
on any such list, since retention involves only $n$.
This proves (3). The marginal bound leaves simultaneous
recovery of all late visitors open.

For any bounded list $Y_i'$ put
$$
 D_N(Y')=\frac1{2N}
     \left(\sum_{N<i\le2N}Y_i'-\sum_{i\le N}Y_i'\right).
$$
At fixed retained input let $P_h$ average over $U$
keeping its first $h$ binary digits. By (3), Jensen and
contraction, uniformly in $h$,
$$
 \big|\|P_h D_N(Z)\|_{L^2(U)}^2
       -\|P_h D_N((G(a_i))_i)\|_{L^2(U)}^2\big|
 \le2\|D_N((Z_i-G(a_i))_i)\|_{L^2(U)}
$$
tends to zero in mean square over retained inputs. The
same argument for individual bounded entries transfers
projected covariances. Thus for $h/(N\log_2 q)\to r$
the first energy tends in mean square to $V_G C(r)$
by [[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]],
where $V_G$ is the natural variance of $G$ and $C$ is
the double integral of
$(2/\pi)\arcsin\sqrt{2\min(r,s,t)/(s+t)}$ against
the signed density $-1/2$ on $(0,1)$ and $1/2$ on
$(1,2)$. This recovers the existing limit from parity
trials. It gives no exclusion of a positive value.
