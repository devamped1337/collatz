---
name: theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_proof
desc: |
  A stopped mismatch estimate controls covariance for four coupled paths. Summing the resulting variance bounds gives capacity growth at each fixed finite exponent and a construction of flows on restricted scales.
tags: []
sources: []
created: 2026-12-27T11:49:54Z
updated: 2026-12-27T11:49:54Z
---

# theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_proof

***

For [[theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/_index|L16201]] use the base bridges and admissibility bounds in
[[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_index|L16200]]. Its [[theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/_proof|proof]] supplies terminal densities
(Lemma 3), merger and shift estimates (Lemma 4), the rotation $P$ on the sheets
$\Omega$, the rounded voltage $G_i$, its difference $V_i$, and the
variance estimates (8), (17), and (18). References to numbered lemmas,
sections, and formulas other than (13a) through (13g), (19),
and (19a) refer to that proof.

For either convention the goal is a uniform lower bound over all
voltages taking the pinned values. Clip to $[0,1]$ for this application.
The lower variance in (8) is uniform even if the internal classes vary
with $N$. The weighted upper bounds on variance will apply more
generally to real admissible $|f|\le1$ with a fixed error constant.

Recall $d=|c|$. At index $i$, the grid value $n_i$ rounds $2^{i+s}$
in the class $2^ir\bmod d$, down for positive $c$ and up otherwise.
The indicator $M_{i,L_*}$ in Lemma 6 detects failure of the pair
$2n_i,2n_i+c$ to merge with equal odd counts by $L_*=\lfloor i/128\rfloor$
steps under the base law $T_c$. The average $\mathcal A_H$ uses the
first $H$ powers of $P$ starting at zero. Its high moment in (12)
controls exceptional points. For $p>2$ we need an additional estimate
on a pair of rotations, using four paths driven by the same bits.

## A second moment from common bits

We prove a stronger estimate for the second moment of the **mask**, with a different
dependence on $H$ than (12). Uniformly for $1\le H\le i/4096$ and every $\eta>0$,
$$
 \int(\mathcal A_H M_{i,L_*})^2
 \ll_\eta i^\eta\left(i^{-1}+\frac1{H\sqrt i}\right).          \tag{13a}
$$
The gain when $H$ is near $\sqrt i$ is crucial for large $p$. We first analyze two
trajectories driven by one stream of bits. No independence between trajectories is
imposed.

### A stopped mismatch law

Use $I$ as a large parameter. Take two current integer inputs affine in a fresh uniform
binary tail, with coefficients $d3^{h_1},d3^{h_2}$, $h_1,h_2$ nonnegative integers. At
each step read one common low bit and advance both base maps. Indeed the coefficients in
the remaining bits are again of the indicated form, with exponents increased by the
respective parities. Write $h=h_2-h_1$. Up to division by $c$ in the inputs, the
relation between current states is
$$
 v=a u+b,\qquad a=3^h,
$$
where $u,v$ are the two inputs divided by $c$. Fractions with odd denominator are
interpreted modulo every $2^n$ by inversion. Thus the odd update after division is
$(3u+1)/2$. At each date the bit $e$ of $u$ is fair conditional on the revealed past,
and $f$, the bit of $v$, is $(e+b)\bmod 2$. The mismatch $m=1_{b\text{ odd}}$ is
predictable. The new relation is
$$
 a'=a3^{f-e},\qquad b'=(3^f b+f-a'e)/2 .                        \tag{13b}
$$
The drift of $h$ is zero. Its increment has conditional second moment $m$.

Set $L=\lceil(\ln I)^6\rceil$. Suppose $|h_0|\le 10I$ and let $\tau\le L$ be any
stopping time no later than the first date $h=0$, including date zero. The revealed
history can include other streams driven by the same bits and independent auxiliary
coins, with future bits still fair. Then uniformly in these data
$$
 \mathbb E\sum_{t<\tau}m_t=\tfrac12\mathbb E\tau+o(L).         \tag{13c}
$$

**Proof.** Suppose along a sequence the difference divided by $L$ stays bounded away
from zero. Then $\mathbb E\tau\gg L$. Form the probability tables of $(a,b)$ modulo
$2^n$ by summing the expected occupations at $t<\tau$ and dividing by $\mathbb E\tau$.
Successive subsequences and a diagonal choice give limiting tables simultaneously at
every fixed precision. They are consistent and stationary under (13b) with a fresh fair
bit. Indeed the expected sum of changes of any bounded test telescopes to an endpoint
error $O(1)$ before normalization, and any finite output precision uses at most one more
input bit. We use only these tables, so no extension theorem for infinite sequences is
needed.

We show that the slope has asymptotically full entropy in these tables. All entropies in
this subsection use base two. For negative gaps the valuation of $3^h-1$ is unchanged by
negating $h$, because its denominator is odd. The expected waiting time through a
mismatch at nonzero $h$ is at most $4+v_2(|h|)$ by the match estimate of Lemma 4, which
only requires a uniform first coordinate and unit slope $3^h$. At mismatch dates the
signed gap follows a simple symmetric walk, continued with independent signs past any
truncation. This is because the decision to mismatch precedes the fair bit giving its
direction. In bounding occupations from above we may count the first $L$ holding periods
of this walk, using the mean holding bound conditional on entry and ignoring periods at
zero.

For an embedded walk after $l$ moves, the probability of any specified residue modulo
$D$ is at most $2/D+O((l+1)^{-1/2})$ when $D$ is a power of two. On its parity lattice
the masses are unimodal with maximum $O((l+1)^{-1/2})$ by §3. A sum on a sublattice of
stride $D/2$ differs from its uniform share by at most twice the maximum, by summing
oscillations on consecutive blocks. For fixed $K\ge1$, using $|h|\le 10I+L$ and
expanding the valuation into divisibility indicators, the expected time at nonzero
$2^K\mid h$ is therefore at most
$$
 O\left(L(K+1)2^{-K}+\sqrt L\log I\right).
$$
The second term divided by $L$ vanishes. On any fixed nonzero class modulo $2^n$ of
valuation below $K$, the corresponding time is at most $(4+K)(2L/2^n+O(\sqrt L))$. For
$n\ge3$ the order of three modulo $2^n$ is $2^{n-2}$ by the valuation formula in Lemma
4. Thus in the limiting slope table at precision $n>K+2$, outside mass $O((K+1)2^{-K})$,
each atom has probability $O((K+4)2^{-n})$. Constants may depend on the chosen lower
bound for $\mathbb E\tau/L$. Summing $-p\log p$ over these atoms, first letting $n$ grow
then $K$ grow, gives
$$
 \mathsf H(a\bmod 2^n)=n-o(n).
$$

We next prove that in **any** stationary tables of (13b) with this slope entropy, the
offset is uniform at every precision. Write $a[n],b[n]$ for residues. Use the entropy
chain rule as in §3. Conditioning decreases entropy by concavity of $-x\log x$, and an
alphabet of size $D$ costs at most $\log D$ by comparison with the uniform distribution.
Define
$$
 d_* = \inf_{k,l\ge1}\mathsf H(b[k]\mid a[l])/k .
$$
For a block of $t$ steps, given $a[t]$ and the first parity word, the second parity word
is in bijection with $b[t]$. Indeed the first word recovers the input residue and the
second recovers its image by the affine relation. The first word is independent of the
initial state and uniform. Equivalently, in the stationary tables choose that word as
the sequence of fresh coins in (13b). Recovering $u$ by the parity bijection then gives
the same second word by (13b) at every date. Conditional on $a[n]$ for $n\ge\max(t,l)$
and that first word, encode the second word in blocks of length $k$ with $k\le t$. At
the beginning of each block the current slope modulo $2^l$ is known from the preceding
counts. The new second block is determined by the current offset modulo $2^k$, the first
block and the current slope modulo $2^k$, also known. By stationarity and dropping
excess conditioning the entropy cost per block is at most $\mathsf H(b[k]\mid a[l])$,
also for the final shorter block. Consequently
$$
 d_*t\le\mathsf H(b[t]\mid a[n])
 \le \lceil t/k\rceil\mathsf H(b[k]\mid a[l]).
$$
For $n=t,2t$ these entropies are $d_*t+o(t)$ by first fixing $k,l$ arbitrarily close to
the infimum. Explicitly the conditional entropy of the upper slope bits is
$$
 \mathsf H(a[2t]\mid a[t],b[t])
 =\mathsf H(a[2t])-\mathsf H(a[t])
  +\mathsf H(b[t]\mid a[2t])-\mathsf H(b[t]\mid a[t])
 = t-o(t).
$$

Here is the collision calculation that uses these upper bits. Fix the low state
$a[t],b[t]$. Write $m_0=2^t$. For an input residue $x$ let $r,s$ be the two odd counts,
and $U,V$ the integer additive numerators in the two iterates, so the first iterate is
$(3^r u+U)/m_0$ and likewise for the second. These data depend only on $x$ and the low
state. The new offset is
$$
 b_{\rm end}=\frac{3^s b+V-3^{s-r}a U}{m_0}.
$$
For uniform $x$, measure collisions of the triple $(r,s,b_{\rm end}[t])$. The collision
probability for a fixed slope lift does not depend on the upper bits of $b$ since
colliding counts must agree. For two distinct $x,x'$ with the same counts,
$U-U'\equiv-3^r(x-x')\pmod{m_0}$. Writing $a=a[t]+m_0 A$ shows that the chance of equal
final offsets under a **uniform trial** $A\bmod m_0$ is at most $2^{v_2(x-x')}/m_0$.
Indeed the coefficient of $A$ after division has precisely that valuation. Including the
diagonal, the mean collision probability is at most
$$
 (1+t/2)2^{-t},
$$
since $\Pr(v_2(x-x')=j)=2^{-j-1}$ for $0\le j<t$.

For any $0<\xi<1$ at most a fraction $(1+t/2)2^{-\xi t}$ of lifts have collision
probability above $2^{-(1-\xi)t}$. Under the actual conditional law their total
probability averaged over the low state is $o(1)$. To see this, encoding membership in
the bad set costs one bit, and membership saves at least $\xi t-\log(1+t/2)$ bits
relative to $t$, whereas the conditional entropy deficit is $o(t)$. The triple, given
the entire initial state to precision $2t$, thus has conditional entropy at least
$(1-o(1))(1-\xi)t$. We used $-\sum p\log p\ge-\log\sum p^2$ by concavity of the
logarithm. Removing the counts from the triple while conditioning on them costs at most
$2\log(t+1)$. The final slope modulo $2^t$ is determined by the initial state and
counts. Stationarity and dropping conditioning now give
$$
 \mathsf H(b[t]\mid a[t])\ge (1-o(1))(1-\xi)t-2\log(t+1).
$$
Hence $d_*=1$ and in particular $b[1]$ is fair. This contradicts the assumed discrepancy
in occupation, proving (13c). The argument requires no rate in this compactness limit.

### Reflections and a block estimate

In the following probability estimates, an event of negligible probability has
probability $O_A(I^{-A})$ for each fixed $A$. Powers of $\ln I$ can be enlarged by fixed
amounts. We record three details about survival.

#### Few returns

For each doubled pair $2n,2n+c$ with uniform binary $n$, except at negligible
probability the number of dates at gap zero before merger through $I$ steps is at most
$(\ln I)^6$. The initial parity step is deterministic and gives gap one and bounded $Q$
of Lemma 4, since the two outputs are $n$ and $3n+2c$. Equivalently the distribution is
that of the shift pair conditioned on its first input being even, at a factor of at most
two. At returns to zero the drift estimate for $Q_l$ in Lemma 4 contracts above $R$ by
$\lambda=(1+\rho)/2<1$. Starting with value $q>R$, the probability of failing to reenter
in $n$ returns is at most $q\lambda^n$, by iterating on the event of staying outside and
using $Q_l\ge1$ there. Use the blocks of $D_0$ returns from the bounded set. The
probability of more than $\lceil(\ln I)^2\rceil$ such blocks is negligible by the
uniform success probability. After any such block the expected value is bounded by $T$
of Lemma 4, so by a union bound every reentry takes at most $\lceil(\ln I)^2\rceil$
returns except at negligible cost. This bounds the number of excursions by
$O((\ln I)^4)$. The expectations of $Q_l$ are uniformly bounded by the return drift, so
the first $I+1$ return values are at most $2^{(\ln I)^{3/2}}$ except at negligible cost.
The wait $1+v_2(k')$ at an unmerged zero is then $O((\ln I)^{3/2})$. This proves the
assertion. We can use marginals here even in a joint experiment.

#### Conditional variances

Consider four streams in two pairs on a common binary tail. Work in blocks of $L$ dates,
with exponents and gaps bounded by $10I$ at block entry. In a block use the signed
differences of the two odd-count increments within the respective pairs, each with a
fixed orientation chosen at entry. Stop using them just before the first step at which
any two of the four current exponents are equal. Fill the rest of this block by two
independent mean-zero signs per step, independent also of the genuine streams, which
continue evolving. With one pair, use the same procedure with just its own equality.
Start afresh in each block. Conditional on block entry, the resulting block sums
$Z_1,Z_2$ have mean zero, absolute value at most $L$, and
$$
 \mathbb E Z_i^2\ge L/3,\qquad |\mathbb E Z_1Z_2|=o(L).        \tag{13d}
$$
Indeed increments at different dates are orthogonal by conditional centering. Up to the
common stop each variance sum is $\mathbb E\tau/2+o(L)$ by (13c). The product of
differences $(e_1-e_2)(e_3-e_4)$ equals half the sum of squared differences on $14,23$
less half the sum on $13,24$. Each such square is a mismatch. Thus the common leading
terms cancel by (13c). The independent fill contributes $L-\mathbb E\tau$ to each
variance and zero covariance. The bounds are uniform, allowing the little-oh to be used
after any history.

#### Survival in a quadrant

Begin at a block boundary with actual absolute gaps $x,y\le D$, and consider $n$ whole
blocks of total duration $S=nL\le I$, where $S\ge I^\delta$ for fixed $\delta>0$.
Require no cross-pair exponent equality, both pairs unmerged and at most $(\ln I)^6$
visits per pair to its internal zero throughout. For any fixed $1/2<r<1$ the probability
of these joint requirements conditional only on the entry history is at most
$$
 O_{r,\delta}\left((\ln I)^{C}\frac{(D+1)^{2r}}{S^r}\right)
 +O_A(I^{-A}).                                                 \tag{13e}
$$
For one pair with its zero-visit restriction the bound is
$O_\delta((\ln I)^C(D+1)/\sqrt S)+O_A(I^{-A})$. The constants $C$ stand for fixed
powers, whose precise values are immaterial.

Throughout this estimate the entry bounds for (13d) are required at every block, as
holds deterministically in the application since all initial exponents are at most $3I$
and there are at most $I$ steps. For the proof orient at each block start so the signed
gap there is nonnegative. Add the block sums to $x+B,y+B$, with
$B=\lceil(\ln I)^{20}\rceil$. At boundaries the resulting martingale coordinates differ
from the absolute gaps plus $B$ by at most $4L(\ln I)^6$ on the required event. Indeed a
block with no zero and no cross equality gives the exact change of the absolute gap.
Otherwise the discrepancy is at most $2L$ per coordinate, and each spoiled block uses a
zero visit. A zero first reached at the terminal boundary of a block does not spoil that
block. Thus both coordinates stay above $B/2$ on the event.

Stop both martingales at the first boundary with a coordinate below $B/2$. For large $I$
the stopped values are still positive. Their product to power $r$ is a nonnegative
supermartingale. In fact with current values $X,Y$ Taylor expansion of
$(1+Z_1/X)^r(1+Z_2/Y)^r$ has expected quadratic term
$$
 -\frac{r(1-r)}2\left(\frac{\mathbb E Z_1^2}{X^2}+\frac{\mathbb E Z_2^2}{Y^2}\right)
 +r^2\frac{\mathbb E Z_1Z_2}{XY}.
$$
The remainder is at most $O_r(L/B)$ times the sum in parentheses by bounded third
derivatives for normalized increments of size at most $1/2$. Equation (13d) gives the
sign for large $I$. In one dimension use the stopped coordinate itself.

For completeness, with negligible exception there is a common boundary where both
**unstopped** coordinates have absolute value above $R_S=\sqrt S/(\ln I)^4$. Partition
the blocks into $k=\lceil(\ln I)^2\rceil$ groups of $b_0=\lfloor n/k\rfloor$ consecutive
blocks, dropping leftovers. On any such group use a convex function with second
derivative one on $[-R_S-L,R_S+L]$, extended linearly at both ends, with slope zero at
the origin. The expected increase per block is at least $L/6$ when the current
coordinate lies in $[-R_S,R_S]$, by (13d), and nonnegative elsewhere. The total expected
increase conditional on group entry is at most $(R_S+L)\sqrt{b_0 L}$ by the slope bound
and orthogonality of the bounded per-date martingale increments. Thus the expected
proportion inside is at most $6(R_S+L)/\sqrt{b_0 L}=o(1)$. Sum for both coordinates. The
conditional chance of no common outside time in that group is at most $1/2$ eventually.
Iterate over groups. This argument also works with one coordinate. On the required event
the outside values are positive and the stopped and unstopped coordinates coincide.
Stopping the nonnegative supermartingale upon reaching $R_S^{2r}$ bounds that
probability by its initial value divided by $R_S^{2r}$, by summing conditional expected
changes up to the bounded stop. The one-variable argument uses $R_S$ instead. This
proves (13e) and its one-variable version.

### Synchronizing the rotations

Take $I=i$, $M=M_{i,L_*}$. We show for $1\le g\le i/4096$ that
$$
 \int M\,(M\circ P^g)
 \ll_\eta i^\eta\left(i^{-1}+\frac{1}{g\sqrt i}\right).       \tag{13f}
$$
It suffices to take $0<\eta<1/10$. For $g<i^{\eta/4}$ the marginal estimate
$O(i^{-1/2})$ suffices.

Fix the sheet and one piece with $e=\lfloor s+g\theta\rfloor$ constant. As in Lemma 6
the two grids round $x=2^{i+s}$ and $3^g2^{-e}x$. Majorize by uniform measure on a
common period of length $d2^{e+L_*}$ up to a constant and an exponentially small
additive error, using $ds\le 2^{-i}dx/\ln2$. This means integrating complete periods and
bounding the incomplete ones, with the grids extended periodically for the tests. Each
rounded integer $n,n'$ has uniform low bits through the required horizon on this period
since the grid stride is odd and the second argument traverses $3^g$ periods. Decompose
$x=x_0+d2^e z$ with $0\le x_0<d2^e$. Conditionally on $x_0$ the binary tail $z$ is
uniform to $L_*$ bits. The rounded integers change by $d2^e z,d3^g z$ from their initial
values.

Run $2n,2n+c$ for $e+1$ dates and $2n',2n'+c$ for one date. Their words so far are fixed
by $x_0$. The four new slopes on $z$ are exactly $d3^{J}$ for the first pair and
$d3^{g+J'}$ for the second, where $J,J'$ are the respective counts so far. This is the
synchronization needed in (13b). Continue all four for a common number of dates on the
same fair bits. All synchronization arguments use only the available bits, or one can
append independent higher bits since the tests do not see them.

Put $t_0=\lfloor g/8\rfloor$ in this common clock and
$$
 T=\left\lfloor\min\left(i/1024,\ g^2/(\ln i)^6\right)\right\rfloor .
$$
For large $i$, $T\ge2t_0$ and the first pair still has at least $i/256$ dates left after
common time $T$, since $e\le 2g+1$. Up to $T$, except at negligible cost, all cross gaps
are positive in the order second minus first, and at $t_0,T$ both absolute internal gaps
are respectively $O(\sqrt g(\ln i)^2)$ and $O(\sqrt T(\ln i)^2)$. Indeed, apart from the
first specified bit, each stream separately has fair independent parity bits. Every
count through the horizons in question differs from half its length $l$ by at most
$1+\sqrt l(\ln i)^2$ except at negligible cost. For the bound use
$\mathbb E e^{\lambda(e_1-1/2)}=\cosh(\lambda/2)\le e^{\lambda^2/8}$ by the power
series, optimize Markov and sum over dates. The expected-count separation is
$g-e/2+O(1)=\gamma g+O(1)$ and $\sqrt T(\ln i)^2=o(g)$. The same gap bounds apply at
fixed boundaries within $L$ of these dates. By the bound on returns, excessive zero
visits before merger also have negligible cost.

On the uniform common period the probability both pairs survive to $t_0$ is $O(1/g)$.
One direct count on the common period is useful. Shorten the first test to
$l=\lfloor g/8\rfloor$ and the second to $t_0$ in their original clocks. Condition on
$x$ modulo $d2^l$. The second grid argument modulo $d2^{t_0}$ then runs on a uniform
mesh with $2^{e+t_0-l}$ points, because multiplication by $3^g$ permutes residues modulo
this power of two. The second test is a union of at most $2^{t_0}+1$ intervals there,
giving discrepancy $O(2^{l-e})$. Both marginal means are $O(1/\sqrt g)$ by Lemma 4. This
gives the claimed product bound without assuming independent trajectories.

Use (13e) conditionally from $t_0$ to $T'=t_0+L\lfloor(T-t_0)/L\rfloor$. The duration is
comparable to $T$ and exceeds a fixed power of $i$ for fixed $\eta$. This costs at most
a logarithmic power times $(g/T)^r$ plus negligible error. Then retain just the first
survival requirement for a further $L\lfloor i/(256L)\rfloor$ dates and apply the
one-variable estimate conditionally at $T'$. This costs at most a logarithmic power
times $\sqrt{T/i}$ plus negligible error. In these conditional bounds impose only the
interval restrictions in (13e), never condition on future good events. Violations of the
marginal estimates already listed are discarded unconditionally. The product, up to
logarithmic powers, is
$$
 g^{-1}(g/T)^r\sqrt{T/i}
 =\frac1{g\sqrt i}\frac g{\sqrt T}(T/g)^{1-r}.
$$
Here $g/\sqrt T\ll (\ln i)^3+g/\sqrt i$. Taking $r=1-\eta/4$ proves (13f), including the
errors for all pieces. Expanding the square of the average, using measure preservation
for each lag, the marginal estimate at lag zero and $\sum_{g\le H}1/g\le1+\ln H$, gives
(13a) by starting with a smaller $\eta$.

## Using the second moment with free voltages

For fixed $p>2$ write $q=p/(p-2)$. For $i^{1/4}\le H\le i/4096$ the improvement we need is
$$
 \|\mathcal A_H |V_i|\|_2^2
 \ll_{p,\eta} i^\eta H^{-1/p}
 \left(i^{-1}+\frac1{H\sqrt i}\right)^{1/q}
 (b_{i,p}+2^{-i})^{2/p}+O(i^{-20}).                             \tag{13g}
$$
To prove it, discard the part outside $M$ as in Lemma 6, at exponentially small squared
cost. Outside an exceptional set of measure $\le i^{-30}$, (12) gives
$\mathcal A_H M\le e^{100\sqrt{\ln i}}/\sqrt H$. On the exceptional set use boundedness
of the original average. Elsewhere Hölder in the average gives the squared bound
$(\mathcal A_H M)^{2-2/p}(\mathcal A_H|V_i|^p)^{2/p}$.
Apply Hölder in space with exponents $q,p/2$. Since $(2-2/p)q=2+2/(p-2)$, bound the
extra power by the pointwise threshold and the two remaining powers by (13a). Use (9),
measure preservation and a sufficiently small exponent in (13a) to absorb the
exponential in (13g). This step retains a gain even when $H$ is slightly below
$\sqrt i$.

## Summing the variance for larger exponents

Let $j=J$, $I_0=[M_0/2,2j]\cap\mathbb Z$ as in §9, with the parameters
from (2), writing $M_0$ for the scale $M$ of the statement. Let $\mathcal E_p$ denote
the bridge energy under either
convention. For $1\le p\le2$ we already have (18). For fixed $p>2$
choose
$$
 \beta=\frac12-\frac1{100p}
$$
before choosing $\eta$. Use the proof of (17) at this $\beta$, so that
$H_m$ is rounded down to a power of two, comparable to $\min(i,j^\beta)$
for contributing $i$ and in the range of (13g). The error from replacing
$G_j$ by its averaged values is still $O(j^{\beta-1/2})$ in total squared
norm by the orthogonality argument in §9.

For $p>2$ and $i\le j^\beta$, the mask has measure $O(i^{-1/2})$. Off it the squared
cost is exponentially small. By Hölder on it,
$$
 \|V_i\|_2^2\ll_p i^{-1/(2q)}(b_{i,p}+2^{-i})^{2/p}+O(e^{-c_2 i})
$$
for some $c_2>0$. Apply Hölder with exponents $q,p/2$ in (17). The coefficient before
taking the $q$th power is $e^{10000\sqrt{\ln i}}i^{-(1-1/p)}$. Since
$(1-1/p)q=(p-1)/(p-2)>1$, its $\ell^q$ norm on the range is at most
$M_0^{-1/p}e^{20000\sqrt{\ln M_0}}$ eventually. This follows by splitting into doubling
intervals and using $\sqrt{a+b}\le\sqrt a+\sqrt b$ to sum geometric decay times a fixed
subexponential factor.

For $i>j^\beta$ apply (13g) directly in the squared version of (14). Including all
multiplicities and allowing any fixed $\eta>0$, the $\ell^q$ norm of the coefficients
of $(b_{i,p}+2^{-i})^{2/p}$ is
$$
 \ll_{p,\eta} j^{\eta-\beta/p}
 \left(\sum_{j^\beta<i\le2j}
       (i^{-1}+j^{-\beta}i^{-1/2})\right)^{1/q}
 \ll_{p,\eta} j^{\eta-\beta/p+(1/2-\beta)/q}.
$$
Here the $\eta$ in (13g) can be decreased before absorbing the multiplicities. Take
$\eta=1/(100p)$. The exponent is at most $-47/(100p)$ since $p>2$, so this term is
$o(M_0^{-1/p})$ as a multiplier of the energy to power $2/p$. The errors from $2^{-i}$
are $o(1)$ separately by subadditivity of that power. Together these estimates give
$$
 \operatorname{Var}(G_j)\le o(1)+
 e^{30000\sqrt{\ln M_0}}M_0^{-1/p}\mathcal E_p^{2/p}.           \tag{19}
$$

In (18) and (19) one may restrict $\mathcal E_p$ to even departures in $\mathcal S$ with
$2^{M_0/2-4}\le x<2^{2J+6}$ since those contain every term used in (9) with $i\in I_0$
and $j=J$. All deterministic equalities are still imposed. A fixed positive lower
variance gives (2), by raising the bound for $p>2$ to power $p/2$ and absorbing the
fixed constants. Now use (8). The full indicator of a pinned component gives the upper
bound by §5, since it also restricts to a valid internal voltage. Thus the minimum is at
least $\mathcal L_p(N)$ and at most $O(\sqrt{\log N})$ eventually. In particular its
lower bound exceeds $(\log N)^{1/500}$ for each fixed finite $p$ by §1.
There is no uniform onset in $p$ asserted here. For full admissible functions on all
integers with $d=1$, (4) applied to $f,f^2$ gives limiting variance $d_{f^2}-d_f^2$. On
a unit lattice the same reasoning uses conditional means.

## Capacities and unit flows

For a full departure cutoff first contract **all** dynamical components, retaining
parallel auxiliary edges and ignoring loops. For an internal cutoff contract only the
retained dynamical rows. In either graph put $w_e=1/x$ for the bridge at $x$. The
$p$-capacity of two disjoint terminal sets is the infimum of $\sum w_e|\Delta v|^p$ with
values zero and one on the sets. It is also the infimum of $\sum w_e l_e^p$ over
nonnegative lengths having path sum at least one on every finite connecting path.
Voltage differences are feasible by telescoping. Conversely shortest distance from the
zero set, capped at one with value one if unreachable, has differences bounded by the
given lengths by concatenation. This proof works also for a countable network. If the
two sets exhaust the components there is just one voltage and the capacity is exactly
$E(N)$ on the full departure graph.

For $p=2$ the minimum $C$ on any finite active graph is its conductance. Indeed clipping
gives compactness and differentiating gives zero net current at each free vertex for
currents $w_e\Delta v$ oriented from higher to lower voltage. Summing voltage times
divergence gives total injected current $C$. Dividing currents by $C>0$ gives unit flow
of energy $1/C$ with edge resistances $1/w_e$. Any unit flow has pairing one with
voltage differences by summing divergences, so Cauchy-Schwarz gives energy at least
$1/C$. Thus resistance is exactly $1/C$, also for finite departure sets on the countable
quotient by removing isolated free vertices. The estimate here controls the minimum
directly. Knowing only the cost of one binary cut would give the wrong direction for its
lower bound.

More generally orient the edges arbitrarily, let $\nabla v$ be tail voltage less head
voltage, and take $1<p<\infty$, $p'=p/(p-1)$. On a finite active network with two
connected pins,
$$
 C_p^{-1/(p-1)}=\min_{\operatorname{div} I=\delta_1-\delta_0}
 \sum_e w_e^{1-p'}|I_e|^{p'}.                                  \tag{19a}
$$
Here subscripts denote the pins of the specified voltages. Indeed $\sum I_e\nabla v_e=1$
by regrouping at vertices, so Hölder gives the lower bound on flow cost. Clipping and
compactness give a minimizing voltage. Its currents
$w_e|\nabla v_e|^{p-1}\operatorname{sgn}(\nabla v_e)$ have divergence zero off the pins
by differentiation, and total injection $C_p$ by pairing with $v$. Divide by $C_p$ for
equality. At $p=1$ integration of the cuts $\{v>t\}$ for $0<t<1$ gives the minimum cut
identity since each clipped edge is counted over length $|\nabla v_e|$.

Here is an explicit path procedure for a flow supported entirely on the restricted
scales after (19). Use those edges and all contractions. They connect the pins for large
$N$ by the proved positive minimum. List simple paths from the one pin to the zero pin,
with signed edge vectors $P$. Start with any one. Given a convex combination $I$ of
these paths set $G_e=w_e^{1-p'}|I_e|^{p'-1}\operatorname{sgn}(I_e)$, $D=\sum I_eG_e$,
and take a path minimizing $a=\sum P_e G_e$. Stop if $a\ge D/2$. Otherwise move toward
this path by the first step size $t=1,1/2,1/4,\ldots$ for which the new cost at
$(1-t)I+tP$ is at most $D-p'tD/4$. This always terminates. Indeed the directional
derivative is $p'(a-D)<-p'D/2$ while the cost has a positive minimum on the compact path
hull. The derivative is uniformly continuous there since it is a finite sum of
continuous powers on a bounded interval, so one positive minimum accepted step size
suffices throughout an individual graph. Costs cannot decrease by a fixed positive
amount indefinitely.

The optimum in (19a) belongs to this hull. After reversing any negatively used edge, its
positive flow follows strictly decreasing voltage, so one can follow edges of positive
residual flow from source to sink, subtract the smallest such flow on the path, and
repeat. Conservation and acyclicity ensure progress until all flow is removed. At
termination $D/2\le a\le\langle I_{\rm opt},G\rangle\le D_{\rm opt}^{1/p'}D^{1/p}$ by
Hölder. Thus this construction has cost at most $2^{p'}\mathcal L_p(N)^{-1/(p-1)}$
eventually. It uses the capacity proof for the rate. It does not presume a crossing
count for edges joining just the two pinned components.

For exact finite dual tests at $p=5,6,12$ we use the quadratic unit flow instead,
bounding $|I_e/w_e|^{1/(p-1)}$ from above by rounding up to multiples of $2^{-24}$ via
integer powers. The sum of these bounds times $|I_e|$, raised to $1-p$, is a lower bound
for $C_p$. The quadratic voltage substituted into the $p$-energy gives an upper bound.
Quadratic elimination of a free vertex with incident weights $w_i$ follows by setting
its voltage to $\sum w_iv_i/\sum w_i$. Substitution gives new pair weights
$w_iw_k/\sum w_i$ for $i<k$. This gives exact rational elimination for rational weights.

For the exhausting internal forms there is also a direct convergence statement. On
$\ell^2(\mathbb N,2^{-n})$ set the quadratic form to $+\infty$ if any internal dynamical
equality is violated, otherwise use just the retained bridge energy, retaining all
internal bridges here. The increasing limit enforces all rows and counts all bridges.
For weak convergence of voltages each fixed coordinate converges, so the liminf along
expanding boxes dominates every fixed-box form, hence the limit form. The constant
sequence is a strongly converging recovery sequence by monotonicity. These are the two
Mosco conditions for the extended convex energies, also with fixed terminal constraints.
Independently of the quadratic convergence, for each fixed $1\le p<\infty$ every native
component voltage of finite total $p$-energy is constant. Otherwise clip and rescale two
different values to zero and one, contradicting the capacity lower bound. The same
reasoning applies on $\mathcal S$ when every component there contains a unit prime to
three. No density of the constrained domain in the ambient space is required for this
statement.

## Finite checks and limits

The finite tests of (13b) can enumerate each odd slope, offset,
and slope lift through $t=5$. At that precision the largest mean
collision probability is $189/4096$, below $7/64$.
These checks do not imply the stationary entropy conclusion.
Moreover, by measure preservation the second moment of an
averaged mask is at least the square of its mean. Increasing the
averaging length alone cannot remove that contribution.

On a binary tree with children $2n,2n+c$ and $f(2n)=f(n)$, put $B(n)=f(2n+c)-f(n)$.
Along the random path choosing each child with probability one half,
$$
 \mathbb E|f(n_h)-f(n_0)|^2\le (h/2)\sum_{i<h}\mathbb E|B(n_i)|^2
$$
for unbiased children $2n,2n+c$, by telescoping, Cauchy-Schwarz and conditioning on
each parent. The bridge identities (9) are tested only at slope three.

For the internal graph take the indicator of the complement of the retained class of 1.
Both orientations are checked by summing the original reciprocals and comparing their
sum with the weighted degree after contraction and removal of loops. For example at
size 511 for slope five the negative count is 1 of mass $1/10$ and the positive count
is 16 of mass $145383/103360$. A path leaving the box can change the full-law
classification. These finite counts and the separate full-orbit counts at 256 use
different conventions. The listed $C_1$ is exact. Start with capacities in both
directions, augment along residual paths by the smallest residual on the path and add
it to the reverse residual. Each step preserves the signed edge bounds and conservation
except at the terminals. The finite rational procedure terminates because all amounts
are multiples of a common positive rational unit and the source cut bounds them in
total. At termination every edge from the reachable side to its complement is
saturated, so the flow equals that cut. Quadratic tests use the elimination in
“Capacities and unit flows” above, recovering
Kirchhoff currents and both energies. The higher-power intervals use trial voltages and
certified dual bounds, with no claim of exact nonlinear solutions.

At $N=256$ the full hitting-cut entries give the negative and positive orientations
separately by departure. These use the unrestricted orbits of the bridge endpoints,
including heads above 256. For slope three, repeated states or a visit to the specified
increasing ray certify non-hits, with coverage checked before each continuation. For
$5x+1$ only the two **certified direct** contributions between known cycles are counted
at this cutoff. Any path reaching the height guard without a certified lap is left
unclassified. There is no assumption about 7. Its internal networks and their cuts use
every retained vertex. For the native and large-trap internal tests at 127 the
auxiliary second pin is 31, so those tests concern a finite separation only. For the
intended trap terminals, restrict to the two forced bridges of §2 and their finite
dynamical paths. The two resulting parallel conductances give exactly $1/x+1/(2M)$ for
every $p$, $x=(M-1)/3$. This is also a lower bound for any box containing these paths.
The two 445 tests include the edited rows and laps in the box. No computation of an
asymptotic exponent is inferred from these finite checks.

The table uses full-cut **counts** at 256 and internal minima with the indicated
original pin paired with 1. For the duplicate 445 results the exact fractions are
$C_1=546218124797370545762761/885969309809288700515520$ and
$C_2=2370910054544244991409/3928765801721469508800$.

| Law | Pin | Negative, positive | Internal size | $C_1$ | $C_2$ |
|---|---:|---:|---:|---:|---:|
| $3x-1$ | 5 | 25, 33 | 127 | $4831/5040$ | $44851/48240$ |
| $3x-1$ | 17 | 25, 33 | 127 | $67/168$ | $44851/115944$ |
| $3x+5$ and denominator 5 | 19 | 21, 17 | 127 | $1$ | $13/14$ |
| $3x+7$ hit trap | 5 | 18, 18 | 127 | $3/20$ | $3/20$ |
| Denominator 17 | 25 | 31, 39 | 127 | $113/112$ | $113/112$ |
| $5x+1$ | 13 | partial only | 511 | $9/65$ | $11/85$ |
| $5x+1$ | 17 | partial only | 511 | $1/34$ | $1/38$ |
| 445, each edit | 445 | 19, 35 | 1023 | above | above |
| Native and $T_M$ | 31 | 0, 0 | 127 | $1/10$ | $1/10$ |
| Signed | 11 | 30, 39 | 127 | $47/48$ | $47/48$ |
| Edited $Q=3$ | 11 | 26, 39 | 127 | $259/240$ | $1783/1680$ |
| Edited $Q=6$ | 11 | 14, 35 | 127 | $247/240$ | $1699/1680$ |
| Edited $Q=12$ | 23 | 23, 49 | 127 | $49/260$ | $49/260$ |

For the sixth power a lower and an upper trial bound whose millionfold floors are $a$
and $b$ imply
$$
 a/10^6\le C_6<(b+1)/10^6.
$$
The finite comparisons do not require that the trial flows or voltages optimize the
nonlinear objectives.
