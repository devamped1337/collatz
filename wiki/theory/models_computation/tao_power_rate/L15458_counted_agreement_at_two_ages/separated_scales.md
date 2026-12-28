---
name: theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/separated_scales
desc: |
  A single random translation bounds the low Fourier mass of joint
  count tests for odd slopes of sublinear log size. Restart on real
  intervals, prove independence at separated scales, and control
  offsets by projection off each cycle.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/separated_scales

***

This part of [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]] uses the label, reading, and short-visit
estimates in [the affine comparison](affine_pairs.md). Those
estimates precede its use of this page. We prove the following
assertion. Take $U$ uniform on $[1,2)$ and put
$$
 x_i=\lfloor c_i2^b U\rfloor,\qquad
 c_i\text{ positive odd integers},\quad \log c_i=o(b).
$$
Suppose $c_2/c_1$ is outside $3^{\mathbb Z}$ or is $3^d$ with
$|d|/\sqrt b\to\infty$. Then the ordered labels have law
$\mu\otimes\mu+o_{\rm TV}(1)$, and any prescribed square of
radius $o(\sqrt b)$ meets the offset set with probability $o(1)$
for either rule. In all uniformity assertions we can take arbitrary
sequences of admissible parameters. Split into the two cases by
subsequences if needed.

## 1. Joint counts at low frequencies

For a fixed number of positive odd slopes $a_i$ with
$\max_i\log a_i=o(n)$, any integer intercepts $I_i$, and
$|\psi|\le1$, let
$$
 G(y)=\psi\big((J_n(a_i y+I_i))_i\big),\qquad y\bmod 2^n.
$$
Here and below the counts without a superscript are for $T$. Low
bits suffice, since the parity word is determined by them. For each
fixed $0<\epsilon<1/10$ we have
$$
 \sum_{0<|r|/2^n\le2^{-(\gamma+\epsilon)n}}|\widehat G(r)|^2=o(1)
 \tag{1}
$$
with centered frequencies and probability normalization.

For one of these $r$ take $b_p=(4/3)^p$ and let $q_p$ be the
centered residue of $r b_p$ modulo $2^n$ divided by $2^n$,
using the inverse of the odd denominator. The integers
$c'_p=4q_p-3q_{p+1}$ have absolute value at most three. A first
nonzero one at $j$ exists since $q_0\ne0$ and
$q_{\lceil n/2\rceil}=0$. Hence
$$
 2^{-(n-2j)}\le |q_j|=(4/3)^j|q_0|\le2^{-\epsilon n},
 \qquad j\le(1-\epsilon)n/2 .
$$
For $L=\lfloor\epsilon n/10\rfloor$ the digit sum telescopes to
$$
 \left|\sum_{i=0}^{L-1}4^{L-1-i}3^i c'_{j+i}\right|
 = |4^Lq_j-3^Lq_{j+L}|\le2\cdot3^L .
$$
Use `lem_occupied_cells` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
For each fixed integer $P\ge10^5$ and all sufficiently large $n$,
at least $P/12000$ cells of length $w_0=\lceil L/P\rceil$ in
the partition starting at $j+\lceil L/10000\rceil$ and ending
before $j+L$ contain a nonzero digit. The lemma uses the rational
Subspace Theorem for fixed $P$.

Partition the single interval of integer indices from $0$ through
$\lfloor(1-\epsilon/2)n/2\rfloor$ into cells of length $w_0$,
shortening the last. It contains every local interval above.
One common cell covers selected nonzero digits from at most two
local cells. A uniformly chosen common cell $[p,t]$ therefore
contains a nonzero digit with probability $\gg\epsilon$ uniformly
in $P$ and $r$. Set
$$
 V=\sum_{v=p}^{t+1}\xi_v b_v
$$
with independent fair bits. On an occupied cell some
$|q_v|\ge1/7$ for $p\le v\le t+1$. The conditional mean of
$\exp(2\pi i r V/2^n)$, interpreted modulo $2^n$, has modulus
at most $\cos(\pi/7)$ by the factor for that bit. Parseval bounds
the sum in (1) by $O(\epsilon^{-1})$ times
$\mathbb E\|G(\cdot+V)-G\|_2^2$.

For fixed cell and bits the two inputs in any one row agree
through $2p$ parities. Their common count $H$ obeys
$|H-p|\le n^{0.56}$ except on probability $o(1)$ by the fair
parity law. Indeed an odd affine input is uniform on these bits,
and a parity fixes its low bit and leaves the next quotient with
odd slope. After $2p$ steps their difference is
$$
 a_i3^{H-p}\sum_{v=p}^{t+1}\xi_v(4/3)^{v-p}=u/3^s,
 \qquad s+\log_2(2+|u|)=O(w_0+n^{0.56}+\max_i\log a_i)
$$
for $s\ge0$, $u\in\mathbb Z$. The first row state is still uniform
on the remaining $n-2p$ bits given its first $2p$ bits.
Apply `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex` at
offset zero. Its denominator cost is at most $O(\sqrt s)$ in
the numerator. The chance of unequal final counts is at most
$$
 O\left(\sqrt{\frac{1+w_0+n^{0.56}+\max_i\log a_i}
                         {\epsilon n}}\right)+o(1)
       =O(P^{-1/2})+o(1)
$$
since $n-2p\ge\epsilon n/2$. Sum over the fixed list and send
$n$ and then $P$ to infinity to prove (1).

## 2. An interval restart preserving the readings

Take two rows $x_i=\lfloor a_i2^w U\rfloor$ at positive odd
slopes with $\log a_i=o(w)$. Take even $n$ with $n/w$ in a
fixed compact subinterval of $(0,\rho)$, where $\rho$ is the
small constant in [the short-visit bound](affine_pairs.md).
We compare arbitrary tests bounded by one of the two labels
and both component readings for each rule, keeping the components.
The following experiment changes their means by $o(1)$.

Draw $y$ uniform modulo $2^n$ and $\phi$ uniform on $[0,1)$
independently. Form the counts
$H_i=J_n(a_i y+\lfloor a_i\phi\rfloor)$. At a fresh common
uniform $U'$ independent of these choices, read the two rows
$$
 x'_i=\lfloor a_i 2^{w-n}3^{H_i} U'\rfloor .
$$
Add $(n,H_i)$ to each new reading to represent the old one.
This comparison concerns the readings with those adjustments.
It requires no independence between true counts and true sites.

**Rounding.** Keep $|H_i-n/2|\le M\sqrt w$ and round each
count to a multiple $r_i$ of $\lceil\tau\sqrt w\rceil$ within
this spacing, for fixed large $M$ and small $\tau>0$. There are
$O(1+M/\tau)$ choices per row. The actual marginal counts have
the binomial law up to an exponentially small error, so the cost
of tails is $O(M^{-2})+o(1)$ in either experiment.

First do the rounding at the original point, using its actual
counts. In one row write $z=a_i2^w U$, $H=J_n(\lfloor z\rfloor)$,
$r=r_i$, and $m=\lfloor\rho w\rfloor$. The comparison used in
`lem_one_path_comparisons` of
`paper/parts/p02_two_starts/shifts_and_residues.tex` gives
$$
 T^{n+m}\lfloor z\rfloor=T^m\lfloor3^r2^{-n}z\rfloor,\qquad
 J_{n+m}(\lfloor z\rfloor)=r+J_m(\lfloor3^r2^{-n}z\rfloor)
 \tag{2}
$$
except at cost $O(\tau)+o(1)$, taking $r=H$ on discarded tails
when estimating the failure probability. To see the range directly,
fix the fractional part of $z$. The low $n+m$ integer bits are
uniform up to $O(2^{n+m-w})$. Given the first $n$, the two sites
at dates $n,0$ have slopes $3^H,3^r$ in the unread integer.
The larger equals $3^{|H-r|}$ times the smaller plus $I$ with
$$
 \frac{|I|}{1+3^{|H-r|}}\le1+U_n+3^H2^{-n},\qquad
 U_n=T^n\lfloor z\rfloor-3^H2^{-n}\lfloor z\rfloor .
$$
Here the slope ordering is by exponent. Under fair parities
$\mathbb E3^H=2^n$ and $\mathbb E\sqrt{U_n}=O(1)$ by iterating
$U_{i+1}=(3^{e_i}U_i+e_i)/2$ with independent fair $e_i$.
The contraction coefficient is $(1+\sqrt3)/(2\sqrt2)<1$.
Use [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] on the remaining uniform bits of the smaller
slope, with count gap $|H-r|$. This proves (2). Apply the
short-visit bound separately to the original row and each retained
rounded row. Their log heights are at least $(1-\rho)w+o(w)$,
and the original row is followed for at most $2\rho w$ dates.
Thus (2) preserves both labels and readings with adjustment
$(n,r)$ off the indicated errors.

**Binning.** Partition the interval of $Y=2^w U$ into bins of
length $2^{(\gamma+2\epsilon)n}$, discarding end fragments. For
fixed rounded tuple the row in a bin has length
$D=2^{2\epsilon n+o(w)}$ before taking floors, and its whole
interval has length $2^B$ with $B=w-\gamma n+o(w)$. Compare
independent points of a common bin, averaging uniformly over
bins. Each integer pair has mass $O(2^{-B}/D)$ and displacement
at most $D+1$. For any fixed such displacement, a uniform integer
on the whole octave fails to meet its translate with equal counts
by date $\lfloor\rho w/2\rfloor$ with probability
$O(\sqrt\epsilon)+o(1)$ by [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] on full low-bit blocks
and one remainder. Visits before this date cost exponentially
little for each marginal. Summing the pair estimate over
$O(D)$ shifts shows that replacing the test by its bin average
costs $O(\sqrt\epsilon)+o(1)$ for this tuple. Sum over the
bounded list even when the tuple is selected by the point.

**Separating counts.** At fixed fractional part of $Y$ the
indicator of any rounded tuple is a periodic function of its
integer part as in (1). Subtract its mean over a period. In the
integral against the bin test average this centered function over
all integer translates from zero to
$\lfloor2^{(\gamma+3\epsilon/2)n}\rfloor-1$. This changes the
integral by exponentially little, using the fraction of points
near bin boundaries. On frequencies outside (1), other than zero,
the geometric sum has normalized modulus $O(2^{-\epsilon n/2})$.
The sum in (1) is $o(1)$ uniformly in the fixed fractional part.
Hence the smoothed function has norm $o(1)$ on a period. The
interval contains exponentially many periods. Cauchy–Schwarz
makes the centered contribution $o(1)$. The bin test mean on a
unit grid of fixed fractional part differs from its real mean
by $O(2^{-(\gamma+2\epsilon)n})$ from rounding grid counts.
Integrating the fractional part now gives the independent count
experiment.

Undo the bin averaging at $U'$. To restore a true count $H_i$
for a rounded $r_i$, the two new scales in that row differ by
a factor $3^{|H_i-r_i|}$. Conditioning on the fractional part of
the smaller gives normalized intercept at most one. By [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
within $\lfloor\rho w/2\rfloor$ dates the sites meet with the
needed count adjustment except at cost $O(\tau)+o(1)$. Short
visits are again negligible. Take $w\to\infty$ and then
$\epsilon\downarrow0$, $\tau\downarrow0$, $M\to\infty$ in
that order. This proves the comparison.

## 3. Independent normal fluctuations

Fix $0<\delta<1/2$. Split
$N=(1-\delta)b/\gamma+O_\delta(1)$ dates into a fixed number of
even blocks of nearly equal length, enough that every block
length divided by the corresponding deterministic height
$b-\gamma t$ at its start $t$ lies strictly between $0$ and
$\rho$. At each restart absorb the smallest accumulated power of
three into $w$ so the slopes are odd integers. The marginal block
counts are binomial. Thus the centered partial totals stay
$O_{\Pr}(\sqrt b)$ at these finitely many starts. The actual
height differs from $b-\gamma t$ by $O_{\Pr}(\sqrt b)$, and
the log slopes remain $o(b)$ in probability. The preceding
comparison applies on events of probability tending to one.
Write $A_i$ for total counts minus $N/2$. Then
$$
 \frac{(A_1,A_2)}{\sqrt b}
 \ \Longrightarrow\
 N\left(0,\frac{1-\delta}{4\gamma}\right)^{\otimes2}.
 \tag{3}
$$

Here are details for the fresh block of length $n\asymp_\delta b$.
Fix its fractional part in the count experiment. Reveal bits of
the common integer successively. Each parity sign $S_{i,t}$ at
date $t$ is a known sign times the next fair sign, because the
current slope is odd. Their product $P_t$ is known before that
bit. We claim $\sum_{t<n}P_t/n\to0$ in mean square. For
$t,t+l<n$ with $l\ge\nu b$ for any fixed $\nu>0$, condition
on the $t$ exposed bits. The second state is odd affine in the
first modulo $2^{l+1}$, with slope
$(c_2/c_1)3^{g_t}$ where $g_t$ is the cumulative count
difference from the beginning. Each centered count has marginal
maximal deviation $O_{\Pr}(\sqrt b)$ by the martingale maximal
bound, also within the block. If $c_2/c_1=3^d$, then
$|d+g_t|/\sqrt b\to\infty$ and $|d+g_t|=o(b)$ in probability.
Otherwise the ratio stays outside $3^{\mathbb Z}$.

In either case, for any fixed $K$, equality of this slope with
$3^h$ modulo $2^{l+1}$ for $|h|\le K\sqrt b$ would give, off
events of probability $o(1)$, a nonzero integer divisible by
$2^{l+1}$ of absolute value $2^{o(b)}$ after clearing the odd
denominators. Thus [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]] bounds the conditional mean of
$P_{t+l}$ in absolute value by $o(1)$ in mean, by first taking
$K$ large in its complementary error function. Consequently
$\mathbb E P_t P_{t+l}=o(1)$ uniformly for these lags. The other
terms contribute $O_\delta(\nu)$ in the square average. Send
$\nu$ down to zero.

For completeness, the characteristic function argument for
`lem_shifts_normal_counts` in
`paper/parts/p02_two_starts/shifts_and_residues.tex` works as
follows. For a fixed vector $u$, the conditional characteristic
factor for the centered increments divided by $\sqrt b$ is
$$
 1-\frac{u_1^2+u_2^2+2u_1u_2P_t}{8b}+O_u(b^{-2}) .
$$
This follows by averaging the two possible opposite increments.
Divide the running exponential by the product of these factors.
The quotient is a martingale bounded by a fixed constant as
$N=O(b)$. The product over all blocks converges in probability
to $\exp(-(1-\delta)|u|^2/(8\gamma))$ by the square averages.
The quotient has mean one, proving (3).

## 4. Labels and offsets at the terminal height

At a fresh common point the two terminal log heights are
$$
 v_i=b-\gamma N+\log_2 c_i+\theta A_i .
$$
For fixed $\delta$, $v_i/(\delta b)\to1$ in probability.
To test the product of label indicators first replace $E$ by
$E\cap[1,K]$ as in [the affine comparison](affine_pairs.md).
The resulting tests are bounded marks with finite defects.
On a large fixed box round the scaled $A_i$ to a mesh of
width $\tau$, converting back to integer counts by flooring.
The one-row comparison at the end of Section 2 costs
$O(\tau/\sqrt\delta)+o(1)$ here, using a comparison length
$\lfloor\rho\delta b/2\rfloor$. On these finitely many boxes
(3) replaces the rounded counts by rounded independent normals,
even though the tests vary with $b$. Undo the rounding with
the same estimate, sending $\tau$ down to zero and the box size
to infinity. The marginal normal variance can be changed to
$1/(4\gamma)$ at total variation cost $O(\delta)$ by integrating
the derivative of the normal density in its variance.

Apply `tracks_normal_averages` of
`paper/parts/p02_two_starts/several_tracks.tex` to the first
mark, centered at its natural mean. Its base log height
$b-\gamma N+\log_2 c_1$ divided by $b$ tends to $\delta$.
The $L^2[1,2)$ norm after averaging the shifts
$\theta\lfloor z\sqrt b\rfloor$ against that fixed normal tends
to zero as $\delta\downarrow0$ after taking the upper limit in
$b$. One may replace $b$ in the square root by $\lfloor b\rfloor$
at vanishing cost by the same one-row estimate on bounded $z$.
Independence of the normals and boundedness of the second mark
give the product limit. Tight marginal laws and finite truncation
then give total variation for the original labels.

For a square test keep the readings themselves through Section 3.
By [the estimate for a single reading](affine_pairs.md), each
terminal reading has a representative
$(v_i/\gamma,v_i/(2\gamma))+O_{\Pr}(\sqrt{\delta b})$.
The tightness constant can be fixed before decreasing $\delta$,
since $v_i/(\delta b)\to1$ at each fixed $\delta$. On a common
component, subtract the first reading from the second and add
the prefix adjustments. This gives a representative
$$
 \frac{\log_2(c_2/c_1)}{\gamma}(1,1/2)
       +\frac{A_2-A_1}{\gamma}(\theta,1)
       +O_{\Pr}(\sqrt{\delta b}).
$$
Keep finitely many components carrying arbitrarily high marginal
mass. On one with cycle $(p,q)$ apply $(t,j)\mapsto pj-qt$
to kill the period. On a nonperiodic one take the second coordinate.
The coefficient of $A_2-A_1$ never vanishes since $\theta$ is
irrational. Bound the tight error by $K\sqrt{\delta b}$ outside
an arbitrarily small exceptional set. A hit in a prescribed square
now puts $(A_2-A_1)/\sqrt b$ in one of finitely many moving
intervals of lengths $O_C(K\sqrt\delta)+o(1)$. By (3) the
limiting density is bounded uniformly for $0<\delta<1/2$.
Weak convergence to a continuous law controls interval
probabilities uniformly by convergence of distribution functions.
Choose the list and $K$ first and then let $\delta$ decrease.
This proves the assertion for either rule.
