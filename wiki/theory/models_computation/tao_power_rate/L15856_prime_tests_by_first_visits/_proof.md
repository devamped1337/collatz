---
name: theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_proof
desc: |
  Sum the local first-visit law over one date for each
  odd count. Prescribing the first bits translates the
  window. The odd modulus disappears after a short delay.
  A first entrance and the starting interval then suffice
  for the two prime comparisons.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_index|L15856]]. Write $c=\gamma\ln 2$
and use binary logs except for $\ln$. We first work on the
integers. The prime hypotheses enter only in Section 6.

## 1. Sizes and label masses

A path through its first visit to a set is distinct. On
any distinct segment the sum of reciprocals of its sites
is absolutely bounded, by integrating the elementary
occupation bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
against $du/u^2$ from one to infinity. Thus a first visit
at $y$ with clocks $h,j$ satisfies
$$
 b=\log y+h-\theta j,\qquad
 x\le 2^b=x\prod_{u\ {\rm odd}}\left(1+\frac1{3u}\right)
              \le C_0 x,                                      \tag{5}
$$
where the product runs over odd departures before the
visit. Since $b=\log y+\gamma h-\theta(2j-h)/2$, the
window of the card implies its date bound. It also forces
$2^v/C_0\le x<2^{v+1}$.

Eventually every candidate lies in $[1,2^s]$. Once one
has been visited, only one and two occur. Up to that
visit each odd step multiplies by at most $5/3$. The
candidate date satisfies $t\ge s$ and $2J_t=t+s$, so
$$
 \log y\le\log H-t+\tfrac12(t+s)\log(10/3)
       \le\log H+s(\log(10/3)-1)<s
$$
for large $s$.

For either list $L$ let $\mu_y$ denote the natural mass
of first visits to $L$ at $y$, and $r_y$ the first date
from the least start with that first label. Each $y$ is
its own visitor at date zero. The masses exist by
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]]
since $\sum_{a\ge0}(a+1)2^{-a/2}<\infty$ for our quotas.
These quotas give $O((1+\log X)^2)$ targets through $X$,
so (3) there also applies with exponent $1/2$. In particular
$$
 \sum_{\substack{y\in L\\\text{no first visitor through start }M}}
                   \mu_y\ll M^{-\epsilon}                     \tag{6}
$$
for some absolute $\epsilon>0$, uniformly in the lists.
Indeed the minimum through entry is itself a first visitor
with the same label. A label in (6) forces that minimum
to exceed $M$.

## 2. Selection on each component

Group starts by meeting at possibly different dates.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives a limiting probability on the sites of the earliest
minima of $2^{t/128}T^t x$. Each minimum belongs to its
start's component. Thus the natural component densities
$d_C$ sum to one, with $e$ the sum over escaping components.
Each $d_C>0$ by [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].

Fix an escaping component $C$ with least member $m$.
At any fixed start $x$ in it, (5) applies to each date
as a first visit to its site, so
$$
 D_H(x)=(2/\theta-1)H+(2/\theta)\log T^H x+O_x(1).
$$
This exceeds $s$ by a quantity tending to infinity.
The excess moves by one at each step, so its first date
at $s$ tends to infinity and leaves a growing number of
steps before $H$. The candidate $y_m$ of $m$ tends to
infinity and is eventually selected for both lists. No
smaller start can meet $m$, its path is distinct, and the
quota eventually exceeds $m$.

Each fixed $x$ in $C$ reaches $y_m$ by $H$ for large $s$,
since its path meets that of $m$ at fixed dates. Likewise
the candidate from each fixed $x>m$ in $C$ is rejected
since $m$ reaches it by $H$. Thus among starts through
$x$ only $m$ can supply a target on the path from $x$ to
$y_m$ for large $s$. Larger starts cannot supply a target
on this segment either, since $x$ already visits it by $H$.
So each fixed $x$ in $C$ enters the list first at $y_m$.

The union of visits to the list in $C$ has density tending
to $d_C$. Indeed all starts with tilted minima in any
fixed finite subset of $C$ eventually qualify, since these
minimizing sites themselves reach $y_m$. Increase the finite
subset to exhaust the component. Every other first label in
$C$ eventually has no visitor through any given $M$.
By (6) its total mass with the other such labels tends to
zero. Consequently
$$
 \mu_{y_m}\to d_C,\qquad r_{y_m}=t_m,\qquad
 \rho_{y_m}=s+O_m(1),\qquad
 \rho_y=\frac2\theta(\log y+\gamma r_y),                       \tag{7}
$$
where $t_m$ is the candidate date. Indeed $m$ is the least
first visitor and $\rho_{y_m}=D_{t_m}(m)+2b_m/\theta$
with $b_m$ bounded by (5).

On eventually periodic paths from starts through $M$ only
finitely many sites occur. For any fixed $y$, $r_y$ is
bounded over all lists containing it, since the least
first visitor is at most $y$ and visits $y$ at its first
date there. For $B$ every such periodic-path site is even
absent eventually. A supplier of $y$ must start at most
at $y$, by the test against the row starting at $y$. The
finitely many such starts reaching this $y$ are eventually
periodic, so none can pass the distinctness test through
a date at least $s$ for large $s$. By (6) the total mass
of eventually periodic labels of $B$ tends to zero.

## 3. One date for each count

Use all positive integers and replace the strip by
$v_*\le b<v_*+1$, with $v_*=\gamma s^2+O(s)$ real.
In the sign and cutoff replace $(2j-h)/s$ by
$u=(2j-h)/s+z$ for bounded real $z$. Let $I_L(v_*,z)$
sum the score $\operatorname{sgn}(u)[|u|\le1]$ in this
strip, with reciprocal weights. For each $y,j$ the unique
integer in the strip is $h=\lceil v_*-\log y+\theta j\rceil$.
For $|u|\le1$ the identity in (5) and $\log y\le s$ give
$h=H+O(s)$ and $j=H/2+O(s)$, hence valid indices and only
$O(s)$ terms per $y$.

Write $F_y(h,j)$ for the first-visit reciprocal sum. Put
$B_b=\sqrt{b/\gamma}$ and $\sigma=\theta/(2\gamma)$. In
the recentered estimate of
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]]
the argument of $\phi$ is exactly
$$
 \frac{h-r_y-b/\gamma}{\sigma B_b}
                  =\frac{2j-h-\rho_y}{B_b}.
$$
The approximation of $B_b F_y(h,j)$ by $2c\mu_y$ times
this Gaussian has errors whose coordinate suprema sum
to $o(1)$, uniformly here. Division by $B_b=s+O(1)$ and
summation over the $O(s)$ terms per coordinate therefore
cost $o(1)$. Replacing $B_b$ in the prefactor and Gaussian
by $s$ costs $O(1/s)$ in total by boundedness of $\phi$
and $t\phi'(t)$ and $\sum_y\mu_y\le1$. Thus
$$
 I_L(v_*,z)=\frac{2c}s\sum_{y\in L}\mu_y
      \sum_{j:\ |u|\le1}\operatorname{sgn}(u)
                  \phi(u-z-\rho_y/s)+o(1).
$$
The points $u$ differ by at most $1/s$ from
$(2\gamma j-v_*+\log y)/s+z$. Only boundedly many grid
points per site can change their sign or cutoff at
$-1,0,1$. Elsewhere the Gaussian derivative is uniformly
bounded in the translation. Riemann summation with mesh
$2\gamma/s$, using $2c/(2\gamma)=\ln 2$, gives
$$
 I_L(v_*,z)=(\ln 2)\sum_{y\in L}\mu_y\Psi(\rho_y/s+z)+o(1).    \tag{8}
$$
All errors are uniform for fixed bounds on $|z|$ and
$|v_*-\gamma s^2|/s$.

Use (7) first on finitely many escaping components, then
bound the remaining ones by the sum of their densities.
The function $\Psi$ is bounded and Lipschitz. On eventually
periodic components use Section 2 for $B$. For $A$ take
$z=0$ and use $\Psi(0)=0$ on the limit of the finitely
many labels visited from starts through $M$, followed by
(6) as $M$ increases. This proves the integer part of
(1) at $v_*=v$, and gives uniformly
$$
               I_B(v_*,z)=(\ln 2)\Psi(1+z)e+o(1).             \tag{9}
$$

## 4. Removing odd moduli

In an octave $(2^a,2^{a+1}]$ with $a\to\infty$ use delay
$t=\lfloor a/4\rfloor$. Consider any score of absolute
value at most one determined by the starting parity and
$(T^t x,J_t(x))$. On any subinterval fix the parity and
write $x=2n+b_0$, $b_0\in\{0,1\}$. A class modulo an odd
$m$ fixes one class of $n$. For $D\ge2^{a/2}$ consecutive
$n$ apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step two, delay constant $1/8$, and saving five.
Take $\delta$ from that result. For $m\le2^{\delta a/4}$
we have $2m\le D^\delta$ eventually. The conditional mean
changes by $O(a^{-5})$. Since the class size times $m$
is $D+O(m)$, the unweighted sum changes after restriction
and multiplication by $m$ by $O(Da^{-5}+m)$. For shorter
intervals the trivial cost is $O(2^{a/2}+m)$. Summing
both parities and using partial summation against $1/x$
gives a uniform cost $O(a^{-5})$ per octave or subinterval.

For the all-visit test of (4) no path to $y\ge3$ visits
one. Thus $y\le x2^{-N}(10/3)^{N/2}$, giving
$\log x>N/8$. For first visits (5) gives
$\log x\ge\gamma N-O(1)$ even at one and two. Both tests
have $\log x\le\gamma N+\lceil\sqrt N\rceil$. On these
octaves every site through the delay exceeds $R$, since
$T^i x\ge x2^{-i}$. Consequently the delayed pair decides
the event by continuation, and the initial parity supplies
the sign. Take $\eta=\delta/64$ and sum $O(N)$ octaves.
This gives even $O(N^{-4})$. Averaging over the unit
classes gives the other assertion of (4).

## 5. Translating the binary prefix

Take the integer class of (2). With $i=J_d(a)$ the first
$d$ parities are fixed. Indeed starts differing by $2^d$
have differences divisible by $2^{d-t}$ after $t\le d$
steps by induction. The map on this class is
$$
 w=T^d x=3^i2^{-d}x+U,\qquad 0\le U\le3^d,\qquad
 \frac qx=\frac{3^{i+\ell}}{w-U}.
$$
The bound follows by iterating the affine update
$U\mapsto(3^bU+b)/2$ for each bit $b$. The images form
one progression of step $m=3^{i+\ell}$. Put
$v_*=v-d+\theta i$. On the support in (5) no target can
appear through date $d$, since $x2^{-d}>2^s$ for large $s$.
On subtracting $d,i$ from the two clocks the strip becomes
$[v_*,v_*+1)$ and the score has shift $z=(2i-d)/s$.

Conversely the unrestricted test in $w$ has support
$[2^{v_*}/C_0,2^{v_*+1})$ by (5). Every $w$ there in the
image class comes from a positive $x$ in the original
class, since $U\le2^{O(s)}$ while $v_*=\gamma s^2+O(s)$.
That $x$ is below $2^{v+1}$ and exceeds $2^v/(2C_0)$,
so no earlier hit interferes. This proves exact
correspondence of the contributing records. Replacing
$m/(w-U)$ by $m/w$ costs $O(2^{-v_*+O(s)})$ after summing
over the progression. On the bounded number of supporting
octaves the delayed sites again exceed $2^s$. Apply
Section 4 in $w$ with $m=2^{O(s)}$ to remove the odd
class at cost $o(1)$. Now (9) proves (2) on integers.

At $d=2s+2$ the orbit of one has $i=s+1$. For
$a=-3^{-1}\bmod 2^d$, $3a+1$ is divisible by $2^d$,
so $i=1$. Hence the two shifts are zero and $-2$.
The function $\Psi$ is odd and $\Psi(1)>0$ by strict
decrease of $\phi$ on the positive half-line.

## 6. Transferring the score to primes

By (5) we need only a fixed number of octaves
$(X,2X]$, $X=2^{v-r}$, with nonnegative integer $r$
bounded independently of $s$. On each use cutoff $K=2^s$.
The entrance triple of (3) determines the score. Continue
the path from the recorded site, including that site in
the first-visit test and adding the two elapsed counts.
A miss of $[1,K]$ is a miss of the list. The interval
label approximates $X/x$ with error $O(1/s)$ by using
either endpoint of the interval.

For (1) apply [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400 (2)]]
at the canonical map $(2,3)$ with row $x$, partition
size $s$, $\eta=(1-\alpha)/2$, and late date
$\lceil(\log X)/\gamma\rceil$. Both $K$ and $s$ are
$X^{o(1)}$. Discard the late pair. The two laws of $Z$
on unrestricted primes and integers are within $o(1)$
in total variation. The number of primes is asymptotic
to $X/\ln X$ by its hypothesis (1), summing the short
counts and allowing $O(\lfloor X^a\rfloor)$ end error
after division by the length for any fixed $\alpha<a<1$.

For (2) at $\ell=0$ take one class, prefix length $u=d$,
and the single unshifted row in
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (1)]].
Eventually $d\le(\log X)/100000$, $K\le X^{1/4800}$,
and $s\le X^{1/1000}$. The relative error there gives
the conditional comparison in (3). Conditioning odd
integers on this class gives exactly $I$. Estimate (D)
there with modulus $q$, starting point $X$, and length
$X$ gives the count in (3) since higher prime powers
cost $O(\sqrt X\ln^2 X)$ and $\ln p=\ln X+O(1)$.
For $\ell>0$ use (3) as a separate hypothesis.

In all cases take $q=1$ for the unrestricted experiment.
The integer sample has size $X/q+O(1)$. The comparison
of bounded scores times $X/x$ gives an $o(1)$ difference
of expectations. By the two sample sizes and the uniform
log estimate this is an $o(1)$ difference of the sums
weighted by $q/x$ and $\varphi(q)\ln p/p$. Adding the
octaves proves the prime assertions.
