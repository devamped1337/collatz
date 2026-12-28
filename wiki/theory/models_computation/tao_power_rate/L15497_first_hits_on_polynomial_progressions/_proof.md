---
name: theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/_proof
desc: |
  Center fair count paths in separate classes when their initial
  gaps exceed the square-root scale. Transfer finite histories
  and remove their grids with a bound for both clock shifts.
  Use independent final Gaussian increments to average labels.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/_proof

***

Proof of [the comparison and its consequences](_index.md).
Use L14130 for densities, L14131 for time, L14135 for
coalescence with counts and L13795 for visitor supply. In
`paper/parts/p02_two_starts/` the manuscript inputs are
`polynomial_samples.tex` (P), `erased_digits.tex` (E) and
`several_tracks.tex` (S). We use their proofs and propositions
at their recorded standing. The [word estimates](transfer.md)
include the application of the finite-place rational Subspace
Theorem. The unrestricted label law alone does not imply the
required conclusion on a prescribed class.

## 1. Boxes and labels

For a uniform positive start up to a growing bound, L14130
gives limiting probabilities of first sites and a probability
distribution on the countable meeting components by mapping
the tilted minimum to its component. A particular component's
avoidance mass is its total mass minus the masses of first sites
in it. The resulting probabilities sum to one, so the label law
converges in total variation to $\nu$. Every label indicator
is unchanged by $T$ outside $F$ on positive inputs. Extend
indicators of positive-input labels by zero at nonpositive
integers to obtain marks in S. The cemetery mass vanishes
on the boxes below, also in the terminal comparison by its
positive residual height.

Work first on a fixed product box inside $\Omega$ where every
leading form and the absolute value of one partial derivative
per form are bounded below by positive constants. Such boxes
cover all but arbitrarily small volume by Jordan measurability,
positivity almost everywhere and
$\sum_j w_j u_j\partial_j L_i=D_i L_i$. Use finitely many
disjoint boxes at a time. The mesh of the conditional lattice
is $q_j X^{-w_j}=X^{-w_j+o(1)}$, so all volume comparisons
also hold for this sample. On a box all starts are eventually
positive. Each $L_i^*(\mathbf u)$ has bounded density on a
compact positive interval by slicing along the chosen coordinate.

## 2. Moving initial positions in a cell

Use the [conditional word estimates](transfer.md) with buffer
$R=\lceil N^{2/3}\rceil+16\max|j_i|$. Pass to a subsequence
on which every initial difference divided by $M$ converges in
the extended reals. Put finite differences in the same class
$C$. Choose an integer center $B_C$ equal to one initial $j_i$
in the class. Its centered positions $(j_i-B_C)/M$ converge
and the distances between centers divided by $M$ diverge.
Independent systems for these classes give the moving Brownian
law up to $o(1)$ meeting probability across classes by the
Brownian maximal bound over the fixed total time. We justify
the same separation in the fair word comparison.

During a stage ending at $d$, remove the maximal common power
of two in each truncation to weights at least $d$. Its coefficient
row $a_i$ now has an odd entry. Here $a_i$ denotes a row only
in this section. The row grouping by ratios in $3^{\mathbb Z}$
is precisely the original grouping by $G$, by comparing the
removed powers. The rows can have signed entries. At an interior
point $\mathbf u$ the column with entries
$A^{w\cdot\alpha}\mathbf u^\alpha$ pairs positively with
each row for sufficiently large fixed $A$ by positivity of the
leading forms. Approximate by a rational column and scale to a
primitive integer column. Complete it to a unimodular matrix
as last column. Right multiplication of the rows by this matrix
and inverse multiplication of the fair word vector preserve the
products and uniform law modulo $2^l$. All last entries are now
positive.

For a cell of length $l$ with $\gamma l/N\to s>0$, let $p_i$
be its input integers, $|p_i|\le R/8$, with convergent centered
positions $(p_i-B_C)/M$. For independent fair column words
$W$, run from $y_i=3^{R+p_i}a_i W\bmod 2^l$. At scaled time
$\gamma v/N$ use the positions
$$
 \frac{p_i-B_C+J_v(y_i)-v/2}{M}.
$$
Interpolate and scale the time interval to $[0,s]$.
Within a single class their law converges by S,
`tracks_coalescing_rows`. Indeed absorb the common factor
$3^{R+B_C-\lceil N^{2/3}\rceil}$ into the uniform words, an
invertible operation. The theorem now has precisely centered
inputs of size $O(\sqrt N)$, fixed rows and fair words.
This gives joint tightness for all classes.

For independence we check the cross variations. Reveal all
columns one low bit at a time. The next parity on each row is
conditionally fair by its odd entry, so the centered increments
before division by $M$ are martingale differences equal to
$\pm 1/2$. Partial sums of pair products differ from their
predictable sums by $o_{\Pr}(N)$ uniformly, by the maximal
inequality and terminal variance $O(N)$. For nonproportional
rows a fixed nonzero two-column minor $H$ bounds the density
ratio of the two words relative to independent words by
$2^{2\nu_2(H)}$. Apply the adjugate to differences of solutions
after removing the odd multipliers. Thus the independent parity
product estimate $o_{\Pr}(N)$ transfers.

For proportional rows from distinct classes use a common
primitive row giving a fair word $y$. Write their sites as
$c_i3^{R+p_i+e_i}y$ for fixed $c_i>0$ prime to six and
$e_i\ge0$, choosing representatives freely for low-bit tests.
The slope difference in exponents after $v$ steps is
$$
 D_v=p_1+e_1+J_v(y_1)-p_2-e_2-J_v(y_2).
$$
It starts at distance much larger than $\sqrt N$ from zero
and remains outside $[-N^{0.3},N^{0.3}]$ with probability
$1-o(1)$ by the martingale maximal bound. The input difference
can exceed the range in S, `tracks_large_slope_ratio`. Here
is the needed adaptation of case (1) of its proof.

Begin blocks of $k=\lceil N^{0.15}\rceil$ steps after
$v_0=\lceil N^{0.7}+10R\rceil=o(N)$. Outside probability
$o(1)$, at all block starts both counts deviate from $v/2$
by at most $N^{0.54}$ and both affine offsets $U_v$ are
at most $N^{10}$, by binomial tails and $\mathbb E U_v=v/4$.
Order the sites $x_a,x_b$ at such a start by decreasing slope
in the unread quotient, with reduced slopes $L,L'$.
Then $\log L=\theta|D_v|+O(1)<v$ since
$|D_v|\le R/4+2N^{0.54}+O(1)$. The intercept
$I=L'x_a-Lx_b=L'U_v(y_a)-LU_v(y_b)$ cancels the common
original argument exactly.

Fix the two counts, order and $\lfloor I/L\rfloor$ with the
bounds just given at this start only. There are polynomially
many tuples since each count has at most $v+1$ choices and
$|I|/L\le2N^{10}$. For any specified residue of $I\bmod L$
the joint mass **including the tuple** is at most
$N^{10}/L+2^{-v}$. Indeed the congruence fixes $2^v U_v(y_a)$
modulo $L$ by coprimality. Each possible numerator determines
at most one parity word at the fixed count. To see this, the
numerator for $p$ ones in positions $t_1<\cdots<t_p$ is
$\sum_{h=1}^p 2^{t_h}3^{p-h}$. Its binary valuation gives
$t_1$ and subtraction gives the rest inductively.

Given the past, $x_b$ has fresh fair low bits, and
$L'x_a=Lx_b+I$ determines the other word. Over the $L$
consecutive possible intercepts in this tuple the uniform
average gives independent words up to $O(2^k/L)$ since $L'$
is odd. By the parity bijection the average probability of a
disagreement fraction outside $1/2\pm N^{-0.05}$ is at most
$2\exp(-2kN^{-0.1})+O(2^k/L)$. The joint mass estimate costs
a factor at most $N^{10}+1$ to use this average. For
$\log L>N^{0.2}$ this survives summation over all tuples and
blocks. Thus outside vanishing probability every complete
block contributes $O(kN^{-0.05})$ to the product sum.
The initial and partial blocks cost $O(v_0+k)$. This proves
vanishing scaled cross variations.

For precision, in any subsequential limit all coordinates are
martingales in the joint path filtration. Test the discrete
identities against bounded continuous functions of finitely
many past positions and pass to the limit using bounded fourth
moments from the marginal binomial laws. The same argument for
cross products gives zero cross brackets between classes, since
the scaled predictable sums are bounded and vanish in probability.
Within a class brackets are determined by its path law, as limits
of quadratic sums. They are time on the diagonal, elapsed time
after contact within a group, and zero for different groups.
Until the next contact one representative per occupied position
in each group thus has identity bracket matrix. Brownian
characterization up to that stopping time, followed by the
same argument for the surviving representatives, gives the
product of coalescing systems. This is the martingale identification
in S, `tracks_coalescing_rows`. There are only finitely many
mergers. The result holds along every converging list of centered
inputs and composes over fixed subdivisions by continuity of the
transition laws under the coupling of S,
`tracks_coalescing_rows_supplements`.

## 3. Histories of exact records

We give the choices in P, `lem_sample_to_brownian`, since weak
convergence of a count path alone cannot test the integer clocks.
Use scaled time $\gamma t/N$ and round boundaries to even steps,
with the same rounding at coincident boundaries. In a stage
$(d',d)$ start observation at $\xi$ in the first stage and
$d'+\upsilon$ later. Stop at $d-\upsilon$ for a continuing
particle, at $D_i-\delta-\gamma\epsilon$ for a terminating
one. Hold exponents fixed in the gaps and up to $D_i-\delta$
on termination. Take $\xi,\upsilon<\min(g,w_*)/8$,
$\delta<\upsilon/3$ and $0<\gamma\epsilon<\upsilon-\delta$.

The entrance, holds and switches are in
[Sections 2–3 of the word estimates](transfer.md).
During observation use the reduced truncation, switching back
to the full polynomial at the end. Divide observations into
intervals with a delay after each. At each interval end round
the output in centered units to a grid of mesh $a$ with points
$an$, $|n|\le L$, using coordinates relative to that particle’s
limiting centered start $u_i$. Count a nearest point outside
as failure. For each retained point use
$B_C+\lfloor M(u_i+an)\rfloor$.
All deterministic grid inputs obey $|p_i|\le R/8$ eventually.
The interval shift from $j$ to $j'$ over length $l$ is
$(l,l/2+j'-j)$ in the clocks. The entrance shift is
$(s,s/2+j_i)$ at step $s$. The switch shifts cancel, so the
total shift from the actual start to the full terminal anchor
at exponent $j$ is
$$
                 (\tau_D,\tau_D/2+j).
$$
All identities concern first hits, since both compared prefixes
avoid $F$ through the delay. They telescope even for overlapping
delays. A miss keeps its component.

Here is an explicit order for making the total error small.
Fix a tolerance $\alpha>0$. All subdivisions and grids below
are fixed before taking $X\to\infty$.

1. In the entrance bound first choose the discarded mass small,
   then choose $\xi$ small so that the total entrance error has
   limsup below $\alpha$ and $\sqrt\xi<\alpha$.
2. For continuing intervals and the following holds the
   single-polynomial upper margin $g/2$ is available. Choose
   positive delays and sufficiently short intervals with sum
   of length and delay inside the single-run allowance and
   below $gN/8$. Use a fixed partition by equal proportions
   that works also at $\upsilon=0$. For a delay $r=c_r N+O(1)$
   the rounding failure per deterministic preceding value on
   coverage costs $O((1+aM)/\sqrt r)+o(1)$. Sum over the
   preceding grid without conditioning on selection. Choose
   each mesh in succession small enough for its allotted
   error and $\sum a<\alpha$, then its cutoff large enough
   for the centered binomial and normal tails. This works
   uniformly for small $\upsilon$ since interval lengths stay
   bounded below in scaled units. Sum switch errors over these
   same finite lists.
3. Choose $\upsilon$ small enough for the holds to fit the
   allowance and for their summed errors, each
   $O((1+\sqrt{2\upsilon N/\gamma})/\sqrt r)+o(1)$,
   to have limsup below $\alpha$. Require
   $\sqrt\upsilon<\alpha$.
4. For **each** fixed $\delta<\upsilon/3$ choose terminating
   intervals, delays and grids as in step 2 with upper margin
   $\delta$, length plus delay below $\delta N/4$ and
   $\sum a<\alpha\sqrt\delta$. Then choose $\epsilon$ small
   enough for the final holds and their summed errors and for
   $\gamma\epsilon<\min(\upsilon-\delta,\alpha^2\delta)$.

For the simultaneous sparse comparison use bins of side
$X^{-b}$ with $b=\delta+\gamma\epsilon/4$, and
$\omega=\gamma\epsilon$. A monomial of weight $d$ is used no
later than $d-\delta-\gamma\epsilon$ since
$b+3\omega/4=\delta+\gamma\epsilon<\upsilon$. Thus the required
margins hold. Coupling the real point to the conditional lattice
by rounding to its mesh costs $O(\sum_j q_j X^{-w_j})$ for
box boundaries and $O(\sum_j q_j X^{b-w_j})$ for bin boundaries.

For a deterministic terminal exponent $j$ on the grid put
$A=2^{h_D}3^j=X^{\delta+o(1)}$. The terminal full anchor is
the floor of $A L_i$ at the normalized lattice point plus an
error inside the floor of size $O(X^{\delta-g+o(1)})$.
The leading argument varies by $O(X^{\delta-b+o(1)})$
within a bin. Both vanish. Bounded density for $L_i$ gives
probability $O(\eta)$ of $A L_i(\mathbf u)$ being within
$\eta$ of an integer. Taking $\eta=o(1)$ larger than the
errors plus another variation bound proves constancy of the
floors off bins of vanishing mass, simultaneously at all
finitely many deterministic grid values.

For each nonexit history take the product of its transition
indicators at the specified deterministic inputs. Any bounded
unit test of the whole terminal record vector, including the
shifts, is a bin weight up to the preceding error. Use
[Section 4 of the transfer](transfer.md) with a common
refinement making the sum of errors over histories below
$\alpha$ in the limit. This gives independent fair column
lists and one independent real point. Section 2 now transfers
the **probabilities of the finite histories** to Brownian
motions with holds and rounding. Random intermediate centered
inputs can first be restricted to compact sets by the martingale
bound. Each rounding boundary has zero limiting mass because
the particle has moved for positive time since the previous
decision and has a normal marginal increment. Integer rounding
changes scaled inputs by at most $1/M$. For each fixed history
the integral of the test at its terminal floors may still vary
with $X$. It is bounded by one, which suffices for uniformity.

## 4. Normalizing the terminal floor and removing grids

For fixed terminal exponent $j$ set $v=\lfloor A L_i^*(\mathbf u)\rfloor$.
The leading floor equals $2^{a_i}3^{b_i}v+I$ with
$0\le I<2^{a_i}3^{b_i}$. Each integer $v$ in its range has
mass $O(1/A)$, so for $r=\lfloor\delta N/2\rfloor$ the low
$r$ bits have bounded density ratio to uniform, also after
multiplication by the fixed factor. L14135 removes every
possible shift with probability $1-o(1)$ simultaneously.
Halve $a_i$ times. Comparing $v,3^{b_i}v$ with initial counts
$0,b_i$ gives equal times and raw count difference $-b_i$
in the latter minus the former. Both paths stay above $F$
through the comparisons by their heights $\delta N+o(N)$.
This gives precisely $\mathcal R_i^*(j)$.

For any two exponents $j,j'$ in fixed compact centered ranges,
$$
 \Pr_{\mathbf u}\{\mathcal R_i^*(j)\ne\mathcal R_i^*(j')\}
 \ll\min\left(1,\frac{1+|j'-j|}{\sqrt{\delta N}}\right).
$$
Indeed take $j'=j+d$, $d\ge0$, and write
$A L_i^*(\mathbf u)=v+w$ with $0\le w<1$. The joint law of
$(v,w)$ is dominated by a constant times a uniform integer
on $[cA,CA]$ times a uniform fraction for some fixed $0<c<C$.
Under this product fix $w$. The pair is
$v,3^d v+\lfloor3^d w\rfloor$, with normalized intercept
below one. Apply L14135 on $r$ bits as above. Agreement with
initial counts $0,d$ gives equal raw times and cancels the
extra $d$ in the translated count. No sum over $3^d$ shifts
is needed.

Couple a gridded particle with its unrounded copy in the same
coalescing group whenever both move, using deletion consistency
and restarting after cuts. When both move the mean absolute
gap is unchanged by order preservation and the martingale
property. A hold of duration $u$ increases it by at most
$\sqrt u$, rounding by at most the mesh in scaled units.
Use unbounded grids for this estimate after charging exits.
First remove terminating grids and final holds only. Continuing
particles belong to other groups and can stay matched. The
mean terminal integer discrepancy is at most
$1+M(\alpha\sqrt\delta+\sqrt{\gamma\epsilon})$. The preceding
bound conditional on the motions costs $O(\alpha)+o(1)$ after
enlarging compact centered ranges. Next remove earlier grids
and holds. At the middle third of the last stage the mean gap
is $O(\sqrt\xi+\sqrt\upsilon+\alpha)$. Both move uninterrupted
through that third, of length at least $g/3$. Reflection gives
failure to meet of order at most this gap bound divided by
$\sqrt g$. On meeting the terminal integers coincide.
Continuity of the fixed grid histories allows the moving
starting positions on each extracted subsequence. The resulting
$O(\alpha)$ limsup bound depends only on the fixed list and
box. For each sufficiently small fixed $\delta$ extract from a
subsequence realizing the limsup. The early choices of $\xi$
and $\upsilon$ can be made uniformly in the centered positions
by translating each particle’s cutoff interval to its own
initial centered position. Only the number of retained grid
points enters the error sums. Sending $\alpha$ to zero proves
the integer comparison in the stated order.

## 5. Reading the partition

First use the integer comparison. Conditional on the motions,
$v=\lfloor A L_i^*(\mathbf u)\rfloor$ is dominated by a
constant times uniform on $[1,CA]$. On compact centered ranges
$\log A=\delta N+o(N)$ for fixed $\delta$. By L14131 at
$CA$, on the submeasure of finite hits,
$$
 \gamma t_F(v)=\log A+O_{\Pr}(\sqrt{\delta N}).
$$
The domination constant is independent of $\delta$. This
tightness holds with $N$ tending to infinity first and then
$\delta$ decreasing to zero. Restoring shifts gives
$C_i=Z_i(D_i-\delta)-z_i+O_{\Pr}(\sqrt\delta)+o(1)$.
The last Brownian increment also has size $O_{\Pr}(\sqrt\delta)$.

On the actual sample a finite hit at time $t$ has no repeated
site before the hit. Hence
$$
 0\le \sum_{v<t,\ T^v x\ {\rm odd}}
 \log\left(1+\frac1{3T^v x}\right)
 \le \frac1{3\ln2}\sum_{r=1}^t\frac1r .
$$
The product formula gives
$t=\log x+\theta J_t(x)+O_F(\log(t+2))$.
Use $\log P_i(\mathbf n)=D_iN+O(1)$ on the box and
$t=O_{\Pr}(N)$ on finite hits. This yields
$C'_i-C_i=o_{\Pr}(1)$ there.

Particles merged by $D-\delta$ have the same $D,L^*,j$,
so their adjusted times, sites and adjusted counts coincide
on hits. For each eligible pair the probability of a merger
only in the last $\delta$ is $O(\delta/g)$ uniformly in its
starting gap. Condition at the start of the last stage and
differentiate the nonmeeting probability
$\operatorname{erf}(x/(2\sqrt s))$ in duration $s\ge g/2$.
Different top weights give time gaps of order $N$. For equal
top weights a tie of adjusted times forces an endpoint gap
tending to zero outside vanishing subprobability in the ordered
limits, since the $z_i$ cancel the clock centerings. The mass
of distinct blocks at gap at most $\rho$ is $O(\rho/\sqrt g)$.
For a pair in one group the noncollision submeasure is bounded
by the free Gaussian law, and across groups the increments are
independent. Deletion gives the pair argument with all other
particles present. This proves the partition identification
before the final averaging.

## 6. Averaging with clocks retained

Fix $0<2\delta<h<g/4$. Freeze the displacements and partition
used in a bounded Lipschitz test at the respective times $D-h$.
The expected cost on the unit test ball is
$O(\sqrt h+h/g)$ by the preceding estimates. Continue one
representative per frozen block independently to $D-\delta$
for the terminal labels, charging any subsequent mergers to
the same error. This construction is possible jointly because
different top weights never interact. All members of a frozen
block use the same normalized terminal integer.

Conditional on frozen paths, that integer has form
$\lfloor2^{w+\theta\lfloor z\sqrt N\rfloor}L^*(\mathbf u)\rfloor$
with $w=h_D+\theta B_C$ and $z$ normal of mean the frozen
centered position divided by $2\sqrt\gamma$ and variance
$(h-\delta)/(4\gamma)$. Replace this variance by $h/(4\gamma)$
at total variation cost $O(\delta/h)$. Restrict the means to
a compact set using marginal tightness. For a fixed label
indicator $f$, S, `tracks_normal_averages` gives
$$
 \left\|\int \psi(z)
 f\big(\lfloor 2^{w+\theta\lfloor z\sqrt N\rfloor}u\rfloor\big)
 \,dz-\nu(f)\right\|_{L^2(du)}\longrightarrow0
$$
on every fixed bounded positive interval, first in limsup
as $N\to\infty$ then as $\delta\downarrow0$. Here $\psi$
is the resulting normal density. The estimate is uniform on
the compact mean set, the variance is fixed and positive, and
$w/N\to\delta$ at each fixed $\delta$. Here $\nu(f)$ denotes the corresponding label probability.
The mark has finite defect set by Section 1. Apply bounded density and telescope
the product of block averages at the **same** real point.

This calculation for one block also bounds the marginal tail
by applying it to the indicator of the complement of any fixed
finite label set. Thus one can first work with finitely many
label tuples, with bounded test coefficients depending on the
frozen paths, then enlarge the finite set. This replaces labels
by independent $\nu$ draws conditional on the frozen paths.
Unfreeze in the ideal experiment with the same error and send
$h$ to zero. Finally enlarge the box cover to full measure.
This proves the joint comparison. The [threshold and pattern
arguments](patterns.md) finish the proof.
