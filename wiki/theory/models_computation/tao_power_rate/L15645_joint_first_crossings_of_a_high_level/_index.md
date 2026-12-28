---
name: theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level
desc: |
  The first crossing above a high level has a joint
  local limit at two exact counts. A second window gives
  an even excess with an explicit overshoot constant.
  Both tests recover escape mass without determining it.
tags: []
sources: []
id: L15645
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2 and J_h the odd count
  before h. Logs are binary. Let Y tend to infinity through
  integers, L=log Y, theta=log 3, g=1-theta/2, c=g ln 2,
  phi the standard normal density. Let F_y(h,k) sum 1/x
  over positive x first entering [Y,infinity) at y on date
  h with J_h=k, including date zero. Use y in [Y,3Y/2).
  Let Delta_y=2J_t(m)-t for the least visitor m to y
  at its first visit t to y. For components under meeting
  at any dates, place each escaping component's natural
  density at its least member's first site in [Y,infinity)
  to form d_Y. Write b=log y+h-theta k and Q(v)=d_Y(y)
  phi((2k-h-Delta_y)/sqrt(v/g)). For any B(Y) tending
  to infinity and fixed a>1/2 the sum over y of the
  supremum of abs(sqrt(b/g) F_y(h,k)-2c Q(b)) tends to
  zero, using integer 0<=k<=h with B(Y)<=b<=L-a log L.
  For s=L or R=(log L)^(1/4) take k=ceil((h+log s)/theta)
  on ceil L<=h<=ceil(11Y^(19/20)), skipping impossible k.
  For s=L the vector of maxima in h of sqrt(L/g) F_y(h,k)
  differs in l1 by o(1) from 2c phi(0)d_Y. For s=R use
  the same first visits but sum (-1)^x Y/x^2 to get S_y(h).
  The sum over y of the supremum over h of abs(sqrt(L/g)
  S_y(h)-C c Q(L)) tends to zero. The vector of positive
  maxima of sqrt(L/g) S_y(h) differs in l1 by o(1) from
  C c phi(0)d_Y. Empty extrema are zero. For the walk
  from zero taking theta-1 and -1 with probabilities 3/4
  and 1/4 let Z be its first strictly positive height.
  C=(1-E 2^(-Z))/(ln(2) E Z) lies in [2/3,1].
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13790, L13897, L14150, L15643]
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/_proof|_proof]]: Compare with a sparse set of first landings away from
the boundary. Near the boundary retain the initial
slope maximum, remove an odd progression, and compute
the signed contribution by a change of measure.

[[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence/_index|evidence/]]: Reconstruct first crossings by affine progressions.
Check parity and overshoot factors on finite walks.

***

**The full set of first crossings of a high level recovers
the escaping component masses at exact time and odd count.
In a second range the even starts have an explicit excess.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let
$J_h(x)$ count odd departures before $h$. Let $Y$ tend to
infinity through integers. Use binary logs and put
$$
 L=\log Y,\quad \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 c=\gamma\ln 2,\quad \phi(u)=e^{-u^2/2}/\sqrt{2\pi}.
$$
For $D_Y=[Y,\infty)\cap\mathbb N$ define
$$
 \tau(x)=\min\{h\ge0:T^h x\in D_Y\},
 \qquad
 F_y(h,k)=\sum_{\substack{\tau(x)=h,\ T^h x=y\\J_h(x)=k}}\frac1x ,
$$
using infinity on a miss. Let $m_y$ be the smallest positive
start ever visiting $y$, and $t_y$ its first date there.
Put $\Delta_y=2J_{t_y}(m_y)-t_y$. This definition allows
an earlier visit to another site of $D_Y$.

Group starts into components under meeting at arbitrary
dates. For each escaping component $C$, let $y_C(Y)$ be
the first site of $D_Y$ visited by its least positive member.
Put
$$
 d_Y(y)=\sum_{C\text{ escaping}}d_C[\,y_C(Y)=y\,],\qquad
 Q_y(h,k,v)=d_Y(y)\phi\left(
        \frac{2k-h-\Delta_y}{\sqrt{v/\gamma}}\right),
$$
where $d_C$ is natural density. All sums and vectors below
use integer $Y\le y<3Y/2$. Take zero for empty extrema.

**A joint estimate.** For every $B(Y)\to\infty$ and fixed
$a>1/2$, put $b=\log y+h-\theta k$. Then
$$
 \sum_y\sup_{\substack{0\le k\le h\\B(Y)\le b\le L-a\log L}}
 \left|\sqrt{b/\gamma}\,F_y(h,k)-2c Q_y(h,k,b)\right|
                  \longrightarrow0.                         \tag{1}
$$
Both indices are integers.

**Two finite tests.** Take
$$
 \lceil L\rceil\le h\le\lceil11Y^{19/20}\rceil,\qquad
 k_s(h)=\left\lceil\frac{h+\log s}{\theta}\right\rceil,\quad
 R=(\log L)^{1/4},
$$
skipping counts outside $[0,h]$. At $s=R$ set
$$
 S_y(h)=\sum_{\substack{\tau(x)=h,\ T^h x=y\\J_h(x)=k_R(h)}}
                              \frac{(-1)^x Y}{x^2}.
$$
For a walk from zero with independent increments $\theta-1$
and $-1$ of probabilities $3/4$ and $1/4$, let $Z$ be its
first strictly positive height. Put
$$
              C_*=\frac{1-\mathbb E 2^{-Z}}
                            {\ln(2)\mathbb E Z}\in[2/3,1].
$$
Then
$$
 \sum_y\sup_h\left|\sqrt{L/\gamma}\,S_y(h)
          -C_* c Q_y(h,k_R(h),L)\right|\longrightarrow0.     \tag{2}
$$
The two vectors of peaks satisfy
$$
 \begin{aligned}
 \sum_y\left|\sqrt{L/\gamma}\max_h F_y(h,k_L(h))
                    -2c\phi(0)d_Y(y)\right|&\to0,\\
 \sum_y\left|\sqrt{L/\gamma}\max_h(S_y(h))_+
                    -C_*c\phi(0)d_Y(y)\right|&\to0.
 \end{aligned}                                                 \tag{3}
$$

## What it says

Every retained start in the finite tests is below $Y$.
The maxima use different dates at different sites, with
one prescribed count per date. Summing either vector in
(3) gives the total escaping density in the limit after
division by the indicated constant. In particular if there
is escape, the signed test has a positive peak of order
$1/\sqrt L$ at every sufficiently large level.

## What it does not give

The measure $d_Y$ concerns the paths of the component
minima. It need not describe a uniform sample first
entering $D_Y$ with unrestricted starting height. Formula
(2) compares only late first crossings. The sign arises
from excluding earlier crossings and gives no upper bound
that eliminates escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]] gives uniform joint estimates under a summable
bound on the number of targets. [[theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_index|L14532]] uses selected
sites before exit. [[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192]] transports filtered reciprocal
masses, and [[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_index|L15451]] retains product marks at first exits.
Here the first visit is to the entire upper interval,
with both counts prescribed. The count $k_R(h)$ lies
closer to the starting boundary than the range of (1).
The signed comparison uses that boundary explicitly.

**The search behind "new".** On 2026-12-26 the ledger,
related theory, research pages, and library cards were
searched for first passage, exit landings, first
upcrossings, first visits, odd counts, joint arrivals,
and moving targets. The comparison is within the corpus.
No outside literature search was made.

## Standing

Proved, tier 0. A Codex (GPT-6) working argument supplied
the first-crossing estimates and the renewal calculation.
A separate Codex (GPT-6) reader independent of the writer
and the card author checked the source argument, including
the two height ranges, the individual residue estimate,
and the change of law. The card author, Codex (GPT-6),
read the entire selected argument and derived the formulas
here. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]] gives the sparse
first-visit estimates and the component law.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] supplies the early comparison with the odd
count retained, and [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] removes an individual
residue condition after a longer delay in (2).
Only the elementary occupation estimate of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
is used for the time horizon. All inputs are at tier 0.
The author checked their scopes without rederiving the
underlying trit or occupation estimates.

## How to verify

In the [proof](_proof.md) check the high strips in (1)
before taking the supremum, and the change of the first
crossing after prescribing the initial word in (2).
The [[theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence/_index|finite checks]] test the first-crossing
decomposition and its weights.

## Roadmap

The limits give no estimate forcing the escaping density
to vanish.
