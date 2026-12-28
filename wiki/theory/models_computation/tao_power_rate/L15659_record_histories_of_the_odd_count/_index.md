---
name: theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count
desc: |
  Up to the approach to the critical time, both record
  histories of twice the odd count minus the time agree in
  law with those of a fair walk to every inverse power of
  the bit length. Two maxima across the transition recover
  the escape density and the cycle densities grouped by
  odd frequency.
tags: []
sources: []
id: L15659
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let
  D_t(x)=2J_t(x)-t for the count J_t of odd departures in
  t steps and let M_t,m_t be the running maximum and minimum
  including time zero. Sample x uniformly through 2^B as real
  B tends to infinity. Put theta=log_2(3), gamma=1-theta/2,
  b=theta/(2 gamma), N=B/gamma, R=B^(1/2+eps), k=floor(N-R)
  for fixed 0<eps<1/2. Use the sum of absolute masses as norm.
  (a) For all A>0 the law of ((M_i,m_i)_(i<=k),D_k) differs
  from the same law for one fair simple walk from zero by
  O_(eps,A)(B^(-A)) in norm. For each A and all sufficiently
  large fixed integer spacings L the same bound with constant
  also depending on L holds jointly for these data and every
  level's departure count separately on all pieces cut at
  one residue of times mod L, resetting to zero on each piece,
  uniformly in the residue. There is a coupling with exact
  agreement at cuts and ends and path error at most 2L through
  k except with probability O_(eps,A,L)(B^(-A)).
  (b) Components C under eventual meeting at arbitrary dates
  have natural densities d_C. Let e sum the escaping masses
  and d_1 be the mass of the component of one. Choose one
  o_C per component. Every sequence has a subsequence with
  D_(s sqrt N)(o_C)/sqrt N converging locally uniformly on
  s>=0 to q_C for all C, using linear interpolation. Write
  Q_C(s)=max_(0<=u<=s) q_C(u). On cyclic components of odd
  fraction r_C, q_C(s)=(2r_C-1)s. On escape s/b<=q_C(s)<=s.
  For each fixed real a put n=floor(N+a sqrt N). Let
  Delta(t) be the norm distance
  between the maximum histories alone through t for x and
  a fair walk. For t=n and t=floor(N+R), Delta(t)/2 equals
  Pr(M_t>M_k)+o(1). Along every such profile subsequence
  Delta(n)/2 tends to sum_C d_C Pr(H<Z+Q_C(max(a-bZ,0))),
  where (H,Z) has density 2(2h-z)phi(2h-z) for h>max(0,z)
  and zero otherwise, with phi the standard normal density.
  On that subsequence (M_k,M_n)/sqrt N tends in law to
  (H,max(H,Z+Q_C(max(a-bZ,0)))) with C drawn independently
  with masses d_C. Delta(floor(N+R))/2 tends to 1-d_1.
  For fixed a>0 Delta(n) tends to zero iff every positive
  orbit hits one. For fixed a<=0 it tends to zero iff
  every escaping x satisfies
  log_2(T^t x)=o(t).
  (c) For a>0 let r=a/b and fix 0<v<r. For v<lambda<r,
  A_v(lambda)=lim Pr(M_k<=v sqrt N, M_n>=lambda sqrt N)
  exists and equals c_v e + sum over cyclic C of
  d_C G_v(r-(r-lambda)/beta_C), with beta_C=1-b(2r_C-1)
  for cycle odd fraction r_C, G_v(y) the integral of
  phi(z)-phi(2v-z) from min(v,y) to v, and c_v=2 Phi(v)-1
  for standard normal cdf Phi. A_v(r-)=c_v e, also the
  limit at threshold r sqrt N+O(1) or r sqrt N-N^(1/4).
  A_v is C^1 and at lambda=r-beta(r-v), 0<beta<1, the left
  minus right derivative of A_v' equals 2v phi(v)/beta^2
  times the total cyclic mass with beta_C=beta. At
  lambda=v+eta(a-bv), 0<eta<2/log_2(10/3)-1, A_v(lambda)
  is between c(1-d_1) and c_v(1-d_1) for c=c(a,v,eta)>0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14150]
created: 2026-12-26T23:14:28Z
updated: 2026-12-26T23:14:28Z
---

# theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_proof|_proof]]: Average over the positions of the cuts in a binary word.
This preserves both record histories when removing one
ternary digit. Stop the transfer before the critical
time and locate the first tilted minimum of the remaining
orbit. Reflection gives the joint law of two maxima.

[[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence/_index|evidence/]]: Enumerate finite words and starts. Check all internal cuts
at two grid spacings, recover gaps, compare carries and
endpoint progressions, and count reflected and frozen paths.

***

**Two readings of the running maximum recover the mass
of escape and the mass of cycles at each odd frequency.**

## Statement

On the positive integers take $T(2u)=u$, $T(2u+1)=3u+2$.
For a start $x$ let $J_t$ count the odd sites at dates
$0,\ldots,t-1$. Set
$$
 D_t=2J_t-t,\qquad
 M_t=\max_{0\le i\le t}D_i,\qquad m_t=\min_{0\le i\le t}D_i .
$$
Sample $x$ uniformly from $1,\ldots,\lfloor2^B\rfloor$,
with real $B\to\infty$. Fix $0<\epsilon<1/2$ and write
$$
 \begin{gathered}
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad b=\theta/(2\gamma),
 \quad N=B/\gamma,\quad R=B^{1/2+\epsilon},\\
 n_*=\lfloor N-R\rfloor,\qquad n(a)=\lfloor N+a\sqrt N\rfloor .
 \end{gathered}
$$
Let $S$ be a simple symmetric walk from zero, with running
extrema $M_i^S,m_i^S$. The first norm sums absolute masses,
twice the total variation distance for probability laws.

**Both histories before the transition.** For every $A>0$,
$$
 \begin{aligned}
 \Big\|&\mathcal L\big((M_i,m_i)_{i\le n_*},D_{n_*}\big)\\
       &-\mathcal L\big((M_i^S,m_i^S)_{i\le n_*},S_{n_*}\big)
                         \Big\|_1\ll_{\epsilon,A} B^{-A}.        \tag{1}
 \end{aligned}
$$
For each $A$ and every sufficiently large fixed integer
$L$, cut the steps at all internal dates in one residue
class modulo $L$. Reset each piece to zero. On **every**
piece keep its two running histories, endpoint excess,
and occupation count at each integer level, counting
departure dates only. The same bound holds for this
entire list, uniformly over the residue class, with a
constant also depending on $L$. There is a coupling of
$D,S$ in which they agree at the grid dates and both ends
and $\max_{i\le n_*}|D_i-S_i|\le2L$, except on an event
of probability $O_{\epsilon,A,L}(B^{-A})$.

**New records across the transition.** A component $C$
consists of starts whose orbits meet, allowing different
meeting dates. Write $d_C$ for its natural density, $d_1$
for that of the component $C_1$ of one, and $e$ for the
sum over escaping components. Escape means an unbounded
orbit. Choose one $o_C$ in each component. Every sequence
of widths tending to infinity admits a subsequence with
simultaneous locally uniform convergence
$$
 \frac{D_{s\sqrt N}(o_C)}{\sqrt N}\longrightarrow q_C(s),
 \qquad Q_C(s)=\max_{0\le u\le s}q_C(u),\qquad s\ge0,           \tag{2}
$$
using linear interpolation. On a cycle of odd fraction
$r_C$ we have $q_C(s)=\delta_Cs$ for $\delta_C=2r_C-1$.
On escape $s/b\le q_C(s)\le s$.

Let $\varphi,\Phi$ denote the standard normal density
and distribution function. Take $(H,Z)$ with density
$2(2h-z)\varphi(2h-z)$ for $h>\max(0,z)$ and zero
elsewhere. Put
$$
 \Delta_B(t)=\left\|\mathcal L((M_i)_{0\le i\le t})
                 -\mathcal L((M_i^S)_{0\le i\le t})\right\|_1.
$$
Here only the maximum histories are used. For any fixed
real $a$, at both $t=n(a)$ and $t=\lfloor N+R\rfloor$,
$\Delta_B(t)/2=\Pr(M_t>M_{n_*})+o(1)$. The first limit
below holds on every subsequence in (2). The second is
an ordinary limit.
$$
 \begin{aligned}
 \lim\Delta_B(n(a))/2
       &=\sum_C d_C\Pr\{H<Z+Q_C((a-bZ)_+)\},\\
 \lim\Delta_B(\lfloor N+R\rfloor)/2&=1-d_1 .
 \end{aligned}                                                   \tag{3}
$$
Here $u_+=\max(u,0)$. Along the subsequence in (2),
$(M_{n_*},M_{n(a)})/\sqrt N$ converges in law to
$(H,\max\{H,Z+Q_C((a-bZ)_+)\})$, where $C$ is sampled
independently with masses $d_C$.

At any fixed $a>0$ the distance
$\Delta_B(n(a))$ tends to zero exactly when all positive
starts reach one. At any fixed $a\le0$ it tends to zero
exactly when $\log_2 T^t x=o(t)$ for every escaping $x$.

**Two maximum values.** Fix $a>0$, $r=a/b$ and $0<v<r$.
For a cyclic component put
$$
 \beta_C=1-b\delta_C=(1-\theta r_C)/\gamma\in(0,1].
$$
Only $C_1$ has $\beta_C=1$. Write
$$
 G_v(y)=\int_{\min(v,y)}^v(\varphi(z)-\varphi(2v-z))\,dz,
 \qquad c_v=2\Phi(v)-1 .
$$
For $v<\lambda<r$ the ordinary limit exists and is
$$
 \begin{aligned}
 A_v(\lambda)
 &=\lim_{B\to\infty}\Pr\{M_{n_*}\le v\sqrt N,\
                                  M_{n(a)}\ge\lambda\sqrt N\}\\
 &=c_v e+\sum_{C\ {\rm cyclic}}
                d_C G_v\left(r-\frac{r-\lambda}{\beta_C}\right).
 \end{aligned}                                                   \tag{4}
$$
We have $A_v(r^-)=c_v e$. The same probability limit holds
with the second threshold $r\sqrt N+O(1)$ for any bounded
offset or with $r\sqrt N-N^{1/4}$.
The function $A_v$ is continuously differentiable.
For $0<\beta<1$, at $\lambda_\beta=r-\beta(r-v)$ both
one-sided derivatives of $A_v'$ exist, and
$$
 \sum_{C:\,\beta_C=\beta}d_C
    =\frac{\beta^2}{2v\varphi(v)}
       \left((A_v')'_-(\lambda_\beta)
                  -(A_v')'_+(\lambda_\beta)\right).             \tag{5}
$$
Finally, for $0<\eta<2/\log_2(10/3)-1$ there is
$c_{a,v,\eta}>0$ such that
$$
        c_{a,v,\eta}(1-d_1)\le A_v\big(v+\eta(a-bv)\big)
                                     \le c_v(1-d_1).             \tag{6}
$$

## What it says

For a fair walk, successive strict upper record dates are
sums of independent first-passage times to one. By (1) the
law of these dates censored at $n_*$ approximates the law
of the true record dates to every inverse power of $B$.
The same holds separately for lower records. The
joint law uses one walk. For example, the two first
records cannot both occur at the first step.

A single interval of thresholds in (4) gives the escape
density at its right end. The jumps in (5) give all the
other cyclic masses grouped by odd frequency, except the
mass at frequency one half. Subtracting these masses and
$e$ from one gives $d_1$. One fixed threshold from (6)
suffices to test whether $d_1=1$.

## What it does not give

The comparison in (1) leaves out the full parity word.
An arbitrary fixed spacing need not work. At spacing one
the lists determine every bit, and at most $2^B$ different
words can occur among the starts while $2^{n_*}$ are fair
possibilities. Their first norm distance tends to two.
The comparison also gives no relative estimate for an
event rarer than its absolute error.

No unique limiting profile is assumed on escape. The
laws here neither force the vanishing in (6) nor separate
cycles having the same odd frequency. They give no proof
that all positive starts reach one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
retains one maximum, the endpoint excess, and the endpoint
site in a comparison of input trits.
[[theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_index|L13798]]
tests survival above a single lower barrier.
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
conditions an infinite ternary sum on successive block
counts. Here the comparison for integer starts retains
both whole record histories together, even when the
histories and occupation counts start afresh at fixed
intervals. Averaging over the position of the grid cuts
keeps the entropy estimate small enough for (1).

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 2]]
couples the odd count to a walk with error of order the
fourth root of the current width before stopping.
Its critical process gives the endpoint fluctuations.
[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]]
separates escape from extra cycles by weighting strict
returns of the odd count by the reciprocal of the start.
[[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_index|L14440]]
studies the boundary of the critical endpoint profile,
and [[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_index|L15524]]
recovers the distribution of slopes from harmonic or
sine grids. The observations in (4) are just two running
maxima. Each extra frequency gives a derivative jump at
an interior point of a real interval. The corresponding
cycle slope in L15524 is $\beta_C/(2r_C)$.

**The search behind "new".** On 2026-12-26 the searches
covered the ledger, relevant theory and research pages,
and library cards. Terms included running maximum, record
histories, record dates, strict records, odd excess, odd
count walk, whole path, ballot, block counts, local times,
and the formulas $D_i=2J_i-i$ and $\max_{j\le i}D_j$.
The comparison concerns this corpus. No external literature
search was made.

## Standing

Proved, tier 0. The card author, Codex (GPT-6), derived
the record, transition, and recovery arguments and wrote
the proof. A second Codex (GPT-6) reader, independent of
the author, read the whole working argument for the two
global histories, late records, and two maximum values.
The reader distinguished the two separate passage laws
from the joint law. The fixed-spacing extension and the
shorter proof of the residual time estimate in Section 5
are the author's additions outside that reading. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a),(b)]]
at tier 0 gives convergence in total variation of the
first tilted minimum, its support, and the natural density
of each invariant set. These enter (3)–(6).
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
at tier 0 gives the absolute bound on reciprocal sums on
escape for the bounded offset at the endpoint in (4).
The author checked both statements and their application,
taking their proofs as inputs. The trit comparison and
walk transfer are derived here.

## How to verify

In the [proof](_proof.md) check the change of cut position
at a split in Section 2 and the conditional independence
after fixing the right total. Check that Section 4 retains
the true site for continuation. In Section 5 compare the
lower bound on the early sites with the tight law of the
minimizing site. In Section 8 check the bounded offset
and the derivative limits for accumulating frequencies.

The [[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence/_index|finite checks]]
test the word splits, ternary residues, and reflection
and freezing identities.

## Roadmap

The laws and recovery formulas are proved. Using (6) for
convergence would require proving that its comparison
probability tends to zero. For a different observation of
the same walk, see
[[research/models_computation/tao_power_rate/pitman_endpoints|recovering an endpoint from a Pitman path]].
