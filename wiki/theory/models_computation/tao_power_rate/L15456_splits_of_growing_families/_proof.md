---
name: theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof
desc: |
  Control an entire vector of oriented cut widths by counting
  descents at later thresholds. Compare the sum of adjacent
  survival probabilities with endpoint survival.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]].
All fair estimates use a single common stream of low bits
unless otherwise indicated. At time $s$ each representative
has form
$$
 T^s y_i=2^{-s}3^{C_i(s)}n+E_i(s).
$$
Indeed $E_i$ starts at $c_i$ and its update is
$(3^eE_i+e)/2$ for parity $e$. Given the first $s$ bits,
all representatives are affine with integral constants
and slopes $3^{C_i(s)}$ in the unread quotient. Thus
every row has conditionally fair parity, even at bounded
stopping times. At equal counts the site comparison depends
only on the prefix, since the slopes agree. Agreement of
both entries persists. The centered counts $C_i(s)-s/2$
and signed gaps are martingales.

## The pair inputs

In count order a pair has sites $x,3^d x+I$ with count
gap $d\ge0$ and integer $I$. Write $D_u$ for its subsequent
signed gap and $\tau$ for agreement time. Set
$H=|I|/(1+3^d)$. For distinct states write
$L=L_{d,I}=\lim_u\mathbb E|D_u|$ and
$p_u=\Pr(\tau>u)$. Use the fair estimates in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401 §1]]
and `pair_absolute_gap`, `pair_tie_remainder` of
`paper/parts/p02_two_starts/pair_law.tex`, with the
general upper bound of `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
They give
$$
 L\ge1,\quad 0\le L-d\ll\sqrt{\ln(2+H)},\qquad
 p_u\ll (1+d+\sqrt{\ln(2+H)})/\sqrt u .
$$
For $u\ge C\ln(2+H)$, $p_u\ll L/\sqrt u$.
For $d=O(\sqrt u)$ and $\ln(2+|I|)=o(u)$,
$p_u\sim\operatorname{erf}(L/\sqrt u)$.
The identical state has $L=p_u=0$.

## First moments independent of the list size

Let $M_s=N_s-1$ and
$\Sigma_s=\sum_i\sqrt{E_i(s)}$ over representatives.
As in `short_intervals_family` of
`paper/parts/p02_two_starts/short_intervals.tex`, let
$\rho=(1+\sqrt3)/(2\sqrt2)<1$. Given a prefix at $s$,
for $a\ge1$,
$$
 \begin{aligned}
 \mathbb E_s\Sigma_{s+a}&\le\rho^a\Sigma_s+C N_s,\\
 \mathbb E_s M_{s+a}&\ll
 \frac{M_s+W_s+\Sigma_s\mathbf1_{\{M_s>0\}}}{\sqrt a}.
 \end{aligned}                                            \tag{1}
$$
The first bound follows by square-root subadditivity on
each current row, adding at most one per step before
multiplying by the subsequent powers of $\rho$. For the
second sort by adjusted count, breaking ties by index.
Each adjacent edge $e$ with gap $d_e$ has intercept
$I_e=E_{i+1}(s)-3^{d_e}E_i(s)$, and normalized absolute
intercept at most $E_i(s)+E_{i+1}(s)$. The number of
failed edges bounds $M_{s+a}$. Sum the pair bound, using
$\sum_e d_e=W_s$.

For small fixed $\epsilon>0$ then large fixed $a$,
(1) contracts $M_s+\epsilon\Sigma_s$ in conditional
mean by a factor at most $1/2$ plus $O(1+W_s)$. Since
$W_s\le k+s$ and the initial sum is $2^{O(k)}$, iteration
gives a deterministic $s_0=O(k)$ with
$\mathbb E(N_{s_0}+\Sigma_{s_0})\ll k$. Restarting there
gives $\mathbb E M_s\ll k/\sqrt s$ for $s\ge Ck$.
Put $A_s=\mathbb E[\Sigma_s\mathbf1_{\{M_s>0\}}]$.
The one-step drift restricted to multiple states gives
$$
                 A_{s+1}\le\rho A_s+2\mathbb E M_s.
$$
Iterate from $s_0$, bounding the first half of terms
geometrically and using the new bound on the second half,
to get $A_s\ll k/\sqrt s$ for $s\ge Ck$. The absolute
threshold constant can increase from line to line.

The width $W_s$ is a submartingale by convexity. Its
expectation is bounded by the sum of the pair limits
on any fixed spanning tree, so $\ell=\lim_s\mathbb E W_s$
exists. If there are at least two distinct initial rows,
$\ell\ge1$ by any distinct pair. For a prefix at $s$
write $L_e$ for the conditional pair limit on each
adjacent edge. Future range is at most the sum of the
absolute gaps on those edges. Consequently
$$
 0\le\ell-\mathbb E W_s
 \le\mathbb E\sum_e(L_e-d_e)
 \ll\mathbb EM_s+A_s\ll k/\sqrt s.                         \tag{2}
$$
At $s=\lceil Ck\rceil$ the expected largest absolute
centered count increment is $O(\sqrt{k\ln(2N)})$ by
marginal binomial tails. Thus
$0\le\ell-W_0\ll\sqrt{k\ln(2N)}$ and $\ell\ll K$.

Now restart (1) halfway to $s$, using $\mathbb EW\le\ell$
at that time. It gives $\mathbb EM_s\ll\ell/\sqrt s+k/s$.
The restricted drift gives the same bound for $A_s$ by
iteration over the second half. Repeat the two steps.
Since $s\ge Ck$ and $\ell\ge1$ in the nontrivial case,
$$
 \mathbb EM_s+A_s+\mathbb E\sum_e(L_e-d_e)
                     \ll\ell/\sqrt s.                     \tag{3}
$$

## A signed comparison for every cut at once

For fixed $s$ order the surviving classes as before,
restoring all indices of each class. Let $D_e$ be the
union of the classes after edge $e$ in this order. Write
$\mathbf e_D$ for the unit vector of a proper nonempty
upper set, and zero for the empty or full set. At a
later time $t\ge s$ and level $r$, let $b_i$ denote the
bit that the count of class $i$ exceeds $r$, and $D(r)$
the resulting upper set of original indices. Then
$$
 \left\|\mathbf e_{D(r)}
     -\sum_{e=(i,i+1)}(b_{i+1}-b_i)\mathbf e_{D_e}\right\|_1
 \le4\sum_i\mathbf1_{\{b_i>b_{i+1}\}}.                   \tag{4}
$$
For a nondecreasing bit string the two vectors agree.
With $d\ge1$ descents the number of changes is at most
$2d+1$, and $1+(2d+1)\le4d$.

Integrate over the real line and take conditional means.
The signed sum becomes the time-$s$ vector of widths by
the gap martingales. The integral of descents counts
negative parts of the later signed adjacent gaps. Each
has conditional expectation at most $(L_e-d_e)/2$, since
the absolute gap is a submartingale with expected limit
$L_e$. Thus the first norm of the difference of the two
expected width vectors is bounded by
$2\mathbb E\sum_e(L_e-d_e)$ for **every** $t\ge s$.
By (3) this proves existence and the uniform convergence
rate of the weights $c_D$. Their sum is $\ell$. Restricting
a nonconstant upper set to any subfamily and discarding
empty and full restrictions commutes with thresholding,
so the weights satisfy this same rule. On two rows the
sum of the weights is their $L$.

## Second moments

For $s\le Ck$ we have $\mathbb E W_s^2\ll\ell K$.
Indeed $W_s\ll k$ deterministically. Also
$W_s\le W_0+C'\sqrt{k\ln(2kN)}$ outside probability
$O(k^{-3})$ by binomial tails and a union bound, for
large enough $C'$. Use $\mathbb EW_s\le\ell$ inside
these cutoffs. For $a\ge Ck$ and $0\le h\le a$, the
squared difference $(W_{a+h}-W_a)^2$ is bounded by four
times the sum of squared centered increments on the
representatives at $a$ when $M_a>0$, and is zero otherwise.
By (3) its expectation is $O(\ell\sqrt a)$. Sum the
second norms over successive doubling intervals up to
$s$, including the last partial one. This gives
$$
          \mathbb E W_s^2\ll\ell(K+\sqrt s).             \tag{5}
$$

For the additional estimate on $M_s$ suppose $N\ge2$.
Let $P_s=\sum_i E_i(s)^{1/4}$ over representatives.
For $a,j\ge1$, write $m_a=\|M_a\|_2$. The drift applied
to each original representative at $a$, and (1) with
$\sqrt{\ln(2+x)}\ll1+x^{1/4}$ in the pair bound, give
$$
 \begin{aligned}
 \|P_{a+j}\|_2&\le\rho^{j/2}\|P_a\|_2+C(1+m_a),\\
 m_{a+j}^2&\ll j^{-1/2}m_a
                (m_a+\|P_a\|_2+\|W_a\|_2).
 \end{aligned}
$$
The second line uses $M_{a+j}\le M_a$ before conditioning.
These inequalities also hold at $a=0$. For small fixed
$\epsilon$ then large fixed $j$ they contract
$m_a+\epsilon\|P_a\|_2$ by at least a factor two up to
$O(1+\|W_a\|_2)$, using the arithmetic-geometric mean
inequality. Iterating to a sufficiently large constant
times $k$, (5) and $K\gg\sqrt k$ give
$m_a+\|P_a\|_2\ll\sqrt{\ell K}$ there. The same bound
persists by monotonicity of $M_a$ and the first line.

Fix $s\ge Ck$ large enough to have this bound on
$[s/2,s]$. Set $G=\sqrt{\ell K}+\sqrt\ell\,s^{1/4}$
and $z_a=m_a\sqrt s/G$. Then for $s/2\le a<a+j\le s$
$$
                  z_{a+j}^2\ll\sqrt{s/j}\,z_a.
$$
Starting at $s$, work **backwards** with
$j_i=\lfloor s/2^{i+2}\rfloor$, $i=0,1,\ldots$ until
the next length would be zero. Each factor
$O(2^{i/2})$ enters raised to $2^{-i-1}$, giving a
bounded product. The last $z_a\ll\sqrt s$ has exponent
$O(1/s)$. Thus $z_s\ll1$ and
$$
             \mathbb E M_s^2\ll\ell(K/s+1/\sqrt s).
$$
The cut argument uses only (3) and (4). For the survival
estimates only the second moment (5) is needed.

## The remaining gap of a pair

We record a uniform consequence of the fair pair estimates.
Suppose $\ln(2+|I|)=o(u)$ and $d/\sqrt u\to x<\infty$
for a distinct pair. Conditional on $\tau>u$, the variable
$Z_u=|D_u|/\sqrt u$ is tight since
$\mathbb E|D_u|\le L$ and
$p_u\sim\operatorname{erf}(L/\sqrt u)$.
For each $a>0$,
$$
 \mathbb E[\operatorname{erf}(Z_u/\sqrt a)\mid\tau>u]
     =p_{u+\lfloor au\rfloor}/p_u+o(1).                   \tag{6}
$$
Indeed the current normalized intercept has bounded
square-root mean by the drift
`two_paths_common_bits_drift` of the machinery file
above, since its initial logarithm is $o(u)$. Hence it
is at most $u^6$ except with probability $O(u^{-3})$
before conditioning, and $p_u\gg u^{-1/2}$. Restrict
first to scaled gaps in a fixed compact interval. The
new log intercept is $o(u)$ there, so the moving pair
law and the absolute gap bound give the conditional
survival over the next $\lfloor au\rfloor$ steps with
additive error $o(1)$ uniformly. Then enlarge the compact
interval by tightness.

At $x=0$ the ratio in (6) tends to $(1+a)^{-1/2}$.
This gives the limiting tail $\exp(-z^2)$ for $z\ge0$
by direct integration. At $x>0$ the ratio tends to
$\operatorname{erf}(x/\sqrt{1+a})/\operatorname{erf}(x)$.
The limiting density on $z>0$ is
$$
 \frac{e^{-(z-x)^2}-e^{-(z+x)^2}}
                {\sqrt\pi\,\operatorname{erf}(x)} .
$$
Indeed integrate against the odd extension of the error
function and convolve two Gaussian densities. To see
uniqueness, differentiate the transforms in $1/a$ to
obtain the Laplace transforms of the squared variable
weighted by the variable, up to a fixed factor. For
example, after an exponential tilt the latter measures
are finite and their moments under $y\mapsto e^{-y}$
determine them by polynomial approximation. This identifies
the law off zero, with the atom fixed by total mass.
Both limiting laws are continuous with no mass at zero,
so the tail convergence is uniform in the threshold.

## A single surviving edge

For the fair deadline $u=U$ or the integer octave $B=U$
take $s=\lceil\sqrt{kU}\rceil$. Then $s=o(U)$ and
$k=o(s)$. Sort the representatives at $s$ as above, also
forming the pair of first and last representatives if
there are at least two. Give this endpoint pair distance
zero if absent and write $L_*$ for its conditional limit.
In every history
$$
 W_s\le L_*\le\sum_e L_e,\qquad
 \sum_e d_e=W_s.
$$
The upper bound follows by telescoping the future gaps.
Let $\epsilon^2=(K+\sqrt s)/\sqrt U=o(1)$. Equations
(3) and (5) give
$$
 \mathbb E\!\left[\mathbf1_{\{W_s>\epsilon\sqrt U\}}
                   \sum_e L_e\right]
   \le \mathbb EW_s^2/(\epsilon\sqrt U)+O(\ell/\sqrt s)
   =o(\ell).
$$
Every conditional intercept has logarithmic size
$O(k+s)=o(U)$ deterministically by its affine recursion.

For fair bits the conditional edge survival probability
to $u$ is
$2L_e(1+o(1))/\sqrt{\pi u}$ on the retained histories.
It is $O(L_e/\sqrt u)$ on the rest. The same estimates
hold for the endpoints. All errors are uniform by the
sequential pair estimates. Let $Y$ be the number of
surviving adjacent edges and $Y_*$ the endpoint survival
indicator. Since $Y\ge Y_*$ and both expectations equal
$2\ell/\sqrt{\pi u}+o(\ell/\sqrt u)$, we have
$$
       \mathbb E[Y\mathbf1_{\{Y\ge2\}}]
                   \le2\mathbb E(Y-Y_*)=o(\ell/\sqrt u). \tag{7}
$$
Thus except for that total mass, survival gives exactly
two classes separated by a single edge.

The sum of probabilities of surviving edges with
absolute final gap at most $\delta\sqrt u$ is
$O(\delta^2\ell/\sqrt u)+o(\ell/\sqrt u)$ at fixed
$\delta>0$ by (6). For larger gaps a reversed ordering
costs at most
$\mathbb E\sum_e(L_e-d_e)/(2\delta\sqrt u)=o(\ell/\sqrt u)$
by the negative-part bound in (4). Let $\delta$ decrease.
Thus the upper class is the old suffix $D_e$ up to
negligible mass. By (6) the absolute-gap tail on each
retained edge is $\exp(-x^2)+o(1)$ relative to its
survival mass, uniformly in $x\ge0$, with additive
error in the conditional tail. Sum these errors before
normalization. Replace $L_e$ by $d_e$ using (3), and
the expected suffix-width vector by $c_D$ using (4).
This proves the summed tail assertion.

## Passing to permanent agreement on integers

For the integer comparison we specify the pair input,
including why the clock readings are allowed. On an
octave of log height $b$ with the lower row in any
class modulo $3^a$, $a=o(b)$, take $d=o(\sqrt b)$ and
$\ln(2+|I|)=o(b)$ for distinct states. By
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401 §§2–3]]
the probability of permanent disagreement is
$P\sim2L\sqrt{\gamma/(\pi b)}$. We use the comparison
**through its delayed observation**, replacing the
separated-label step as follows.

In the notation of that proof take
$n_0=\lfloor(\lfloor b\rfloor-\lfloor b\rfloor^{.90})/\gamma\rfloor$
and $r=\lfloor\lfloor b\rfloor^{.84}\rfloor$. Visits to $F$
through $n_0+r$ cost $O(b^{-.52})=o(P)$.
The comparison at $n_0+r$ retains sites and counts with
error $O(b^{-.68})$ and the chance of disagreement then
followed by later agreement is $o(P)$. Thus unequal
adjusted labels with eventual agreement cost $o(P)$.
The unnormalized retained histories at $n_0$ have mass
$P+o(P)$. There the comparison continues from
$Y,3^gY+I'$ with $Y$ uniform on an octave of height
$v=b^{.90}+O(b^{.54})$, gap
$b^{.48}\le g\le b^{.53}$ up to rounding of $b$, and
$|I'|/(1+3^g)\le b^{20}$. Persistence may be dropped
there at conditional cost $o(1)$ and neither row can
reach $F$ in the delay. The upper intercept may be
replaced by an independent uniform integer in $[0,3^g)$
at conditional cost $O(b^{-.18})$ by the equal-count
site comparison in that proof, before a visit is possible.
Hence the replacement preserves the readings as well.

This pair is within $O(2^{-v})$ of the floors of
$2^v z,2^v3^g z$ for uniform $z\in[1,2)$. We have
$g/\sqrt v\to\infty$ and $g=o(v^{.61})$. The real
separated-exponent result of
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] gives independent limiting
augmented labels in total variation even at these
coincident shifts. Undoing the known offsets or adding
the clocks accumulated so far preserves the product
law since each reading is uniform given its base label.
All these errors multiply the retained mass before
conditioning on permanent disagreement. This establishes
the pair input without the arithmetic hypothesis of the
label step in L14401.

Now at date $s$ the low $s$ bits of the octave input
are exactly fair. The lower row on an edge with
current exponent $a=C_i(s)\le k+s$ runs through a
translate of an octave of height $B-s+\theta a$ in one
class modulo $3^a$, with $\theta=\log_2 3$. The translation
by $E_i(s)$ costs $2^{-B+O(k+s)}$ in total variation by
counting the endpoints in that class. Every row stays
above $F$ through these $s$ dates. On retained histories
apply the pair input, restoring elapsed times and counts.
On exceptional histories permanent disagreement or unequal
labels requires failure to agree for at least another
$\lfloor B/2\rfloor$ dates, since all sites stay above
$F$ that long. Those next low bits are still exactly fair.
The cost per edge is thus $O(L_e/\sqrt B)$.

Equation (7) now applies with leading constant
$2\sqrt{\gamma/\pi}$ and denominator $\sqrt B$.
The probability of any merging edge with unequal adjusted
labels is $o(\ell/\sqrt B)$ by summation. A unique surviving
edge fixes the unordered split and the labels are constant
on each side except at that cost. When sampling the two
labels we may drop the restriction that other edges
merge since the sum of the extra masses is bounded by
(7). Use the pair product law on the remaining edges,
then (3) and (4) and add the two orientations. This gives
the stated conditional law as well as the error on full
merger. The [[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/words|ordinary word comparison]] and
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/recovery|applications to lifts]] complete the proof.

## Identification for a fixed list

For fixed parameters the probability of at least three
classes at $s$ is $o(s^{-1/2})$ by (7).
By (5) and Cauchy–Schwarz their expected width is $o(1)$.
On exactly two classes the only nonzero unordered width
is the absolute count gap of those two classes, with all
widths zero in case of a tie. Replacing that gap by the
remaining pair limit costs $o(1)$ in first mean by (3).
Thus $c_D+c_{D^c}$ is the limit of the expected remaining
pair distance restricted to exactly that two-block
partition. This is the defining limit in
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_proof|the fixed-family argument]].
