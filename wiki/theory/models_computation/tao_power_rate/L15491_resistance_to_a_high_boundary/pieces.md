---
name: theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces
desc: |
  Treat fixed edge deletions by adding pinned capacities. For
  pieces changing with the cutoff, condition on the heads in
  the same piece to keep the estimates relative to its mass.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces

***

We finish [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]] using the estimates in
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|the main proof]], with its notation and equation
numbers. The two operations on the graph require separate arguments.

## 1. Fixed deletions

Delete finitely many arrows of $D$, leaving pieces $D_i$. Write
$d_i$ for their natural densities, with $\sum_i d_i=d$. Indeed
the indicators are constant across every undeleted arrow and
have only finitely many defects. Use the propositions on the
landing law, part (d), and marks in odd residue classes in
[the paper](../../../../../paper/parts/p01_one_random_start/landing_law_and_densities.tex).
The former gives existence of the densities. By the latter, for
each fixed piece its proportion in each class of odd modulus at
most $V^\kappa$ in an interval of $V$ consecutive integers differs
from its proportion in the interval by $O(1/\log_2 V)$, for
some fixed $\kappa>0$. The implicit constant may depend on the
finite defect set. No tilted minimum from the paper is used.

In the octaves in (8) the modulus $3^j$ fits this range. Thus each
class has proportion $d_i+o(1)$ uniformly. The error multiplies
the unconditioned mean of the nonnegative squared score. This
gives (8) with $d_i$ even if $d_i=0$. Restrict the trials of §4
from the original graph to each piece. Only the estimate for
retained edges is needed. In particular the exceptional edges
of (9) remain negligible. After multiplying the unscaled costs
by $rB_N$, this bounds the upper limits on the piece by
$$
 \frac{d_i}{b-a},\qquad \frac{d_i}b,\qquad p d_i                 \tag{13a}
$$
for the strip, fixed pin to the upper terminal, and fixed pin
with killing $p^2/t_N$, respectively. For the second take
$a\downarrow0$. For the third use the separated strip trials
of §5 with limiting measure $d_i\,dv$ for the image of $\mu/N$,
where $\mu(y)=1/y$.

The strip costs add exactly, since the deleted edges lie below
the lower wire. For the other two costs impose potential one
also at every deleted endpoint and at one fixed site in each
piece. These extra pins change the cost in $D$ by a factor
$1+o(1)$. On each fixed joining path the square of a potential
difference is bounded by energy times path resistance. Thus all
these values tend to one at the unpinned minimizer, or on tests
within $o(1/B_N)$ of optimality. Divide by the least of those
values and clip to one. The same reasoning applies separately
inside a piece, with absolute error $o(1/B_N)$ sufficient even
at zero density. With all pins the costs add exactly across
pieces. Their sum attains the sum of the upper bounds (13a),
so all three limits hold for every piece.

For each $d_i>0$, with the normalizations of the main proof
using $d_i$, this argument gives (11), (12), and the near-optimal
upper tests of §5 on the piece. These three estimates are the inputs
for the walk limit on a piece.

## 2. Exit into a piece

Run the original walk of the card from $m$ until first reaching
$z\ge b$. This time is finite almost surely because from each
of the finitely many interior sites doublings can reach the
upper wire. The exit probability in a piece is the fraction
of current arriving there from a unit voltage at $m$ with zero
voltage on the upper set. Indeed let $V(x)$ denote the expected
number of visits to interior $x$ before exit divided by $\mu(x)$.
This is finite by the same finite path bound. Reversibility gives
$$
 \sum_{y\sim x} c_{xy}(V(x)-V(y))=[x=m]
$$
in the interior, using zero outside and summing incident
conductances including multiplicity. The expected transitions
into each exterior vertex give the incoming current there.
Normalize by $V(m)$ for unit voltage.

This normalized voltage is $1-o(1)$ at all the pins in §1 by
the fixed path estimate. On each piece the maximum principle
bounds it above by the voltage with those pins set to one and
below by $1-o(1)$ times that voltage. Indeed away from these
pins the equations on the piece agree. All crossing arrows
remain within their respective pieces for large $N$. Thus the
current arriving in each is between the same multiples of
the pinned cost, including zero when there is no crossing.
By (13a) the exit probability tends to $d_i/d$.

For a nonperiodic $y\in D$, deleting $y\to Ty$ separates the
set of starts visiting $y$ from the rest, since only this arrow
can leave the set and none can enter it. Thus the exit share
tends to $\lambda_y/d$, with
$\lambda_y$ the natural density of visitors. The limiting
shares are consistent over successively finer finite cuts and
so give a probability on the ends. Explicitly, exhaust the
locally finite graph by finite balls, cutting incident edges
at each step. Subdivide a unit interval by the shares and
refine each subinterval by the next partition. Off countably
many endpoints a uniform point gives nested infinite pieces,
since finite pieces have zero share. Such nested choices
describe ends of the graph.

In a component without a cycle, the forward end of $m$ has
share zero. For any finite family of heads in $D$, all these
heads visit $T^j m$ for every sufficiently large $j$ since
their forward paths meet the one from $m$. All starts with
one of these heads visit it too. Hence
$\lambda_{T^j m}\to d$ by L13778. The end lies on the far side
of each deleted arrow from $T^j m$, of share tending to zero.

## 3. Pieces at a moving upper terminal

Let $Y=e^N$. Take a component $G$ of the induced graph below
$Y$, and count every crossing edge into a common upper terminal,
including arrows with tail outside the box. Put $m_G=\min G$,
$p_G=\pi(G)$, and $M_G=\sum_{y\in G}1/y$. The graph below $Y$
has possibly many pieces. There is no assumption that distinct
pieces remain separate at a higher cutoff.

We use these estimates from
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115 §1 (1),(2)]],
where a head is $H(v)=v$ and fertile means also $3\nmid v$.
For some $\beta,\delta>0$,
$$
\begin{aligned}
 \sum_{H(v)=v,\ v>U}1/v&\ll U^{-\beta},\\
 \sum_{H(v)=v,\ 3\mid v,\ H(Tv)=w}1/v&\ll1/w
       \quad(w\text{ fertile}),\\
 \#\{x\le X:\exists i\in[k,h(x)],\ T^i x>X2^{-i/8}\}
    &\ll Xe^{-\delta k}.                                      \tag{16}
\end{aligned}
$$
Hence $p_G\ll m_G^{-\beta}$. Suppose $\ln m_G=o(N)$. The minimum
is odd since otherwise its half would be in $G$. Then $Tm_G$
is a unit modulo three and at most $2m_G$. Its path through
its head stays below $Y$ by the peak bound in §2 of the main
proof and leads to a fertile head in $G$. L13778 gives
$p_G\gg1/m_G$. This also proves the equivalence of the
two subexponential conditions on the card.

Fix $0<a<1$ and let $\mathcal H$ consist of the fertile heads
in $G$ at most $e^{aN/4}$. Their mass
$p_0=\pi(\mathcal H)\sim p_G=e^{-o(N)}$ by (16). For a start
$y$ put $E(y)=[H(y)\in\mathcal H]$. For some sufficiently
small $\theta>0$, uniformly on octaves $I_V$ with
$e^{aN}/4\le V\le4e^N$,
$$
\begin{aligned}
 \Pr(E,\ y\equiv u\bmod3^j)&=(1+o(1))p_0/3^j
                                      &&(0\le j\le\theta N),\\
 \Pr(E,\ \text{first }n\text{ bits equal }v)&\ll p_0\,2^{-n}
                                      &&(0\le n\le\theta N).     \tag{17}
\end{aligned}
$$
For a fixed $w\in\mathcal H$ the event $H(y)=w$ is strict
arrival. Strip $l$ initial halvings up to
$\lfloor(\log_2 V)/4\rfloor$. For the first line use L13814 (1)
on odd starts, subtracting the two endpoints and taking the
trit class after stripping. The counts are
$(1+o(1))b_w V/(2^l w3^j)$ uniformly, since $V/(2^l w)$
is at least a fixed positive power of $V$ and $b_w$ is bounded
away from zero. The remaining $l$ cost $O(V^{3/4}/w)$ by (2),
negligible with $3^{\theta N}=o(V^{1/4})$. For the second
line a nonzero parity word determines the number $l<n$ of
initial halvings and one odd class modulo $2^{n-l}$ after
stripping. Apply L13814 (1) with this class, shrinking $\theta$
if necessary. For the all-zero word strip $n$ halvings and use
(2). Sum over $w$ using $\pi(w)=2b_w/w$.

## 4. Relative estimates in the strip

On the octaves of (17), the visitor tail (4) holds conditional
on $E$, with the same $K$ and possibly smaller $a_0$. In fact
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315 §§3–4 (12)–(17)]]
provides a common nonnegative function $G_J$ on at most $129J+1$
trits with $J=\lfloor\theta'\log_2 V\rfloor$ for sufficiently
small fixed $\theta'>0$. Each of $Q(y)$ under the octave law
and $W$ under Haar differs from $G_J$ by
$O(J^{-1}G_J+V^{-\zeta})$ outside a fraction $O(V^{-\zeta})$
for some $\zeta>0$. Choose $\theta'$ so the trits fit (17).
The exceptional fraction conditional on $E$ is
$O(V^{-\zeta}/p_0)=o(u^{-2})$ for $u\le V^{\zeta/4}$.
Compare the two threshold events for $G_J$ at $u(1+o(1))$.
The trit probabilities in (17) have relative error $o(1)$,
and the Haar tail is asymptotic to $K/u^2$. This proves the
conditional tail. Thus (5) restricted to $E$ on this range
costs $o(p_0)$, and the bound in (6) there holds with
$(2K+o(1))p_0$ in place of $2Kd$. All thresholds through
$AB_N$ fit the range. Beyond $V^{a_0}$ the unconditional
moment bound (3) gives exponentially small cost in (5).

Let $K_N(G,a)$ be the conductance with $z\le a$ in $G$
wired as lower terminal. For a lower bound on conductance,
use the reverse paths of §4 of the main proof starting at
the heads in $\mathcal H$ themselves. First let the cutoff
on uniform starts tend to infinity with $N$ fixed. Stop on
first reaching the upper terminal and keep only the part
from the last lower visit. All interior sites belong to $G$.
Each reversed arrow $y\to Ty$ has $E(y)=1$ since the path
from $y$ has the selected head, even on crossing to the
exterior. Only $e^{aN}/2\le y\le2e^N$ can occur. The relative
bounds just proved give retained mass $(1-o(1))p_0$ and
squared flow norm at most $(r(1-a)+o(1))p_0B_N$. Therefore
$$
 \liminf_N rB_N K_N(G,a)/p_G\ge 1/(1-a).                        \tag{18}
$$

For the opposite direction use the distance test ending at fixed
$b\in(a,1)$. On each octave meeting the gradients, $[y\in G]$
and $E(y)$ differ at an exponentially small fraction of sites.
Heads above $e^{aN/4}$ have this cost by (16) and the strict
count. Smaller nonfertile heads arise only from their doubles,
at cost $O(Ne^{aN/4}/V)$. Exiting before the minimum requires
at least $(1-b)N/\ln2-O(1)$ steps, hence also costs exponentially
little by (16) with $X=2V$. In all other cases the path to
the selected small head lies in the box, giving the desired
equivalence. In particular (17) gives the bound (8) with
coefficient $(2K(1-\epsilon)+o(1))p_0$.

For the forced zero at $b$ we need the exceptional set of (9)
to be negligible relative to $p_0$. Take $n\le\theta N$ in
the block argument there. Failures of its three parity tests
are covered by words of fair probability smaller than every
inverse power. Thus (17) gives joint cost $O_M(p_0N^{-M})$
for every $M$. Meeting the forward closure in (10) costs an
exponentially small unconditioned fraction. For blocks used at
this boundary we start at $b+O(1/N)$ or lower and descend at
each restart, so the octaves in (17) suffice. The restart
always preserves $E$ by strictness. Transport by (2) over
$O(N)$ octaves retains the relative all-powers estimate.
The calculation of (11), first with $\epsilon,\xi$ fixed,
now gives the required upper bound on letting both decrease
to zero and $b\uparrow1$. There is no additional energy on
arrows crossing $Y$, since the test has already vanished.
This proves equality in the limit in (18).

## 5. Mass and separation

The octave comparison with $E$ on every fixed $0<a<b<1$
gives $M_G\ge(1-o(1))(b-a)p_G N$ after integration as in (6).
For the upper bound use (16) directly to allow either parity
of the box endpoint. Keep heads through $Y^{a'}$ for fixed
$0<a'<1/129$. Larger heads cost $O(NY^{-a'\beta})$ in
reciprocal mass by (2),(16). Paths exiting before their
head after at least $k=\lfloor(\log_2 Y)/8\rfloor$ steps
cost $O(Ne^{-\delta k})$ by (16) on each octave. For this
use $X$ the lesser of the octave upper endpoint and $Y$,
so an exit to a site at least $Y$ satisfies its strict test.
There is at most one exit arrow directed out of $G$. Indeed
following arrows from either endpoint of any retained edge
leads to the same cycle or the same first exit. Starts taking
this exit in fewer than $k$ steps have reciprocal mass
$O(4^k/Y)$ by inverse counting and $Tx\le2x$.

Remaining small heads lie in $G$. Fertile ones cost at most
$(N+O(1))p_G$ by (2) and $\pi(w)\asymp1/w$. A nonfertile
one $v$ costs at most $2/v$ and $H(Tv)$ is fertile in $G$
since $(2Y^{a'})^{129}<Y$ eventually. The second bound of
(16) sums these contributions to $O(p_G)$. Thus
$M_G\sim Np_G$ by letting $a\downarrow0$ and $b\uparrow1$.

In the network with common upper wire only, two pins in
distinct pieces connect only via that wire. Their resistances
to the wire add. Indeed at a fixed intermediate voltage the
two minimized costs are the respective conductances times
the squared voltage differences. Minimizing the sum over
that voltage gives the reciprocal of the sum of resistances.
For subexponential pins each resistance is at least the one
obtained after wiring the whole lower set at any fixed $a>0$.
Apply (18) with its matching upper bound and let $a\downarrow0$.
This gives the two-site inequality on the card, since
$p_G+p_{G'}\le1$ for distinct pieces.
