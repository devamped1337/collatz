---
name: theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/_proof
desc: |
  Compare changes between neighboring counts with a change
  between the two extremes. Expand a reflected transition
  after a short initial portion of the surviving paths. A
  delayed restart keeps the time and site errors below the
  probability of disagreement.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/_proof

***

Use the notation and inputs of
[[theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/_index|L16148]].
All pair estimates below are uniform along sequences in the
specified ranges. Events of probability $o(1)$ before conditioning
will need separate bounds.

## 1. The list at the sorting date

After $k\le b$ steps each site has the form
$$
              3^j2^{-k}x+u,\qquad j=J_k,\quad u\ge0 .
$$
The initial $u$ is the offset. Each parity $\xi$ updates it
to $(3^\xi u+\xi)/2$. Counts, offsets and equality of states
depend only on the low $k$ bits of $x$. When these are fixed,
the coefficient of the unread integer is $3^j$, so the next
parity of each path is fair given the common past, for $k<b$.
Keep one representative of each state. Denote their number,
count range and sum of $\sqrt u$ by $N_k,R_k,\Sigma_k$.

For $k+i\le b$, $i>0$, write $\mathbb E_k$ for expectation given
the prefix. We have
$$
 \begin{aligned}
 \mathbb E_k\Sigma_{k+i}&\le\kappa^i\Sigma_k+O(N_k),
       &\kappa&=(1+\sqrt3)/(2\sqrt2)<1,\\
 \mathbb E_k(N_{k+i}-1)&\ll(N_k+R_k+\Sigma_k)/\sqrt i .
 \end{aligned}                                                       \tag{5}
$$
Indeed square roots contract in mean up to a bounded additive
term per representative, and mergers reduce the sum. For the
second inequality order by count. Adjacent sites are of the form
$y,3^d y+A$ with
$$
        d=j_2-j_1\ge0,\qquad A=u_2-3^d u_1\in\mathbb Z .
$$
Use L14135 with $i$ fair bits of $y$, initial counts $0,d$.
Failure to agree in site and adjusted count has probability
$$
 \ll\frac{1+d+\sqrt{\ln(2+|A|/(1+3^d))}}{\sqrt i}.                    \tag{6}
$$
The numerator is $O(1+d+\sqrt{u_1}+\sqrt{u_2})$. Each class
after the first requires at least one change along this list
and the $d$ sum to $R_k$. This proves (5).

Choose small fixed $\delta>0$ and then a large fixed block
length $i$ in (5). The conditional mean of $N+\delta\Sigma$
after one block is bounded by half its present value plus
$O(1+R_k)$. Since $R_k\le k$ and initially $N+\Sigma\le
2^{O(L)}$, iteration gives $\mathbb E(N_m+\Sigma_m)\ll L$
at $m=\lceil cL\rceil$ for every sufficiently large fixed $c$.
A partial block is harmless by monotonicity of $N$ and
the first bound in (5). Apply (5) to $t-m$ to get
$$
        \mathbb E N_t\ll1+L^{1/4},\qquad \mathbb E\Sigma_t\ll L.     \tag{7}
$$

Take $c>1/(1-\theta p_*)$ large enough above. Use L16096(e)
at $m$, possible since $m\le b$. Let $\Delta$ be the maximum
over the window of $|J_t-J_m-(t-m)/2|$. Conditional binomial
tails and one representative per state give
$$
 \Pr(\Delta>r)\le\min\{1,2\mathbb E N_m\,e^{-2r^2/(t-m)}\},
 \qquad \mathbb E\Delta\ll\sqrt{t\ln(2+L)}=o(L).
$$
Thus the support of $(J_t-t/2)/L$ converges in Hausdorff
distance in probability to $[z_-,z_+]$. The coordinate of $x$
tends to zero by the single binomial bound. Moreover
$R_t/L\to w$ in $L^1$ since $R_m/L$ is bounded and
$|R_t-R_m|\le2\Delta$.

At any fixed interior coordinate $z$ and tolerance $\epsilon>0$,
with probability tending to one a single $t$-class within
$\epsilon$ has mass at least $2^{-L(I(z)+\epsilon)}$, by
L16096(e) with smaller tolerance and persistence. For a closed
tail with interior endpoint $z$ away from zero and extending
away from zero, the total mass is at most
$2^{-L(I(z)-\epsilon)}$ with probability tending to one.
Apply the closed bound there at $m$ with endpoint moved slightly
toward zero and use $\Delta/L\to0$. Indeed $z(p)$ increases
and $I$ decreases to zero then increases. The numerator of
the derivative of $I(z(p))$ with denominator $(1-\theta p)^2$
is $-(1-\theta p)H'(p)+\theta(1-H(p))$, strictly increasing
through zero at $1/2$.

## 2. Relative errors and the cut

For two distinct representatives at $t$ ordered as in §1,
let $P$ be the limiting expected absolute difference of
adjusted counts on common fair bits, starting with $0,d$ at
$y,3^d y+A$. Let $\tau$ denote the first agreement of both site
and adjusted count. By L14401, proof §1, equivalently
`pair_absolute_gap` in `paper/parts/p02_two_starts/pair_law.tex`,
$$
 \max(1,d)\le P\le d+O\!\left(\sqrt{\ln(2+|A|/(1+3^d))}\right),
 \qquad \Pr_{\rm fair}(\tau>n)\sim\operatorname{erf}(P/\sqrt n)     \tag{8}
$$
for $d=O(\sqrt n)$ and $\ln(2+|A|)=o(n)$ in the asymptotic.
Here $\operatorname{erf}(z)=2\pi^{-1/2}\int_0^z e^{-u^2}\,du$.
The sum over neighbors of the logarithmic correction in (8)
has mean
$$
 \ll\mathbb E\left(N_t+\sum u^{1/4}\right)
 \le\mathbb E N_t+\sqrt{\mathbb E N_t\,\mathbb E\Sigma_t}=o(L)
$$
by (7), since $|A|/(1+3^d)\le u_1+u_2$. The same upper bound
applies to one selected pair. In particular $\sum P/L\to w$
in $L^1$ over neighbors.

Here is the uncolored prefix estimate (10) of L15498, relative
estimates §1, with the comparison specified for later use. For
$d\le2wL$, conditionally on the prefix, the probability these
two representatives have different $s$-classes is
$$
                         (1+o(1))\frac{2P}{\sqrt{\pi a b}} .         \tag{9}
$$
Indeed $|A|,u_1,u_2\le2^{O(t+L)}$, so $P=o(\sqrt b)$.
The first site is uniform in one residue modulo $3^{j_1}$
on the octave of log height $B=b-t+\theta j_1$ translated
by $u_1$. Dropping the translation and keeping the residue
costs $2^{-b+O(t+L)}$ in total variation. Here $B\sim b$,
$j_1=o(b)$. For permanence apply the octave estimate of L14401,
proof Sections 2–3. For $\alpha<1$ use (8) on the actual $s-t$ unread
bits.

For the delayed comparison put
$$
 B_0=\lfloor B\rfloor,\qquad
 n=\lfloor(B_0-B_0^{0.90})/\gamma\rfloor,\qquad
 r=\lfloor B_0^{0.84}\rfloor .
$$
Use L14401, proof §2 (`pair_long_intercept` in `pair_law.tex`).
For $B_0/2\le l\le n$, the law tested on the two states at
$l+r$ after the prefix and any deterministic future can be
replaced at cost $O(b^{-0.68})$ in bounded tests as follows.
Run fair bits to $l$, with adjusted counts $p_i(l)$ and gap
$g=|p_2(l)-p_1(l)|$. In increasing count order restart at
$$
 Y,\ 3^gY+A_l,\qquad W=B-l+\theta\min_i p_i(l),                       \tag{10}
$$
where $Y$ is uniform on the integer octave at log height $W$,
$A_l$ is the current affine intercept, and counts are retained.
Run $r$ steps before testing. Except on discarded fair histories
of mass $O(b^{-9})$, the counts differ from their initial values
plus $l/2$ by at most $B_0^{0.54}$ and
$|A_l|/(1+3^g)\le B_0^{20}$. In particular $W\ge B_0^{0.90}/2$,
so the $r$ further low bits are fair up to $O(2^{r-W})$.
All hypotheses hold since $d=o(\sqrt b)$ and $\ln(2+|A|)=o(b)$.

For $1\le\alpha<1/\gamma$ use $l=s-t-r$, eventually in this
range. The error is $o(P/\sqrt b)$ even at $P=1$. Now (8)
at $s-t$ gives (9). For $\alpha\ge1/\gamma$ squeeze between
permanence and an earlier ratio increasing to $1/\gamma$.
This derivation uses no label comparison.

For arbitrary $d$ take (6) at a small fixed multiple of $b$
unread bits before $s$. Thus on any prefix event of probability
$o(1)$ the expected number of neighboring changes restricted to
that event is $o(L/\sqrt b)$, by the correction sum, (7) and
$L^1$ convergence of $R_t/L$. In particular we may discard
$R_t>2wL$. The same reasoning applies to a selected pair.

Summing (9) gives an expected number of changes asymptotic to
(1). The probability the extremes disagree has the same
asymptotic by (9) and the single correction estimate, counting
zero for a singleton. These quantities bound $\Pr(E_s)$ above
and below. Hence (1) holds, and multiple changes cost
$o(L/\sqrt b)$. Prefix events of probability $o(1)$ remain
negligible conditionally since $E_s$ requires a change.

Choose representatives nearest any fixed finite grid of interior
coordinates, appending the extremes. For two distinct grid points
the probability of disagreement divided by $\Pr(E_s)$ tends to
their distance divided by $w$ by (9) and §1. On a single change
this tests exactly whether it lies between them. The maximum
spacing of all coordinates tends to zero conditionally by support
convergence. Thus either bordering coordinate tends to the same
uniform cut. Away from zero and the two ends, enclose the cut
between grid points. The outside mass lies in the closed tail
starting at the nearer-to-zero grid point, up to an arbitrarily
small enlargement. It includes the single large class supplied
in §1 at the next grid point strictly beyond the enclosure, taking
the tolerance smaller than the mesh. The latter also bounds
$G_s$ below. Let mesh and tolerance tend to zero by continuity
of $I$, then shrink the excluded neighborhoods, which have
arbitrarily small limiting probability. This proves (2).

## 3. Two counts given survival

We only need pairs selected at distinct limiting coordinates.
Along such good prefixes
$$
 d/L\to c_0>0,\quad j_i-t/2=O(L),\quad
 \ln(2+|A|)=O(t+L)=o(L^2),\quad P=d+o(d).                            \tag{11}
$$
Suitable prefix sets of probability tending to one follow from
§1 by taking the coordinate errors to zero sufficiently slowly.

Use common fair bits through $n\sim b/\gamma$. For $0\le k\le n$
put $D_k'=p_2(k)-p_1(k)$ and $X_i(k)=2(p_i(k)-k/2)/\sqrt n$.
We prove that given $\tau>n$, $(X_1(n),X_2(n))$ in original
index order has limit (3).

Fix $0<\epsilon<1/2$ and $h_0=\lfloor\epsilon n\rfloor$.
By (6) and (11), $\Pr(\tau>k)\ll d/\sqrt k$ for $k>0$.
Writing $X=X(h_0)$ gives
$$
 \mathbb E\big[\mathbf 1_{\{\tau>h_0\}}|X|^2\big]
                   \ll\frac{d^2+d\sqrt{h_0}}n .                     \tag{12}
$$
For each path split the centered count into its initial value,
the first step and increments on $[k,\min(2k,h_0)]$ for positive
powers of two starting at $k=1$. After multiplication by the
survival indicator, an increment has $L^2$ norm at most
$\sqrt{k\Pr(\tau>k)}/2$ by conditioning at $k$ and using the
fair marginal. Sum the geometric bound on norms and rescale.

At $h_0$ the square root of the normalized intercept magnitude
has mean $O(1)$ by the drift bound of L14401, proof §1,
$$
 \mathbb E\sqrt{|A_{h_0}|/(1+3^{|D_{h_0}'|})}
       \ll 1+\kappa_0^{h_0}\sqrt{|A|/(1+3^d)},\qquad 0<\kappa_0<1.
$$
Discard values above $n^3$ at cost $O(n^{-3})$. On compact
sets of $X$ the restarted gap is $O(\sqrt n)$, so
$\ln(2+|A_{h_0}|)=o(n)$ there.

For a bounded continuous test of both terminal positions times
the indicator of survival, the remaining experiment on surviving
histories converges uniformly on these compact sets to two
independent Brownian motions from $X$, killed on meeting, over
time $s'=1-\epsilon$. Here are the details. In count order the
upper start may first be replaced by the pure multiple of the
lower, with the same adjusted count. By (6) applied to the two
upper versions at equal counts, their terminal states coincide
except with probability $o(1)$, since the upper multiple has
fair low bits. For the pure pair use `tracks_coalescing_rows`
in `paper/parts/p02_two_starts/several_tracks.tex`. Take
$N\sim\gamma n$, length $n-h_0$, both rows $(1)$, and exponents
$0,|D_{h_0}'|$. The common factor $3^{\lceil N^{2/3}\rceil}$
permutes binary residues. Add the initial lower coordinate to
both paths. Along every convergent sequence of starting
positions the terminal law is thus that of standard Brownian
motions moving independently until contact and together
afterwards. One can fix the ordering along a subsequence.
The probability of distinct terminal states tends by L14135
to $\operatorname{erf}(|X_2-X_1|/(2\sqrt{s'}))$ evaluated
at the limit, exactly the Brownian nonmeeting probability by
reflection at variance rate two. In any joint weak limit with
the agreement indicator, agreement requires equal positions
and accounts for their full tie probability. Restriction to
survival therefore gives the killed transition, even for a
coincident limiting start. Compactness gives uniformity.

The comparison error is multiplied by
$\Pr(\tau>h_0)\ll_\epsilon d/\sqrt n$. Outside compact sets
(12) makes the discarded mass arbitrarily small in these same
units. Consequently the surviving test mean equals the expected
killed test from $X$ on $\tau>h_0$ up to $o_\epsilon(d/\sqrt n)$.

For $x_1<x_2$ the killed test for a bounded continuous $f_0$ is
$$
 \int_{u<v} f_0(u,v)
 \left[g_{s'}(u-x_1)g_{s'}(v-x_2)
      -g_{s'}(v-x_1)g_{s'}(u-x_2)\right]\,du\,dv ,
$$
where $g_s$ is the centered normal density of variance $s$.
Exchanging the two paths after first contact gives the subtracted
term by reflection. For reversed starting order exchange indices,
including those of the test. At the origin the displayed integral
has expansion
$$
  (x_2-x_1)\int_{u<v} f_0(u,v)
       \frac{v-u}{s'}g_{s'}(u)g_{s'}(v)\,du\,dv+O_{f_0}(|x|^2).
$$
The remainder bound holds globally since the second derivatives
in the starting positions have bounded absolute integral uniformly
for $1/2\le s'\le1$.

The signed count gap is a martingale zero after agreement.
Hence $\mathbb E D_{h_0}'=d$ and
$d\le\mathbb E|D_{h_0}'|\le P=d+o(d)$ by (8) and convexity.
The positive part of $X_2-X_1$ therefore has mean
$(2d+o(d))/\sqrt n$, the negative part $o(d/\sqrt n)$,
unchanged on restricting to survival at $h_0$. By (12) the
remainder divided by $d/\sqrt n$ is $O_{f_0}(\sqrt\epsilon)+o(1)$.
Divide by $\Pr(\tau>n)\sim2d/\sqrt{\pi n}$ from (8), then
send $\epsilon$ to zero. This gives (3) in index order.
For $m'=(u+v)/2$, $r'=v-u>0$ the density factors as
$\pi^{-1/2}e^{-(m')^2}(r'/2)e^{-(r')^2/4}$, giving the gap tail.

## 4. Agreement before a record

Put $D=\{y:h(y)=0\}$. The minimum exists since $T^jy\ge1$.
Its earliest time is the first entry into $D$, since minimizing
from any date through $h(y)$ gives the same earliest site at
the remaining time. Let $F'$ include $F$ and all defects of $f$,
with $F'$ finite. For (b) alone take $F'=\varnothing$.
Write $S=D\cup F'$. The first entry site $Q$ in $S$ determines
$\Lambda$, first site in $F$ including a miss, and the mark,
by following the orbit from $Q$. It also determines the delays
from entry until the two observations, including a possible
infinite delay for $F$. The delay to the minimum is bounded by
$\max_{y\in F'}h(y)$, using zero for an empty set.

We need two elementary estimates about $D$, as in `label_facts`
of `paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
For a random initial site at least $2^{H_0-O(1)}$ with the low
$q=\lfloor3H_0/4\rfloor$ bits fair to exponentially small error,
the probability of a visit to $S$ by $0.55H_0$ is exponentially
small in $H_0$. Indeed for all $j\le0.55H_0$ the suffixes to
$q$ satisfy
$$
       (q-j)-\theta(J_q-J_j)\ge(q-j)/8
$$
except at that cost, by binomial tails and $\gamma>1/8$.
For uniform input bits the parity string is fair by the
bit bijection of §1. Total variation bounds the remaining error.
The affine additive term through $q-j$ steps is at most $2^{q-j}$
by iteration. Relative to the site at $j$ this is at most
$2^{q-H_0+O(1)}$. Even after multiplying by $2^{(q-j)/16}$,
the affine bound makes the tilted value at $q$ strictly smaller
than at $j$. Heights exclude $F'$. Applying this to uniform
dyadic octaves and summing gives
$\#(S\cap[1,X])\ll X^{1-\eta}$ for some $\eta>0$.
The same early estimate for each window start, with $H_0=b$,
and a union over $2^L$ offsets exclude visits through $t$
except at cost $2^{-\Omega(b)}$. Even for a specified prefix
this bound stays exponential after multiplication by $2^t$.

For any pair at $t$ with $d\le2wL$, use $B_0,n,r$ of §2 for
this pair. Conditional on the prefix, counting dates from $t$,
$$
 \begin{aligned}
  \Pr(n+r<\tau<\infty)&=o(P/\sqrt b),\\
  \Pr(\text{either path hits }S\text{ by }n+r)&=O(b^{-0.52}).
 \end{aligned}                                                        \tag{13}
$$
The first line follows by (10) at $l=n$ and (8), subtracting
(9) for permanence. For the second, both sites start above
$2^{B_0-O(1)}$ and have the requisite low bits with exponentially
small error by counting in progressions of odd stride
$3^{j_i}=2^{o(b)}$. Thus the early bound applies through
$\lceil B_0/2\rceil+r$.

Observe later at $l+r$ in steps of at most $r$, starting at
$\lceil B_0/2\rceil+r$ and including $n+r$. A visit in the
preceding $r$ steps requires the observed site to belong to
$\bigcup_{j=0}^r T^j(S)$. Test this set using (10). There
$g=O(b^{0.54})$, so each observed site is at most
$2^{W+O(r+b^{0.54})}$ by $Tz\le2z$. Each possible precursor
in at most $r$ steps is at most $2^r$ times that bound. By
sparsity the number of eligible observed sites is therefore
$$
             \ll(r+1)2^{(1-\eta)(W+O(r+b^{0.54}))}.
$$
There are at most $2^r$ preimages per observation at the
restart and both restarted sites are injective functions of
$Y$. Since $r=o(W)$, this costs $2^{-\Omega(W)}$ on retained
histories. Sum the comparison error $O(b^{-0.68})$ over
$O(b^{0.16})$ observations to prove (13).

On $R_t\le2wL$ sum (13) over neighbors. By (7) and §2 the
cost is $o(L/\sqrt b)$. Except on that error and the early
prefix error, every agreeing neighboring pair agrees by its
own $n+r$, before either record. Entries already together at
$t$ also have identical records. Thus exact dates, sites and
marks coincide within each side on the single cut. On
$R_t>2wL$, separation costs $o(L/\sqrt b)$ by §2. For variation
on these prefixes, different marks require a change of state
class already by $\lfloor b/3\rfloor$, because no path can yet
have reached a finite defect by $Tz\ge z/2$. The same bound
from §2 applies. In particular the probability of mark variation
on full permanent agreement is $o(L/\sqrt b)$.

## 5. The two times and labels on the integers

Fix good prefixes and a selected pair as in (11). Test the
normalized first entry dates into $S$ and, for (c), the entry
sites, restricted to permanent disagreement. By (13) we may
require only disagreement at $n+r$ and read entries from there,
adding elapsed time. The cost in bounded tests before conditioning
is $o(P/\sqrt b)$. Use (10) at $l=n$ at further cost
$O(b^{-0.68})=o(P/\sqrt b)$. Agreement at $n$ on fair histories
forces agreement also in the restarted experiment. On survival
at $n$ we may drop the later disagreement test, since the fair
survival probabilities at $n$ and $n+r$ are asymptotically equal
by (8), the next $r$ bits at restart being fair to exponentially
small error. We may also read entries from the restart itself
by the early bound of §4 at height $W$ for each path. These
changes together cost $o(P/\sqrt b)$.

Fair survival at $n$ has probability asymptotic to (9) for
permanence. By §3 we can now restrict to bounded scaled positions
with $p_2(n)-p_1(n)=g$ between $\delta\sqrt b$ and $M\sqrt b$,
losing arbitrarily little conditional mass as the bounds expand
and $\delta\downarrow0$. Then
$$
        W=B_0^{0.90}+O(\sqrt b),\qquad
        W_i=B-n+\theta p_i(n),\qquad W_1=W,\quad W_2=W+\theta g .
$$
In (10) replace $A_n$ by an independent uniform integer $R$
from $0$ through $3^g-1$. For each fixed $R$ the two versions
of the upper site agree by $\lfloor W/3\rfloor$ except at cost
$$
              O\left(\sqrt{(1+g+\ln b)/W}\right)=o(1)
$$
using (6) with zero count gap, $|A_n|\le(1+3^g)b^{21}$ and
the low bits of $Y$. Both avoid $S$ this long with probability
tending to one by §4. Hence the exact entry records are
preserved at this cost. The resulting pair $(Y,3^gY+R)$ has
law within $O(2^{-W})$ in total variation of
$$
                  (\lfloor2^W z\rfloor,\lfloor2^W3^g z\rfloor)
              \quad\text{for uniform real }1\le z<2 ,
$$
by removing the two incomplete endpoint cells.

In each marginal the minimum date from restart is
$W_i/\gamma+O_{\Pr}(\sqrt W)$ by L14131, subtracting the two
octave endpoint counts. The first entry into $S$ differs by
a bounded amount. Since $\sqrt W=o(\sqrt b)$, the normalized
entry date on track $i$ agrees up to $o_{\Pr}(1)$ with
$$
 U_b(t+n+W_i/\gamma)
 =\frac{2\sqrt\gamma}{\sqrt b}
      \big(j_1-t/2+p_i(n)-n/2\big)
 =X_i(n)+o(1).
$$
The equality uses $B=b-t+\theta j_1$, the last estimate (11)
and $n\sim b/\gamma$. In particular the full $t$ has canceled
even when $t$ exceeds $\sqrt b$. This already proves the
selected pair time law for (b).

For (c), first truncate $D$ at a fixed $K$ and use first sites
in $S_K=F'\cup(D\cap[1,K])$, with misses. Their marginal laws
converge by L14130. Using $S_K$ in place of $S$ can cost at
most the probability $\Lambda>K$ for each path, since the
first entry into $D$ is the minimum. That bound vanishes in
the successive limits by L14130, both for natural averages and
for octaves. This proves existence in total variation of the
natural law of $Q$ and hence of $\nu$.

Apply `lem_separated_scales` in
`paper/parts/p02_two_starts/shifts_and_residues.tex` to the
two floors with common interval $1\le z<2$, translation zero,
height $W$ and gap $g$. The centered product mean tends to
zero for any two fixed first-site indicators at $S_K$, using
the union of avoidance components for a miss. Indeed
$g/\sqrt W\to\infty$ and $g\le2W^{0.6}$ eventually. This
is the step using the Subspace Theorem stated on the card.
Thus the truncated sites have independent natural limits.
Removing the truncation gives the same assertion for $Q$,
uniformly on the retained histories. Any finite delay from
$Q$ to the first hit of $F$ is tight on hits in the sense
that the probability of a finite delay above $M'$ vanishes
as $M'\to\infty$ after taking the limit. It is a fixed function
of a tight countable site. The two observations therefore use
the same normalized time whenever both are present, up to
$o_{\Pr}(1)$, and all labels on one side retain their joint law.
Since these limits are uniform and independent of the fair
history, §3 gives the asserted product with the times, on
letting the compact and gap bounds expand.

Finally, for any two fixed distinct interior coordinates,
separation of their selected representatives agrees with a cut
between them up to $o(L/\sqrt b)$ error on replacing the
representative coordinates by their limits. This follows from
§2, the lack of atoms of $V$, and conditional convergence of the
representative coordinates. Its probability divided by
$\Pr(E_\infty)$ tends to the interval length divided by $w$.
On this event the pair records give those of the two sides by
§4. Testing intervals and using the selected pair limit proves
independence from $V$ and the joint assertions in (b) and (c).
The independent limiting marks differ with probability
$1-\sum_i p_i^2$. Their discrete joint convergence permits this
test, and variation outside $E_\infty$ costs $o(L/\sqrt b)$ by
§4. Multiplying by (1) gives (4). When the coefficient is positive
we may divide by the variation probability, giving the last
conditional assertion.
