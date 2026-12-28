---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof
desc: |
  Stop at the first contraction of the shift or a large gap.
  On comparable scales, independent finite clock readings exclude
  agreement. A comparison to fair deadlines then counts shifts.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof

***

Use the definitions of [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]].
The [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|odd residue estimate]],
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|integer restart]] and
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|phase comparison]]
all use just the fixed-dimensional arithmetic input for this proof.
In particular no estimate on the number of exceptional scales is
assumed.

## The law of a single label

For a component clock the difference at a common site is
well defined modulo $\Gamma_C$. Advancing both paths by the
same length preserves it. On a nonrepeating common tail two
different time differences would force a repetition. On a periodic
tail advance to a fixed cycle site, where extra laps have exactly
the period vector. Off $F$, the reading at $x$ is that at $Tx$
plus $(1,e(x))$ in the quotient of their common base label.

Every base label has a limiting frequency by the one-mark mean
in the phase comparison. These frequencies sum to one. Indeed,
the visit estimate in the integer restart puts all but arbitrarily
small mass in finitely many components, since a visit to $[1,K]$
selects one of at most $K$ components. There are also just finitely
many visit labels. Sum octaves for the same conclusion on initial
segments. On each base label multiply its indicator by any
nontrivial character of its finite quotient on the reading.
This is a two-phase mark with phases the character values on the
two clock generators. At least one phase is nontrivial, so the
mean is zero. Finite Fourier inversion gives uniform conditional
mass in each quotient. Call the resulting law $\nu$. Tightness
and point probabilities give convergence in total variation.

Apply the two-mark comparison in the same way, centering
trivial-phase functions by subtracting their means. The label
pair on the two floors of that comparison tends to
$\nu\otimes\nu$ in total variation in both its ranges.
One-coordinate tightness holds on compact positive intervals
with lengths bounded below, also for moving endpoints by taking
subsequences. Adding known clock increments to each row acts
by permutations preserving $\nu$ and therefore preserves the
error bound.

## A fair terminal estimate

Use [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
on fair bits. From $z,3^d z+q$, integral $d\ge0,q$, initial
second count $d$, suppose $(d,q)\ne(0,0)$, $d=O(\sqrt n)$
and $\log(2+|q|)=o(n)$. Write $P=\psi(d,q)$, $p_n=\Pr(\tau>n)$.
Then
$$
 p_n\sim\operatorname{erf}(P/\sqrt n),\qquad
 \Pr(\tau>n,\ |D_n|\le r_n)=o(p_n)
$$
for any $0\le r_n=o(\sqrt n)$. The first is precisely the fair
conclusion there, since the drift of $|D|$ counts departures
from zero. For the second choose $l=o(n)$ with
$l/(1+r_n^2+\log n)\to\infty$. The first estimate gives
$p_{n+l}\sim p_n\gg n^{-1/2}$ by concavity and $P\ge1$.
The drift of $G$ gives bounded $\mathbb E G_n$ since
$\log(2+|q|)=o(n)$. Thus $G_n>n^6$ has negligible probability.
Otherwise, on the indicated band the remaining distance is
$O(1+r_n+\sqrt{\log n})$ and the log intercept is
$O(1+r_n+\log n)$ by
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]].
The first estimate applied to the next $l$ steps gives survival
probability $o(1)$ uniformly there. Subtract the two tails.

## Integer pairs with small initial intercept

Take a uniform integer $x$ in $[2^b,2^{b+1})$ and second row
$3^d x+q$ as above with $n$ replaced by $b$. Give the upper
reading its initial count $d$, allowing any common added clocks.
We prove the two label conclusions of the card together with
$$
 \Pr(\tau=\infty)\sim\operatorname{erf}(P\sqrt{\gamma/b}).
$$
Use the prefix comparison to
$m=\lfloor(b-b^{0.90})/\gamma\rfloor$, cutting early when the
minimum log length $w<b^{0.90}/2$ or gap $g\ge w^{0.58}$.
The last step changes height and gap by at most one each.
Impose $|J_t-t/2|\le b^{0.51}$ for both rows through $m$. These
bounds exclude early cutting for large $b$ since $0.90\cdot0.58$
exceeds $0.51$. Binomial tails and $U_i(m)\le b^{14}$ by first
moments cost $O(b^{-10})$ together. At every node the two intervals
begin at least at half their own lengths since the initial shift
relative to the octave tends to zero and the offsets are nonnegative.
The restart error is smaller than every inverse power.

The log lengths on retained histories are
$b^{0.90}+O(b^{0.51})$. Absorbed histories give identical sites
and readings in the integer experiment. The fair surviving mass
is asymptotic to the displayed expression and all but a relative
$o(1)$ has $g\ge b^{0.48}$ by the terminal estimate. Since
$0.48>0.90/2$, these experiments give permanent disagreement with
probability $1-o(1)$ by the large-gap comparison in the restart.

For their labels replace the lower interval by
$[2^w,2^{w+1})$ with relative symmetric difference $o(1)$.
Indeed $2^{-m}3^{J_m}|q|=o(1)$ on the shifted row. The ordered
intercept $I'$ satisfies $\log(2+|I'|)=O(b^{0.51}+\log b)$ by
the word formula. Replace the upper site $3^gY+I'$ by $3^gY+R$
for $R$ independent uniform in $\{0,\ldots,3^g-1\}$. Conditional
on $R$, the odd slope and the translation estimate at delay
$\lfloor w/4\rfloor$ change the reading with probability $o(1)$.
Neither site reaches $F$ through the delay. The new pair gives
the floors of the separated scales comparison with shift zero
up to two incomplete end cells. Here $g=O(b^{0.51})\le3w^{0.61}$
for large $b$. Hence the pair of labels has law
$\nu\otimes\nu+o(1)$ in total variation. All the last errors are
multiplied by surviving mass, and other additive losses are
$o(b^{-1/2})$. This proves both label conclusions, including
the negligible probability of unequal readings with finite $\tau$.

## Contraction of an arbitrary shift

Take $x,x+k$ on the octave $[X,2X)$, $B=\log X$, $H=\log(X/k)$.
For the moment suppose $H\to\infty$. The fair stopping time
$\sigma=\sigma_k$ is the first $w_x=B-t+\theta J_t(x)\le H$.
It has exponentially decaying tail beyond $2\log k/\gamma$ by
the binomial bound. The remaining distance is a martingale by
deterministic restart and is $O(1+t+\log k)$ by the word formula
and L15406. Stop first at $\sigma\wedge l$ and let $l$ increase.
This proves $\mathbb E W_k=L(k)$.

Uniformly for $k\ge1$ and $H\ge0$,
$$
 \Phi(k,H)\gg(1+H)^{-1/2}.
$$
For large fixed integral $l$ and $k\ge2^l$, stop on first reaching
$w_x\le H+l$. The mean square root of $U_x$ there is bounded by
weighted occupation in the restart proof. With probability at
least half $U_x<2^{l-2}$. Force the next $l$ first-row parities
even at cost $2^{-l}$. The overshoot is less than one so this
ends at $\sigma$ with $U_x<1/4$. Agreement there would imply
$U_x=2^{w_x-H}+U_y>1/2$. For the finitely many smaller $k$ take
all first-row parities even to $\sigma=\lceil\log k\rceil$.
In each case the distance is at least one on nonabsorption,
giving the bound.

Put $w_y=w_x+\theta D_t$, $w=\min(w_x,w_y)$ and $g=|D_t|$.
Stop at $\sigma$ or the first $g\ge w^{0.58}$, whichever comes
first. Throughout this tree $w\ge H-O(H^{0.58})$, since before
the last step $H<w_x\le w+\theta w^{0.58}$ and the height
decreases by at most one. Also $g\le w^{0.58}+O(1)$. Apply
the restart comparison with $R=H/2$. At the stop impose offsets
at most $w^{20}$ at cost $O(H^{-4})$. Indeed on $w\in[j,j+1)$
each row's height ranges over length $O(1+j^{0.58})$, so weighted
occupation and Markov's inequality give a sum of
$O((1+j^{0.58})j^{-10})$ over $j\ge H/2-1$. Both intervals are
now within fixed positive multiples of their own lengths.

At a gap stop the integer continuation gives permanent disagreement
with probability $1-o(1)$. So does the conditional expression
defining $\Phi$, in the sense that its conditional mean is
$1-o(1)$. Indeed $\sigma$ is within $Cw$ further dates outside
exponentially small probability by the drift of $w_x$. The gap
changes by less than $g/2$ through this time except on probability
$O(w/g^2)$ by the martingale maximal inequality. Thus
$W_k\ge g/2$ with high probability and $g/\sqrt{1+H}\to\infty$.

At $\sigma$ without a gap stop, $w=H+O(H^{0.58})$. In either
order the word formula gives
$$
 \frac{|I|}{1+3^g}\le 2^{w_x-H}+U_x+U_y\le1+2w^{20}.
$$
The lower interval differs from its octave by a translation of
size at most $2^w k/X+w^{20}$, so replacing it costs
$O(2^{-H}+w^{20}2^{-w})$. If $W_k=0$ there is exact agreement.
For $g=O(\sqrt H)$ and $W_k>0$ the small-pair result applies
since $\log(2+|I|)=O(g+\log H)$. Its probability is asymptotic
to $\operatorname{erf}(W_k\sqrt{\gamma/(1+H)})$ by concavity and
$w/(1+H)\to1$. Its label conclusions allow the known clocks of
the two prefixes. If $g/\sqrt H\to\infty$, both probabilities
tend to one by the large-gap estimate and $W_k\ge g$.

At **every** retained stop with $g/\sqrt w\to\infty$ the labels
tend jointly to $\nu\otimes\nu$. For an early stop the remaining
translation need not be small. Keep it in the real arguments and
use the two floors, in original order,
$$
 \lfloor2^{w_x}z\rfloor,\qquad
 \lfloor2^{w_y}(z+k/X)\rfloor,\qquad z\text{ uniform on }[1,2).
$$
Indeed sample the real point in the lower interval including its
offset using this $z$. Its floor is uniform on the interval's
integers up to $O(2^{-w})$. Conditional on its fractional part
the floor is uniform on consecutive integers. Removing the two
offsets and rounding as displayed changes the two sites by fixed
integers of size $O(3^g(1+w^{20}))$. Both old sites have odd
slopes in the lower integer. The translation bound through
$\lfloor w/4\rfloor$ therefore changes the readings with total
probability $o(1)$. The separated scales comparison applies for
either order since $w_x=w+O(w^{0.58})$.

All these relative estimates are uniform by subsequences.
The additive losses are $o(\Phi)$ by the lower bound. Averaging
proves the octave assertions for $H\to\infty$. For initial segments
sum octaves with lower endpoints $X2^{-j}$ for $1\le j\le H/2$,
switching endpoint conventions at total cost $O((1+B)/X)$.
The remaining mass is $O(2^{-H/2})$. Concavity gives
$$
 1\le\Phi(k,H-j)/\Phi(k,H)\le\sqrt{(1+H)/(1+H-j)} .
$$
Dominated convergence against the octave weights proves the
same assertions. When $\log k=o(B)$ use the small-pair result
directly and $L(k)\ll\sqrt{1+\log k}$ to linearize the error
function, then the same passage to initial segments.

## Comparable shifts and the fair gap

On an octave let $k/X$ be bounded above and away from zero.
Use $F=\varnothing$ temporarily. Every component group admits
a quotient of order $M$ for every positive integer $M$. For a
nonperiodic tail take the time modulo $M$. On a cycle take
$$
 (t,j)\longmapsto (p_C j-q_C t)/\gcd(p_C,q_C)\pmod M .
$$
The coefficients are relatively prime and the period vector is
in the kernel. Agreement implies equal component and reading.
The macroscopic two-mark result gives joint convergence to two
independent labels since the two integer sites are exactly
the corresponding floors up to endpoint cost. The limiting
probability of equal labels is at most $1/M$. Letting $M$ grow
shows that permanent disagreement tends to probability one.
Return to the requested $F$ and quotients and apply the same
product law. Conditioning on disagreement costs $o(1)$, and
finite agreement itself costs $o(1)$. Sum any fixed number of
top octaves and then let their number increase for initial segments.

Suppose $|D_{\sigma_k}|\le M$ has probability at least $\epsilon$
along some sequence $k\to\infty$. The two offsets on that event
are bounded in probability uniformly in $H$ by weighted occupation,
since the heights are within $1+\theta M$ of $H$. Choose large
fixed $H$ and put $X=2^H k$. At the early gap stop the conditional
chance of $|D_{\sigma_k}|\le M$ is $o_H(1)$ uniformly in $k$
by the maximal estimate above. Consequently on mass at least
$\epsilon/2$ the comparison reaches $\sigma_k$ with $g\le M$
and bounded integral $I$ by the word formula, the bounds
independent of $H$. As $H$ increases, the probabilities of
permanent disagreement from these finitely many states tend
uniformly to zero by the octave replacement and small-pair result,
including immediate agreement at the identity. The accumulated
restart error also tends to zero. For sufficiently large **fixed**
$H$ this contradicts the limit one at ratio $2^{-H}$ as $k$
increases. Thus the fair gap leaves every bounded set. Since
$W_k\ge|D_{\sigma_k}|$, also $\Phi(k,H)\to1$ at bounded $H$.
This completes the uniform formula by subsequences.

## Counting shifts

For $H\to\infty$ put
$N^*=\sigma_k+\lfloor H/\gamma\rfloor$. On fair bits,
$$
 \Pr(\tau>N^*)\sim\Phi(k,H).
$$
Indeed repeat the stopped comparison with a fair continuation.
At a gap stop allow an additional $O(w)$ dates in the maximal
estimate, which still prevents a tie with probability $1-o(1)$.
At $\sigma_k$ without that stop use the fair terminal estimate
for $g=O(\sqrt H)$ and the maximal inequality for larger gaps
along subsequences. As before the absolute losses are $o(\Phi)$.

Let $N=\lfloor B/\gamma\rfloor$ and fix $0<\delta<1$.
Uniformly over the shifts, $\Pr(|N^*-N|>\delta N)$ is
exponentially small in $B$. Indeed through $2N+2$ dates keep
the first count within a sufficiently small multiple of
$\delta B$ of half the date, by the binomial tail. This keeps
the crossing time within $\delta N-O(1)$ of $(\log k)/\gamma$.
Writing $p_n(k)$ for the fair tail at deterministic date $n$,
we get
$$
 p_{\lceil(1+\delta)N\rceil}(k)-o(\Pi_X(k))
 \le\Pi_X(k)\le
 p_{\lfloor(1-\delta)N\rfloor}(k)+o(\Pi_X(k))
$$
when $H\to\infty$, for either sampler.

Write $t=\sin^2(\pi p/2)$. For $0<\alpha<\min(\beta,t)$ choose
$\delta$ small with $\alpha/(1-\delta)<t_0<t$. Then every
$k\le X^\alpha$ satisfies $\Pi_X(k)<p$ for large $X$, since the
upper deadline estimate in
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 7]]
gives limiting upper bound $(2/\pi)\arcsin\sqrt{t_0}<p$.
Conversely all counted shifts have $H\to\infty$ uniformly by
the comparable-shift result. For any $0<\epsilon<1-p$ use the
lower deadline in the inequality and the fair count of L15406
at threshold $p+\epsilon$. The limiting upper exponent in $X$
is at most $(1+\delta)\sin^2(\pi(p+\epsilon)/2)$ and at most
$\beta$ by the range. Let $\delta,\epsilon$ decrease to zero.

Finally a bounded real mark constant under $T$ off $F$ is
determined by the base label. Indeed with no visit its value is
constant up to any common site with another such orbit in its
component. If its limiting variance is $V>0$, independent labels
give mean squared difference $2V$. Unequal labels with finite
$\tau$ have mass $o(\Pi_X(k))$. This proves the normalized
increment formula. For its count squeeze between the disagreement
counts at thresholds $p-\epsilon$ and $p+\epsilon$ and then let
$\epsilon$ tend to zero.
