---
name: theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions
desc: |
  Estimate the lengths where a prescribed label succeeds
  and a neighboring label fails. A fair pair, a delayed
  restart and an interval approximation give an absorbed
  heat kernel with a power error uniform over past grid events.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T19:50:23Z
---

# theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions

***

We prove (6) and (7) of the
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof|proof]]
and the comparison with centered averages. We use only
Sections 1 and 2 there up to the definition of the grid.
All constants may depend on the fixed finite list and fixed
intervals. A power saving $O(n^{-c})$ can have different
positive $c$ at different occurrences.

## 1. Cells at a common date

For each finite set of dates under consideration use a
common positive integer lift $y$ agreeing with $v$ through
one trit beyond the largest date. Take it larger than twice
the absolute range of the fixed intervals plus a sufficiently
large constant. This can be done independently of any
required upper bound on $y$. At date $n$ put
$$
 x_k^n(u)=\lfloor(y-u)2^n3^{-k}\rfloor,\qquad
 f_n(u)=\sum_k\mathbf1_{E_k^n}(u).
$$
Here $E_k^n$ means that starting at $x_k^n(u)$ gives a visit
at date $n$ with count $k$ and reversed parities in one of
the prescribed families. It need not be first. Use the empty
event for $k\notin[0,n]$. A successful input occupies
$(Y_n-w_{nk},Y_n]$ in the offset variable, independently of
the lift. Its length is its row weight. For large $n$ the
cells all lie in a common compact interval by strictness of
the tails. We can work on a fixed bounded interval $I$ of
positive length, taking one containing that compact interval
in its interior for full-line estimates.

Write $M=\rho(I)$. The row estimates give, for central
$|k-n/2|\le Cn^{.54}$,
$$
            |I\cap E_k^n|=M p_n(k-n/2)+O_I(n^{-3/4}).       \tag{1}
$$
There are at most two partially cut cells for this label.
Their lengths are exponentially small. The total integral
of all labels outside $|k-n/2|\le\sqrt n\ln n$ is smaller
than any inverse power by the row tail. Also
$\int_I f_n\,du=M+O_{I,P}(n^{-P})$ for every $P$. For this
last estimate sum the row recurrence in the proof and use
the exponentially small cell lengths on the entire support.

We will erase some initial forward steps before testing
success. Suppose there are $d$ steps still to run and the
required count there is $d/2+O(n^{.54})$, with
$d\gg n^{.998}$ or $d\asymp n$. An initial part of length
at most $d/8$ needs no strict tests. On any path satisfying
the terminal count, every reverse strict test involving that
part compares at most this count to a threshold at least
$\beta(7d/8-O(1))$, which is larger. The constant allows
for the fixed reverse prefixes. Earlier generated forward
steps have the same justification at their respective
remaining dates. For a group of erased steps we apply the
comparison at its beginning to the whole group. The required
finite reverse prefixes always lie in the terminal part of
the forward path. Thus each retained success test is a
function of the site and count after erasure and their future.

## 2. Fair pairs

At labels $k-g,k$, $g\ge0$, give the tracks initial counts
$g,0$ respectively. Conditional on the fractional part
$\zeta$ of $(y-u)2^n3^{-k}$, the inputs are
$3^gx+B,x$ where $x=x_k^n(u)$ and $B=\lfloor3^g\zeta\rfloor$.
On complete unit cells in the $x$ variable, $\zeta$ is
uniform and independent of the integer. At most two partial
cells are omitted. Thus for central counts we may take
$\zeta$ uniform independently of $x$ at exponentially small
cost. The law of $B$ depends only on $g$.

For the fair pair take the same $B$ and independent fair
low bits of $x$. Let $p_1(j),p_2(j)$ denote the adjusted
counts after $j$ steps, and $D_j=p_1(j)-p_2(j)$.
At any time the site of the track with larger adjusted count
is $3^{|D_j|}$ times the other site plus an integer $B_j$.
At a tie choose track one as the larger. Write
$\Gamma_j^2=|B_j|/(1+3^{|D_j|})$. Let $\mathcal S_m$ mean
that the two adjusted states, each consisting of its site
and adjusted count, have not merged by $m$.

We use `eng_pair_chain` and `two_paths_common_bits_clock`
in `paper/parts/p07_machinery/two_paths_common_bits.tex`.
Each marginal parity is fair given the preceding low bits.
The gap changes by a fair sign at its moves, with the move
decision known before that sign. The intercept stays integral
and $\mathbb E(\Gamma_{j+1}\mid\text{past})\le\kappa_0\Gamma_j+1$
for $\kappa_0<1$. Thus for $g=O(n^{.54})$, $|B|\le3^g$,
through $O(n)$ steps we may retain
$$
 |J_j^{(i)}-j/2|\le n^{.54}\quad(i=1,2),\qquad
                      \Gamma_j\le n^{10}                    \tag{2}
$$
at cost $O(n^{-9})$ by binomial concentration, the drift and
a union bound. Here $J_j^{(i)}$ counts only actual departures.

For $m\asymp n$, the subprobability law on $\mathcal S_m$
of $D_m/\sqrt n$ differs in distribution function, including
total mass, by $O(n^{-.01})$ from the positive part of the
absorbed kernel started at $g/\sqrt n$ at time $m/n$.
For $x,z>0$ its density by reflection is
$$
 p_t^+(x,z)=(\pi t)^{-1/2}
            \big(e^{-(x-z)^2/t}-e^{-(x+z)^2/t}\big),        \tag{3}
$$
with surviving mass $\operatorname{erf}(x/\sqrt t)$.
At $x=0$ this part vanishes. In particular the probability
of $\mathcal S_m$ with $D_m\le0$ is $O(n^{-.01})$.

Here are rate details. For $g\le n^{.3}$ use the uniform
upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]],
$O((1+g+\sqrt{\ln(2+\Gamma_0^2)})/\sqrt m)$, and the kernel
mass. Equal starts are immediate. The same upper bound
applies on restarting at a stopping time, since fresh low
bits remain fair and positive representatives can be chosen
arbitrarily large. For $g>n^{.3}$ stop on first approach to
$|D_j|\le n^{.3}$. The clock lemma with size parameter $n$
and a fixed sufficiently large constant gives
$$
        D_j=g+S_{Q'_j},\qquad |Q'_j-j/2|\ll n^{.95}
$$
up to the approach or $m$, off probability $O(n^{-8})$.
Here $S$ is a simple symmetric walk at the moves, continued
with fresh signs if necessary. The initial gap and intercept
meet the lemma's hypotheses by the given bounds.

Consequently no approach by $m$ lies between survival of
this walk above $\lfloor n^{.3}\rfloor$ through
$\lfloor m/2\rfloor\pm C n^{.95}$ moves, apart from that
exception. The two survival probabilities differ by
$O(n^{-.05}+n^{-1/2})$ by reflection and the binomial normal
approximation. A relative time change $b$ changes a normal
distribution function by $O(|b|)$ uniformly for small $b$.
The same argument at $m-\lfloor n^{.96}\rfloor$ bounds first
approach in the last $n^{.96}$ steps by $O(n^{-.04})$.
At any earlier approach, apply the upper bound above
conditional on the then current state satisfying (2).
Survival costs $O((1+n^{.3}+\sqrt{\ln n})/n^{.48})$.

On no approach the endpoint differs from the one at
$\lfloor m/2\rfloor$ moves by at most $n^{.48}$ off a
superpolynomial tail, using the binomial bound on all
increments in the allowed clock window. A threshold window
of this width costs $O(n^{-.02})$ by the largest binomial
atom. Reflection at deterministic time and barrier writes
the surviving distribution as differences of walk
distribution functions. Their normal errors are $O(n^{-1/2})$
and moving the barrier to zero costs $O(n^{-.2})$.
This proves the stated $O(n^{-.01})$ estimate.

## 3. Restarting the pair on an interval

We specify the comparison that allows the fair calculation
when only the initial interval in Section 1 is available.
Use `tracks_restart` in
`paper/parts/p02_two_starts/pair_law.tex`. For the track
with lesser count let the site be the floor of a uniform
point in an interval $\mathcal J$ of log length
$w=\log_2|\mathcal J|$. The other site is given by the
gap and intercept. With delay $r=\lfloor n^{.84}\rfloor$,
one step can be generated fairly and the lesser-count
interval replaced by
$$
                     \mathcal J_e=(3^{h(e)}/2)\mathcal J
$$
with a fresh uniform point, using the updated gap and
intercept. Here $h(e)$ is the increase in the smaller count.
The comparison holds for the joint sites and counts at
$r+1$ steps and their entire futures, with error
$O(r^{-4})+O((1+|B_j|)2^{-w})$. It requires $w\ge2r+1$
and $|D|+\log_2(2+|B|)\le r^{7/10}$ in the current state
and both one-step children.

Starting on an interval $J\subseteq I$ in the offset variable,
after $j$ generated steps the lesser-count interval is
$$
  2^{n-j}3^{-k+\min_i p_i(j)}(y-J).
$$
Write $u_i=k-p_i(j)$ for the two required remaining counts.
Its log length is
$\log_2|J|+\gamma(n-j)+O(n^{.54})$ on (2).
Its lower endpoint is at least $2^{\gamma(n-j)-O(n^{.54})}$
by the lift choice. The step conditions on gap and intercept
hold at every retained parent and both children. Indeed the
current size is $O(n^{.54})$ by (2), the one-step affine
rule changes that bound by at most a constant factor, and
$.54<.84\cdot.7$. Below we use $n-j\gg n^{.998}$ or
$n-j\asymp n$, with log lengths at least a positive constant
times $n^{.9}$. Thus the length and positivity requirements
hold and the translation errors are exponentially small.

Apply the comparison successively to the remaining tests,
retaining only good generated histories. At each step the
first $r+1$ steps have automatic strict tests by Section 1.
The comparison therefore covers the requested success tests,
including Boolean combinations for both tracks. It covers
an observation of the adjusted states at $m$ if this is at
least $r+1$ steps away. Telescoping the errors costs
$O(nr^{-4}+n^{-9})$ on the normalized interval. This uses
(2) on the generated fair chain, without conditioning the
original integer path on a prescribed earlier history.
The initial independent fractional-part replacement has an
additional error of order the reciprocal initial length.

Take $J=I$, $d=\lfloor n^{.998}\rfloor$, $m=n-d$ and
$|k-n/2|,|k-g-n/2|\le2\sqrt n\ln n$. To retain the
observation at $m$ generate just $m-r$ steps. Expose the
next $r$ low bits of the fresh lesser site. They are fair
up to exponentially small endpoint errors since the interval
has log length $\gamma(d+r)+O_I(n^{.54})$. They determine
the adjusted counts, their order and gap, and the affine
intercept at $m$. Given these bits each site lies on a
progression spanning
$$
                  2^d3^{-u_i}(y-I),\qquad u_i=k-p_i(m),
$$
with step $3^{p_i(m)-\min_a p_a(m-r)}$. The log step is
$O(r+n^{.54})$. The endpoint errors are at most
$2^{O(r+n^{.54}+\ln n)}$ by the old intercept bound, the
$r$ affine steps and rounding. Each interval has log length
$\gamma d+O_I(n^{.54})$, so replacing the endpoints costs
exponentially little. These bounds involve interval widths
and are independent of how large the lift is.

Erase the progression of each marginal after
$\lfloor\gamma d/4\rfloor$ more steps by
`eng_residue_lemma` in
`paper/parts/p07_machinery/ternary_digits.tex` with exponent
four. For an interval of $D$ integers and time $v'$ the
lemma permits any odd modulus through
$2^{\epsilon_*(4)\min(v',\log_2D)}$ and costs
$O(\min(v',\log_2D)^{-4})$ in variation on the site and
count. Our log step is $o(d)$, and $\gamma/4<1/8$ permits
the erasure by Section 1. Applying (1) at date $d$ on the full interval gives
the success fraction
$$
           \frac{M}{|I|}p_d(u_i-d/2)+O_I(d^{-3/4}).         \tag{4}
$$
Here $u_i=d/2+O(n^{.54})$. Formula (3) of the proof is
uniform in the count, and these cell widths are exponentially
small in $d$, so (1) applies even at the slightly wider
count range. In (4) we are testing just one marginal at a
time. There is no assertion of conditional independence.

Write $\mathbb E_f$ for expectation in the fair pair
including the law of $B$. For either $i$ with label
$k_i=k-g,k$, averaging (4) gives
$$
 \begin{split}
 |I\cap E_{k_i}^n\cap\mathcal S_m|
   &= M\mathbb E_f[\mathbf1_{\mathcal S_m}p_d(u_i-d/2)]
                                     +O_I(n^{-.501}),\\
 |I\cap E_k^n\cap E_{k-g}^n\cap\mathcal S_m|
   &\ll_I n^{-.501},\\
 |I\cap E_{k_i}^n\cap\mathcal S_m\cap\{D_m\le0\}|
   &\ll_I n^{-.501}.                                      \tag{5}
 \end{split}
$$
For the middle line bound the simultaneous probability by
the smaller marginal. Their required counts differ by
$|D_m|$, so it is
$O_I(d^{-1/2}e^{-cD_m^2/d}+d^{-3/4})$.
With $\delta=d/n$, the distribution function error of
Section 2 and bounded variation of the Gaussian test give
an upper bound after multiplication by $\sqrt n$ of
$$
 O_I\big(\delta^{-1/2}(\delta+n^{-.01})+
                         \sqrt n\,d^{-3/4}\big)
                       =O_I(n^{-.001}).
$$
Indeed (3) is at most $Cz$ for $m/n\ge1/2$, uniformly in its
initial position. The last line uses the nonpositive gap
bound in Section 2 and the uniform $O_I(d^{-1/2})$ in (4).

On merger by $m$ the two success tests agree up to a set
of length $O_I(nr^{-4}+n^{-9})$. To check this apply the same
restart to the conjunction of merger and differing successes.
In the last fresh comparison all tests through the $r$
steps are automatic under the specified counts. The other
tests are identical on merger since the residual sites and
required counts coincide. This also covers a discrepancy
due to a test on an earlier part of an original path.

## 4. Comparing many nearby inputs

We give a bound also permitting integer shifts in
$x_k^n(u)$ of size at most $n^D$ for any fixed $D>0$.
Use a contiguous block of labels of width $b=O(\sqrt n)$,
all within $O(n^{.54})$ of $n/2$, and denote its largest
label by $k_+$. On complete unit cells write
$(y-u)2^n3^{-k_+}=v'+\zeta$, $v'$ integral, $0\le\zeta<1$.
The sites with their initial counts are
$$
           3^j v'+\lfloor3^j\zeta\rfloor+w,\quad j=k_+-k,
           \qquad |w|\le n^D,\quad\text{initial count }j.
$$
Expose $m=\lfloor c_2 n\rfloor$ common low bits of $v'$,
taking $c_2>0$ sufficiently small. They are fair with
exponentially small error on $I$. Given them and $\zeta$,
equal adjusted states can be recognized since the slope in
the unread quotient is $3^{j+J_m}$.

For a state represented by label $k$ and shift $w$, its
progression after exposure spans
$2^{n-m}3^{-(k-J_m)}(y-I)$ with step $3^{j+J_m}$.
The endpoint error is at most $2^{O(m+\sqrt n+\ln n)}$.
In fact the shift and the affine addition cost at most
$3^m(n^D+2)$, with a further step for rounding.
The log length is at least $(\gamma-c_2)n-O(n^{.54})$,
since $0\le J_m\le m$. Choose $c_2$ so small that the
endpoint cost is exponentially small, the log step fits
the residue lemma with exponent four after
$\lfloor\gamma n/4\rfloor$ further steps, and
$c_2+\gamma/4<1/8$. These conditions are possible since
the log step is at most $\theta(c_2 n+O(\sqrt n))$.
All the initial and erased tests are automatic using the
original required count in Section 1. Every member of a
state has the same residual requirement $k_+-(j+J_m)$.
After erasing the progression the full-interval probability
of success is $O_I(n^{-1/2})$ by the row bound (4) of the
proof and the exponentially small lattice spacing. This
estimate is uniform in the exposed bits.

For the number $N_m$ of distinct adjusted states use
`short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex`. In its
notation the initial count range is $b$ and the initial
site errors from the common real part $v'+\zeta$ are at
most $1+n^D$. There are polynomially many inputs, so the
initial delay $i_0$ in that lemma is $O(\ln n)$ and
$$
                  \mathbb E(N_m-1)\ll (b+\ln n)/\sqrt n.   \tag{6}
$$
This is uniform in $\zeta$. The probability of any success
is therefore $O_I(n^{-1/2})$ by the state bound. Moreover
the length where any two success indicators differ is
$$
                  O_I\big(n^{-1/2}(b+\ln n)/\sqrt n\big),  \tag{7}
$$
since then some state succeeds and $N_m>1$, and
$N_m\mathbf1_{\{N_m>1\}}\le2(N_m-1)$. This bound holds
for the whole disagreement event even if the two compared
members are selected using the input itself.

## 5. Truncating the count of successes

For any three distinct ordered labels within $\sqrt n\ln n$ of the
center, the length in $I$ on which the two outer labels
succeed but the middle one fails is $O_I(n^{-.501})$.
Indeed apply (5) to the outer pair. Unless merged by $m$,
their simultaneous success has this bound. On merger,
adjust all three counts using a common origin so that
successful terminal counts must agree. If the middle state
is identical at $m$, a discrepancy costs the merger error
of Section 3. Otherwise one of the two pairs with a
successful endpoint has a nonpositive signed gap and
distinct states, since the outer states agree. Apply the
last line of (5).

At each $u$ give every successful label in this central
range the cell $[(k-n/2)/\sqrt n,(k+1-n/2)/\sqrt n)$ in
label space. Let $U$ be the union of the cells, and put
$$
 V=\int_{x<z<y'}\mathbf1_U(x)(1-\mathbf1_U(z))
                         \mathbf1_U(y')\,dx\,dz\,dy'.
$$
Triples using the same cell twice cannot contribute. There
are $O(n^{3/2}(\ln n)^3)$ triples of distinct labels, each
with volume at most $n^{-3/2}$. Therefore
$\sqrt n\int_I V\,du=O_I(n^{-.001}(\ln n)^3)$.
Also $\sqrt n|\{u\in I:U\ne\varnothing\}|=O_I(\ln n)$
by Section 4 on $O(\ln n)$ blocks.

For $a=n^{-.00025}$ remove length $a$ from each end in
order of occupied mass, using the empty set if $|U|\le2a$.
Every hole between the resulting cut points contributes
at least $a^2$ times its length to $V$. The set therefore
differs from an interval by at most
$2a\mathbf1_{\{U\ne\varnothing\}}+V/a^2$ in length.
For an interval the length outside its translate by $h$
is the smaller of its length and $|h|$. The error of that
identity for $U$ is bounded by three times the preceding
symmetric difference, uniformly over translations. Returning
to integer labels gives for every integer $g$
$$
 \left\|\min(f_n,|g|)-\sum_k
          \mathbf1_{E_k^n\setminus E_{k-g}^n}\right\|_{L^1(I)}
                         =O_I(n^{-.0001}).                  \tag{8}
$$
Indeed $h=g/\sqrt n$ and the factor $\sqrt n$ in the
integrated estimates restores the counts. Restoring outer
labels costs at most three times their integral. Rounding
a truncation down by at most one costs $O_I((\ln n)/\sqrt n)$
on the central support, plus the outer integral.

Take $g=\lfloor s\sqrt n\rfloor$ for $0\le s\le(\ln n)/4$.
For $g>0$ sum (5) over the central labels $k$. Both labels
are within $2\sqrt n\ln n$ of the center. The integrated
transition from failure to success is the first line there
for $k$ up to the simultaneous success and merger errors.
All terms have the same fair pair law since $g$ alone
determines the distribution of $B$. Thus
$$
 \int_I\min(f_n,s\sqrt n)\,du
    = M\,\mathbb E_f\left[\mathbf1_{\mathcal S_m}
        \sum_{k\in\mathbb Z}p_d(k-J_m^{(2)}-d/2)\right]
                                   +O_I(n^{-c}).
$$
The omitted Gaussian tails in extending the sum cost less
than any inverse power by binomial concentration of
$J_m^{(2)}$. The sum is $1+O(d^{-1/2})$ uniformly by
integration of the absolute Gaussian derivative. Section 2
gives survival $\operatorname{erf}(s)+O(n^{-c})$, since
$m/n=1-O(n^{-.002})$ and the normal distribution function
has a uniform scale bound. At $g=0$ rounding alone suffices.
Subtract from the integral of $f_n$ to obtain
$$
     \int_I(f_n-s\sqrt n)_+\,du
            =M\operatorname{erfc}(s)+O_I(n^{-c}).           \tag{9}
$$

## 6. From the raw rows to spatial averages

Let $H$ be large and put $N_\pm=\lfloor H/\gamma\pm H^{.6}\rfloor$.
Let $\mathcal A$ denote either averaging on a grid of spacing
$q2^{-H}$ or averaging on a centered interval of radius
$q2^{-H}$. We allow $q$ in a fixed compact positive range.
The result we need is
$$
                  \|\mathcal A\rho-f_{N_-}\|_1=O(H^{-c}).   \tag{10}
$$

First compare $f_{N_+}$ with $f_{N_-}$. Put $b=N_+-N_-$
and $r=\lfloor b/2\rfloor$. For each central label $k$ at
$N_+$ compare to $k-r$ at $N_-$. The initial $b$ low bits
of $x_k^{N_+}$ are fair up to exponentially small endpoint
errors on the full compact interval. For a fair word of
length $b$ the multiplier has mean one and the forward
additive offset $U_b$ has mean $b/4$, by the independent
affine steps. Therefore off length $O(H^{-3})$,
$$
        |J_b-r|\le H^{.35},\qquad U_b+3^{J_b}2^{-b}\le H^4
$$
by the binomial tail and Markov's inequality. The successor
after $b$ steps differs from $x_{k-J_b}^{N_-}$ by a shift
of size at most $2H^4$ by the affine identity. Success is
exactly the remaining test since the erased strict tests
are automatic. Compare to the canonical label $k-r$ by
(7) on the family of width $O(H^{.35})$. The cost per
label is $O(H^{-1/2-.15})$ besides the discarded event.
Sum over $O(\sqrt H\ln H)$ central labels and discard both
outer integrals by the Gaussian bound. This gives
$\|f_{N_+}-f_{N_-}\|_1=O(H^{-c})$.

Averaging contracts $L^1$. At $N_-$ each central successful
cell has width at least $2^{-H+c'H^{.6}}$, so the relative
boundary loss in averaging it is exponentially small in
$H^{.6}$. At $N_+$ the central widths are at most
$2^{-H-c'H^{.6}}$. For centered averages, moving the cell
mass to its endpoint costs in $L^1$ at most the mass times
the width divided by the averaging radius. For the grid
only cells meeting a grid boundary matter. At most two
cells per count meet a given boundary and there are
$O_q(2^H)$ boundaries in the compact range. The total cost
is again exponentially small in $H^{.6}$ after summing
central labels. The outer labels cost their integral in
both comparisons.

For later use we give the stronger last comparison
$$
            \|\mathcal A\rho_{N_+}-\mathcal A\rho\|_1
                             =O_P(H^{-P})\quad(P>0).        \tag{11}
$$
Take one fixed prefix of length $a$. At strict length
$l>N_+-a$ use the signed errors (1) of the proof for
counts $|k-l/2|\le l^{.55}$. For these
$l-\theta k\ge H+c'l^{.6}$ for all large $H$, since
$\gamma l-H$ is bounded below by a positive multiple of
$l^{.6}$ on this range. Thus the lattice term there is at
most $2^{-H-c''l^{.6}}$. Pulling an averaging interval
back by the fixed affine prefix gives length $O(2^{-H})$.
Dividing by the averaging length, the central errors cost
$O_P(l^{1-P}+l2^{-c''l^{.6}})$ in $L^1$ on the compact range.
The other counts cost $O_P(l^{-P})$ in total variation by
the bound (4) of the proof on both adjacent rows. Summing
over counts telescopes the row differences. Sum over $l$,
increasing $P$ as needed, and then over the fixed list.
At fixed averaging length the passage to the limiting row
is valid by atomlessness and bounded support. This proves
(11) and hence (10). Taking $H=j$ transfers (9) to (6)
of the proof and gives the asserted comparison of averages.

## 7. Earlier grid events

Keep $n=n_j$, $p=n_i$, $j/i\to a>1$ as in the proof.
Take $l=\lfloor n^{.9}\rfloor$ and $m=n-p-l$. With
$g=\lfloor s\sqrt n\rfloor$, $0\le s\le(\ln n)/4$, start
from (8) tested by the weight $0\le W\le1$ constant on
$\mathcal D_i$. We work on a compact interval containing
all success cells at both dates. Discard the outer success
labels at date $n$ and use the pair at $k-g,k$.
The case $g=0$ follows by the same comparison with zero
truncation and the rounding bound below.

Partition that interval into cells of length
$2^{-\gamma p-n^{.6}}$. Remove the end cells and those
meeting a boundary of $\mathcal D_i$. Their total length
is at most a constant times
$2^{i-\gamma p-n^{.6}}$, exponentially small in $n^{.6}$
since $p=\lfloor i/\gamma-i^{.6}\rfloor$ and $\gamma<1$.
This remains negligible summed over all central labels.
The weight is constant in each retained cell.

Generate $m$ fair steps by the repeated comparison of
Section 3 on each such cell. No state at $m$ needs to be
observed, so the test uses the fresh pair directly after
the last generated step. The least log length through the
comparison is at least
$\gamma l-n^{.6}-O(n^{.54})$ and the delays and erasures
are allowed since the remaining length is at least $p+l$.
The initial fractional part has the same uniform law up to
exponentially small cost on each cell. Conditional on the
generated history put
$$
 u_1=k-g-J_m^{(1)},\quad u_2=k-J_m^{(2)},\qquad
                  u_2-u_1=D_m .
$$
The lesser-count site is
$\lfloor(y-u')2^{p+l}3^{-\max(u_1,u_2)}\rfloor$ for
$u'$ uniform in the same cell. The other is given by the
generated gap and intercept. In particular the weight
has the same value at $u'$. The fair history has one law
independent of the cell and of $k$. Recombine the cells
into the full compact interval and restore the bounded
weight, with the negligible endpoint and boundary costs
above, **before exposing further bits**.

On this full interval and for each retained history, the
inputs differ from $(y-u')2^{p+l}3^{-u_i}$ by at most
$2^{O(n^{.54})}$ by (2). The lesser interval has log length
$\gamma(p+l)+O(n^{.54})$. Hence the first $l$ low bits of
each input are marginally fair up to exponentially small
errors, since the multipliers in the lesser integer are
odd. This estimate is used unweighted to bound errors in
absolute length and therefore remains valid as an upper
bound with $W$. Except on length $O(n^{-3})$ the count
through $l$ differs from $\lfloor l/2\rfloor$ by at most
$n^{.475}$ and the additive offset is at most $n^4$,
using the same marginal estimates as in Section 6. The
initial error contracts by $2^{-\gamma l+O(n^{.475})}$
and becomes $o(1)$. The erased tests are automatic.

At remaining date $p$ each successor therefore belongs to
the family of labels within $2n^{.475}$ of
$a_i=u_i-\lfloor l/2\rfloor$ and shifts of size at most
$2n^4$. The $a_i$ differ from $p/2$ by $O_a(n^{.54})$.
Use (7) at date $p$ separately on the two families. The
cost of replacing each test by $E_{a_i}^p$ is
$O_a(n^{-1/2-.025})$ in length. This permits the actual
successor to depend on the input. No independence of the
two successor choices is used.

After summing errors over the $O(\sqrt n\ln n)$ central
labels, the tested integral of $\min(f_n,s\sqrt n)$ is
therefore, up to $O_a(n^{-c})$,
$$
       \mathbb E_f\int W(u')\sum_k
           \mathbf1_{E_{a_2}^p\setminus E_{a_2-D_m}^p}(u')
                                                      \,du'.
$$
The index $a_2$ is $k$ minus the same random shift throughout
this expectation. Extending the sum to all labels costs
less than any inverse power from the binomial tail of
$J_m^{(2)}$ and the row tail at $p$. Indeed $k-n/2$ is
$a_2-p/2$ plus the centered binomial and a bounded rounding
error. The same estimates allow restoring the discarded
histories at cost $O_a(n^{-c})$ since the unrestricted sum
is bounded in integral by $\int f_p$. Shift the summation
index and apply (8) at $p$ with the signed gap $D_m$.
We obtain
$$
               \int W\,\mathbb E_f\min(f_p,|D_m|)\,du'.
$$

Replace $|D_m|/\sqrt n$ by the absorbed law at time $m/n$
from $g/\sqrt n$. The atom at zero corresponds to merger.
The distribution function error of Section 2, including
the wrong-sign event, costs $O_a(n^{-.01}(\ln n)^2)$.
Indeed we may first retain central labels at $p$, so the
support has length $O_a((\ln n)/\sqrt n)$ and the scaled
multiplicity is $O_a(\ln n)$. The outer integral is
negligible by the Lipschitz bound for truncation.

For the absorbed kernel,
$$
       \mathbb E_x\min(s,Z_t)=\mathbb E_s\min(x,Z_t).        \tag{12}
$$
Indeed $\int_0^\infty p_v^+(x,z)\,dv=4\min(x,z)$ by
integrating (3), for instance by differentiation in its
two distance parameters. Symmetry and the semigroup law
turn either side of (12) into
$\tfrac14\int_t^\infty p_v^+(x,s)\,dv$. At zero the formula
holds directly. This gives the integrand
$\sqrt n\,P_{m/n}h_{g/\sqrt n}(f_p/\sqrt n)$ before the
weight. Replacing $g/\sqrt n$ by $s$ costs at most one in
unscaled value on the central support, plus the negligible
outer integral. By (12) the semigroup expression is
1-Lipschitz in the unscaled input. Finally (10) at $i,j$
replaces the counts by their grid densities. This proves
(7) of the proof with a power error uniform over $W$ and
the stated range of thresholds.
