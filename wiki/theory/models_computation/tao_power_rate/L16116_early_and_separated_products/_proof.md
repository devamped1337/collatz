---
name: theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_proof
desc: |
  Keep the survival factor in each dyadic block of
  prefix bits. Erase the residual progression on one
  row, estimate its minimum, and separate phase averages
  from single lags by interval discrepancy.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|L16116]].
The probability inputs below are from
[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof|the proof of L16115]].
We use Section 1 for the fair bound, Sections 2–3
for erasure and bounded visits, and Sections 6–8 for
the asymptotic survival and labels.

## 1. Cutting on survival

At an even shortcut step the value $2^tT^t y$ stays
fixed and at an odd one it updates by $R$. Thus
$$
 R^{J_t(y)}(y)=2^t T^t y .
$$
The bits $b_i(y)=2+L_i(y)-L_{i+1}(y)$ are binary since
$3<R(y)/y\le4$, and $V_i=b_i(x)-b_i(x+1)$. Off $A_r$
the lifts agree from their common count through date $r$
and thereafter, so $D_i=V_i=0$ for $i\ge r$.

Write $C_0=2L/\sqrt\pi$ with $L$ the fair constant of
L16115. For $t\to\infty,\ t\le r$,
$$
 \Pr(A_t)\sim C_0/\sqrt t .                                    \tag{6}
$$
Indeed the event is determined by $t$ bits since at a
tie the two unread slopes coincide. The cost of replacing
them by fair bits is $O(2^t/X)$. For even $t$ use the
fair survivor calculation of L16115 Section 7 with
horizon $t$ and integrand one on surviving paths.
Specifically the last-departure tail there includes
endpoint ties, each fixed departure has strict avoidance
probability $\mathbb E|S_{t/2}|/(t/2)$ to $o(t^{-1/2})$
for a simple walk, and the sum of departure probabilities
is $L$. Stirling or the normal limit with bounded second
moments gives (6). Squeeze odd $t$ by its neighbors.
This argument is on the fair walk before the delayed
record comparison.

Fix $s=\lfloor\delta B\rfloor$ with $0<\delta<1/8$.
Then $A_r\subseteq A_s$ and
$\Pr(A_s)/\Pr(A_r)=O_\delta(1)$. For either row,
$u\ge1$, and $0<\eta<1$ fixed,
$$
 \Pr(A_s,\ |J_s(y)-s/2|>\eta u\sqrt N)
 \ll_\eta s^{-1/2}\exp(-c_\eta u^2)+O(2^s/X).                 \tag{7}
$$
On fair bits split at the dates $s_j=\lfloor s2^{-j}\rfloor$
down to zero. Some block from $s_{j+1}$ to $s_j$ has
absolute centered count above $c\eta u\sqrt N\,2^{-j/4}$,
choosing the absolute $c$ so these thresholds sum to the
given threshold. Keep survival only to $s_{j+1}$.
Conditional on those bits the block parities of either
single row are fair independent bits. By (5) of L16115 and
the binomial bound, the cost of a block is
$$
 O\left(2^{j/2}s^{-1/2}\exp(-c'\eta^2 u^2 2^{j/2})\right),
$$
including the last block with $s_{j+1}=0$. Sum and
transfer the initial bits once. Here and below the
binomial maximal tail up to $l$ fair bits is
$2\exp(-2v^2/l)$ at deviation $v$, by applying the
exponential maximal inequality and
$\cosh(t/2)\le\exp(t^2/8)$.

Given any fixed first $s$ bits of $x$, for either
row put $j=J_s(y)$ and $b=B-s+\theta j$. The site
at $s$ is uniform in one class modulo $3^j$ on
$[2^b,2^{b+1})$ up to a translation of size $O(3^j)$
by the affine expression, including the neighbor shift.
The endpoint cost of dropping the translation is
$O(2^{s-B})$. For any prescribed power $P$ choose
$\delta$ small enough that $j\le s\le\epsilon_P\lfloor b/4\rfloor$
in the trit estimate of L16115. For tests read from
the site and count after $\lfloor b/4\rfloor$ further
steps, we can replace that progression by the full octave
at cost $O_P(B^{-P})$. All earlier sites exceed
$2^{B-s-\lfloor b/4\rfloor}$ on the original row,
exponentially large in $B$. This is a marginal statement
per prefix. We use two separate bounds on bad events.

## 2. The first possible discrepancy

Use (7) with small fixed $\eta$ and
$t=\lfloor N-u\sqrt N\rfloor$. Then
$t-s>\lfloor b/4\rfloor$ even at $u=\sqrt N/2$.
For a retained prefix use the fresh one-row comparison
of L16115 (9) up to $t-s-l$ steps with fixed delay
$l=\lfloor N^{1/4}\rfloor$. In the generated fair walk,
discard the first centered count of absolute value
exceeding $\eta u\sqrt N$, at cost $O(e^{-c_\eta u^2})$.
The height at every remaining date $h$ satisfies
$$
 b-h+\theta J_h^*
 \ge B-\gamma(s+h)-2\theta\eta u\sqrt N
 \ge (\gamma-2\theta\eta)u\sqrt N .
$$
Choose $\eta$ with $2\theta\eta<\gamma/4$ and
$2\eta<1/4$. Thus all comparisons fit and their total
errors cost $O_P(N^{-P})$ by taking enough powers in
(9). The last $l$ steps can lower the log height by at
most $l$. At date $t$ the total count is at least
$t/2-2\eta u\sqrt N-l\ge m-u\sqrt N$ for large $N$.

For clarity, use the event of a site below
$2^{\gamma u\sqrt N/3}$ through $t$ or an insufficient
count at $t$. At each retained comparison no such small
site is possible during the delay, since the site is
at least the interval's lower endpoint times $2^{-l}$
up to rounding. A child before discarding can change
height by at most one. The count at $t$ is read from the
delayed record. This justifies telescoping for the whole
event, without paying a separate Gaussian tail at every
date. For the earlier progression replacement the first
$\lfloor b/4\rfloor$ steps are above the same threshold
by the deterministic lower bound, also on the fresh octave.

On the resulting good event the real log correction
before each required floor is $O(N2^{-\gamma u\sqrt N/3})$
by multiplying the factors $3+1/z$ at odd sites $z$.
The two initial logs differ by $O(1/X)$. A discrepancy
requires some $\log x+\theta i$ to be that close to an
integer. An arc of width $w$ costs $O(w+1/X)$ in an
octave by counting integers. The union over $O(N)$
arcs is negligible even after division by $\Pr(A_r)$.
For all other errors apply (7), the per-prefix bound
on $A_s$, and the bounded ratio from Section 1. This
proves the first part of (1), with an absolute Gaussian
constant since $\eta$ was fixed independently of $P$.

Consequently
$$
 \sum_{r\le i<m}\mathbb E_*|V_i|\ll\sqrt N,\qquad
 \sum_{r\le i<m}(m-i)\mathbb E_*|V_i|\ll N                     \tag{8}
$$
by summing the Gaussian bound for either adjacent
$D$ and allowing the last $O(\sqrt N)$ dates trivially.
Multiplication by (6) gives the second part of (1),
including any additional $C\sqrt N$ dates.

## 3. The minimum and what the low bits reveal

On a fresh octave of height $b$ the global minimum is
tight and its first odd count is $b/(2\gamma)+O_{\Pr}(\sqrt b)$.
Indeed Section 3 of L16115 gives a bounded visit near
that count with arbitrarily high probability and excludes
earlier visits below any fixed cutoff outside the required
tolerance. From each of the finitely many small sites
the first minimum of its own future takes finite time.
This needs no computable bound on these times. The global
minimum either occurs earlier at a bounded site or by
the end of that extra time. The same argument controls
the shortcut date.

Use the progression replacement in Section 1 with a fixed
power, say four. When the delayed tail has minimum at
most a fixed $K$, no earlier site could be that small.
Thus bounded minima and their counts transfer. On $A_s$
the centering changes by
$$
 j+b/(2\gamma)-B/(2\gamma)=(j-s/2)/\gamma
$$
which is tight on the scale $\sqrt N$ by (7). Transfer
the exceptional probabilities to $A_r$ by the bounded
ratio. This proves the minimum assertions of (2).
On a periodic row its first odd count $e$ at cycle
entry is also $m+O_{\Pr_*}(\sqrt N)$. If entry is before
the minimum, that minimum is cyclic and the extra wait
is at most one lap. Otherwise the remaining time to entry
is bounded on each fixed finite set of periodic minima.
All type-specific bounds concern the probability of the
joint event of that type and an error.

For any fixed $K$ the truncated minimum, using a separate
symbol above $K$, is invariant off $\{1,\ldots,K\}$.
L16115 gives limiting frequencies, hence common limiting
means of any bounded function on this finite alphabet for
both rows, uniformly over prefixes. Indeed after replacement
the octave heights tend to infinity uniformly. For the
difference $S_K$ of the two evaluations, $S_K=0$ off
$A_r$ since no site through $r$ can be small. As $A_s$
is determined by $\mathcal P$,
$$
 \mathbb E_*|\mathbb E_*(S_K\mid\mathcal P)|
 =\frac{\mathbb E|\mathbb E(S_K\mid\mathcal P)|}{\Pr(A_r)}
 \le \frac{\Pr(A_s)}{\Pr(A_r)}
       \sup_{\text{prefix}}|\mathbb E(S_K\mid\text{prefix})|
 =o(1).
$$
Use tightness to remove the truncation uniformly at norm
one. Since $f(y)=f(z(y))$ and $0\le f\le 2-\theta$, this
also handles $S$.

## 4. Uniform interval bounds

A distinct segment of a shortcut path has total odd log
correction from sites above $K$ bounded by $O(K^{-\epsilon})$
for some absolute $\epsilon>0$. In a shell
$[2^l,2^{l+1})$ omit the last $l$ positions of the
segment. There are $O(2^l e^{-c l})$ possible sites
with more than $3l/5$ odd steps in the next $l$, by
the parity bijection. All other images at distance $l$
are distinct and bounded by
$2\cdot3^{3l/5}+(3/2)^l$, by iterating the affine formula.
Multiply these counts including the omissions by $O(2^{-l})$
and sum the geometric tails, using $3^{3/5}<2$.

For arbitrary positive starts $y_1,y_2$, let $e_i$ be the
first odd count at cycle entry, infinity on escape.
At each integer $j\ge0$ put
$$
 U_j=f(y_2)\mathbf1_{\{j\ge e_2\}}
       -f(y_1)\mathbf1_{\{j\ge e_1\}} .
$$
Take $V_j=b_j(y_1)-b_j(y_2)$. For any finite interval
$J$ of nonnegative integers,
$$
 \left|\sum_{j\in J}(V_j-U_j)\right|\ll1                       \tag{9}
$$
with an absolute constant. In fact
$$
 F_i(y)=\log(R^i(y)/(3^i y))
       =\sum_{j<i}\log(1+1/(3v_j(y))),
$$
where $v_j(y)$ is the odd part of $R^j(y)$. Before cycle
entry the total is bounded by the distinct segment estimate,
also on any escaping prefix. A full lap adds
$p-\theta q=q f(y)$ by the lift identity. A partial lap
and its expected linear contribution are each bounded by
the distinct lap total. Subtract the two log expressions
and telescope floors to prove (9). For neighbors the
entry estimates in Section 3 and $|D_0|\le1$ give the
remaining bound of (2).

For $Q(h,W)$ replace the second factor by $U$ at total
cost $O(1/W)$ by (9). Now interchange the sums. For a
fixed second index $k$ the first indices form the interval
from $\max(r,k-h-W+1)$ through $k-h$, if nonempty.
Thus replacing the first factor costs another $O(1/W)$.
On our sample $U_i$ differs from $S\mathbf1_{\{i\ge m\}}$
in $O_{\Pr_*}(\sqrt N)$ positions through $N$, by the
entry estimates. Each position occurs at most $W$ times
in either factor. Counting the remaining positions and
rounding $m$ proves (4) with common errors.

## 5. The separation threshold

Since $S=0$ on every finite counted meeting, (1)–(2)
of L16115 and (6) give
$$
 \mathbb E_* S^2
 =\frac{\Pr(\tau=\infty)}{\Pr(A_r)}
           \mathbb E(S^2\mid\tau=\infty)
 \longrightarrow \sqrt{\gamma/8}\,2\operatorname{Var}(f).
$$
Here $\tau$ is the first counted meeting. Apply the
label law first to a finite list of components, then
increase it using total mass one and boundedness.
The component of one has $f=2-\theta$. On any other
periodic component the geometric mean of $3+1/v$ over
odd sites is strictly less than four. On escape $f=0$.
All components have positive mass, proving the zero
criterion. In (4) boundedness converts convergence of
the error in probability to convergence in mean when
$W\to\infty$. Writing $j/N=(W/N)(j/W)$ shows that the
deterministic average is a Riemann sum on the unit interval,
with integrands converging uniformly under the stated limits
of $h/N,W/N$. At $w=0$ the limiting integrand is constant.
For $h=0,W=N$ its integral is the area of a right triangle
with legs $1/2$.

For $b/\sqrt N\to\infty$ the expected absolute cost in
$W_h$ of terms with earlier date $i<m$ is
$O(b\sqrt N+N)$ by (8), since at most $b+m-i$ later
dates are available. With both indices at least $m$,
the sum before averaging is
$$
 2\sum_{i=m}^{m+b-1} V_i(D_N-D_{i+h}).
$$
Using (2) replace the parentheses by $S(m+b-i)$ at
cost $O_{\Pr_*}(b\sqrt N)$. The remaining weighted sum
of $V_i$ is $\sum_{t=1}^b(D_{m+t}-D_m)$, equal to
$S b(b+1)/2+O_{\Pr_*}(b\sqrt N)$. After dividing by
$b(b+1)$ the original late sum is bounded by one, so
the difference from $S^2$ tends to zero also in mean.
This proves the first part of (3). For $b\le0$ there
are at most $(m+b-i)_+$ later dates at each earlier
index. Sum (1) with two spare powers and the trivial
last-window bound. In detail, with $j=m-i\ge -b$,
the Gaussian part is bounded by a constant times
$\sum_{j\ge-b}j\exp(-a' j^2/N)\ll N\exp(-a'b^2/(2N))$
for some absolute $a'>0$. This proves (3).

## 6. Exact lags and random late dates

From the first minimum $z$ onward the bits are exactly
$b_{i-k}(z)$ at counts $i\ge k$ by the lift identity.
They are eventually periodic for any periodic continuation.
For escape define $F_\infty(z)$ by the convergent correction
series of Section 4. The bit agrees with
$$
 \mathbf1_{\{\{\theta i+\log z-\theta k+F_\infty(z)\}<2-\theta\}}
$$
outside an arbitrarily small upper fraction of late dates.
Indeed the floors use the two successive partial corrections,
which approach this same value. A discrepancy requires the
phase to lie in arbitrarily small neighborhoods of zero
or $2-\theta$. Irrational rotation counts any arc up to
$o(l)$ over $l$ consecutive dates, uniformly in phase and
arc. For a proof, the average of each nonconstant character
tends uniformly to zero by a geometric sum. Approximate arcs
from above and below by continuous functions on a fixed mesh,
then by trigonometric polynomials, and refine the mesh.
This applies also on each fixed arithmetic progression.

Thus each pair has a limiting distribution of $V_i$ in
time and a limiting mean $\Lambda_h$ of $V_i V_{i+h}$.
Read two periodic rows over their common period, a mixed
pair by rotation on each residue of the period, and two
escaping rows by intersecting arcs of one rotation.
The same calculation applies to the shifted bits in the
product, using translated arcs and periodic residues.
For bounded minima, on any block of length at least
$\epsilon N$ starting at least $\epsilon N$ beyond both
minimum counts the errors in these time averages tend to
zero uniformly in the two counts and in $h\ge0$. There
are finitely many possible tails and a bounded number
of arc boundaries for each calculation. This proves the
uniformity even for the moving phase translations.

By (1) both bits agree through $(1/2-\epsilon)N$
outside vanishing conditional probability, in the sense
that every $V_i$ there vanishes, using $D_{i+1}$ too.
Lose $O(\epsilon N)$ dates around $m$. On the remaining
late overlap, (2) gives the required margin beyond both
minima with arbitrarily high probability by fixing a
large cutoff for the minima. Discard overlaps shorter
than $\epsilon N$. Applying the uniform averages, then
letting $\epsilon$ decrease and using boundedness, gives
(5).

The time law of $V_i$ depends only on $\mathcal M$ and
has mean $S$ by (9). For the late date experiment, on
each fixed rectangle of positive rescaled side lengths
in the allowed square the two index averages of any
two value indicators factor for a given start. Each
converges in mean to its time frequency by the previous
estimates. Approximate the separated region by a fixed
grid of such rectangles and refine the grid. The boundary
has area zero and the region has area $(1-\alpha-\rho)^2>0$.
Thus given the start the law differs in mean total variation
from the product of the two time laws by $o(1)$. Conditioning
on $\mathcal M$ preserves that bound by convexity, since the
time law is already measurable there. Taking marginals and
using the triangle inequality proves the final assertions.
