---
name: theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_proof
desc: |
  A uniform estimate of the number of moves fixes the
  constant in the upper envelope. Stop a cover at the
  first high gap and bound the cost of all remaining
  words using fair survival.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|statement]]
and natural logarithms. All measures below are Borel.
Write $\mathbb P$ for Haar probability, $\mathcal F_t$
for the first $t$ low bits, and $\tau$ for the first
merger date. For one pair put $l_t=|D_t|$.

## 1. A finite measure for each pair

On a cylinder $x=w+2^t y$ of depth $t$, the remaining
maps of the statement follow by iterating $T$. Their
degrees are the adjusted counts. Each has odd slope
in the binary integers, so the unread $y$ gives fresh
Haar inputs to either map separately. Thus each row
has independent fair parities, $D_t$ is a martingale
and the prefix determines whether the next parities
differ. At a difference the gap moves by a fresh fair
sign. We can generate the low bits using independent
signs for moves and separate independent bits for
holds. If $S_q$ denotes the simple walk of these signs
from zero, $D_t=D_0+S_{Q_t}$. Unused signs remain
available. We never condition this walk on the clock.

Define, on this cylinder,
$$
 W_t=d(g_C,h_C),\qquad \nu(C)=2^{-t}W_t.                      \tag{7}
$$
By L14563 the distance is finite. Conditional on the
prefix, $\mathbb E(|D_m|\mid\mathcal F_t)$ tends to
$W_t$ as $m\to\infty$. Finite partitions give consistency
and $W_t\ge l_t$. This defines a finite measure $\nu$
of mass $d(g,h)$ carried by $E_{gh}$, since every
merged prefix has zero remaining distance. On survival
$W_t\ge1$. If the current gap is zero without merger,
the intercept difference is nonzero. Its binary valuation
counts the holds before the next move, since matching
steps multiply it by an odd number divided by two.
At that move the absolute gap is one.

Normalize by an affine isometry of the input and put
the higher initial count second. This gives $U$ and
$V=3^dU+I$, $d\ge0$, with signed gap
$d+J_t(V)-J_t(U)$. Write $L(d,I)$ for their distance.
At any prefix order the two sites by count and write
the higher as $3^{l_t}$ times the lower plus $I_t$,
choosing either order at ties. Then $W_t=L(l_t,I_t)$.
Integer $I$ stays integral on reordering, by the
one-step calculation in L15406 §1. For integer $I$,
L14135 gives
$$
 \mathbb P(\tau>t)\ll
 \frac{1+d+\sqrt{\ln(2+|I|/(1+3^d))}}{\sqrt t}.                 \tag{8}
$$
It applies on any full period of positive lifts of the
two starts since agreement of counts and sites is
prefix determined. For fixed rational pairs L14682(c)
gives $\mathbb P(\tau>t)\ll_{g,h}t^{-1/2}$.
In particular $E$ is Haar null.

## 2. Size of the intercept

Put $G_t^2=|I_t|/(1+3^{l_t})$, and let $m(I)$ be the
least $m\ge0$ with $3^m I$ integral. We use (3),(4)
of the proof of L15406, including its real contraction
for rational intercepts. For some absolute $\rho<1$,
$$
 \begin{aligned}
 0\le L(d,I)-d
 &\ll 1+\sqrt{\ln(2+G_0^2)}+\sqrt{m(I)},\\
 \mathbb E(G_{t+1}\mid\mathcal F_t)&\le\rho G_t+1 .
 \end{aligned}                                                 \tag{9}
$$
For a fixed pair $W_t\ll_{g,h}1+t$ everywhere. Indeed
the affine formulas give $l_t\le d+t$ and both the
logarithmic size and denominator exponent of $I_t$
are $O_{g,h}(1+t)$.

For a row $X$ write $T^t X=2^{-t}3^{J_t(X)}X+U_t(X)$.
The real offset starts at zero, then updates by
$U\mapsto(3^i U+i)/2$ for bit $i$. It is nonnegative
with Haar mean $t/4$. Subtract the two formulas before
reordering to see
$$
 G_t^2\le 2^{-t}3^{J_t(V)}|I|+U_t(U)+U_t(V).
$$
For a fixed pair and any fixed $B>0$, binomial tails
give $J_t(V)\le3t/5$ and both counts at least $m(I)$,
apart from exponentially small probability. Then
$I_t$ is integral. Indeed both offsets at the zero
unread input are integral after clearing the initial
power of three, since binary integrality removes the
powers of two. Markov's inequality for the offsets
and (9) give, off a set of $\mathbb P$-probability
$O_{g,h,B}(t^{-B})$,
$$
 I_t\in\mathbb Z,\qquad G_t^2\ll_{g,h,B} t^{B+2},
 \qquad 0\le W_t-l_t\ll_{g,h,B}\sqrt{\ln t}.                   \tag{10}
$$
Under $\nu$ the exceptional mass is $O_{g,h,B}(t^{1-B})$
by (7). Use $B=12$ unless otherwise indicated.

We will also need a uniform excess bound. If $N\ge1$,
$0\le d\le CN$ and $\ln(2+|I|)+m(I)\le CN$, then
$$
 0\le L(d,I)-d\ll_C 1+\sqrt N\exp(-c_C d^2/N).                  \tag{11}
$$
Run $s=\lceil C'N\rceil$ steps with $C'$ large in
terms of $C$. By contraction $\mathbb E G_s=O(1)$.
Both counts clear the denominator except with
exponentially small probability, where (9) costs
$O_C(N)$ pointwise. Thus $\mathbb E(W_s-l_s)=O_C(1)$.
Since $\mathbb E D_s=d$, the remaining cost
$\mathbb E l_s-d=2\mathbb E(-D_s)_+$ satisfies (11)
by integration of the bounded-increment martingale
tail. In particular (11) is bounded when $d\gg N$.

## 3. Counting moves to polynomial accuracy

We prove (6), keeping explicit errors in the block
argument of L15406 §4. Lift $I$ to any integer in its
residue modulo $2^n$. This preserves the two words,
gaps and active dates up to the deadline. It need not
preserve merger. Take an integer representative for $U$.
Fix $B>0$ and put
$$
 k=\lceil n^{1/3}\rceil,\quad t_0=\lceil n^{3/4}\rceil,
 \quad M=n^{B+5}.
$$
Outside probability $O_B(n^{-B})$, both offsets at
every date are at most $M$ and both counts at every
$t_0\le t\le n$ differ from $t/2$ by at most $t/32$,
by their means and binomial concentration. In particular
$j=l_t\le t/8$ for such dates and large $n$.

Fix the date, counts and order satisfying these bounds,
with $t_0\le t\le n-k$, $j\ge2k$. Impose offset bounds
at this date only. The possible integral intercepts
lie in an interval of length $O(M(1+3^j))$, since
the initial displacement contributes a fixed term.
If the higher row has parity word $w$, its numerator
$P_w=2^t U_t$ for the offset satisfies
$$
 0\le P_w\le 2^t M,\qquad P_w\equiv 2^t I_t\pmod{3^j}.
$$
Its count is at least $j$, and both initial sites are
integral. At a fixed count the numerator determines
the word. It is a sum of terms $2^i 3^u$ at odd dates
$i$, where $u$ counts later odd dates. Successive
binary valuations recover them in order. Each word
has probability $2^{-t}$. Since $3^j\le2^t$, the
**joint** probability of these restrictions and one
specified $I_t$ is $O(M3^{-j})$.

The conditional move count for the next $k$ dates
depends only on $j,I_t$. With $I_t$ averaged over
$3^j$ consecutive integers the two sites modulo $2^k$
are within $2^k3^{-j}$ in total variation of independent
uniforms. Indeed the lower site is fresh and the other
is obtained by adding this intercept to its multiple.
For independent sites the count is binomial with
parameters $k,1/2$. The chance averaged in this way
of deviation in the fraction by more than $n^{-1/10}$
is at most
$$
 2\exp(-2k n^{-1/5})+2^k3^{-j}.
$$
Cover the possible intercepts by $O(M)$ such intervals
and multiply by the joint probability bound per value.
This costs $O(M^2)$ times the last display. Even after
summing over dates, counts and orders, this is smaller
than any fixed inverse power. The whole block is active
since its gap started at least $2k$.

Each level of the signed walk has expected occupation
$O(\sqrt n)$ through $n$ moves uniformly in its start,
by the binomial atom bound. Markov's inequality and
restart at each successive block of $\lceil C\sqrt n\rceil$
visits, $C$ sufficiently large, give a geometric bound
on the number of blocks. Thus with error $O_B(n^{-B})$
every level of magnitude below $2k$ has at most
$O_B(\sqrt n\ln n)$ visits. At nonzero magnitude $j$
a wait of $r$ holds requires
$(3^j-1)X+I_t\equiv0\bmod 2^r$ at the lower site $X$,
by equality of the parity words. Its conditional chance
is at most $4j2^{-r}$ by $v_2(3^j-1)\le2+v_2(j)$.
Union over $n$ dates makes all such waits at small
levels $O_B(\ln n)$ except with the same error. At zero
only departures count. Thus small levels contribute at
most $O_B(k\sqrt n(\ln n)^2)$ active dates.
After $t_0$, scan by single dates at $l_t<2k$ and by
whole blocks otherwise. Allowing one partial block,
at every cutoff the discrepancy is at most
$$
 t_0+O_B(k\sqrt n(\ln n)^2)+n^{9/10}+k=o(n^{0.92}).
$$
This proves (6) simultaneously at all dates.

## 4. Upper envelope under the pair measure

We work first with a fixed integral intercept. We show
$$
 \limsup_{t\to\infty}W_t/\sqrt{t\ln\ln t}\le1
                        \quad \nu\text{-almost surely}.       \tag{12}
$$
For every fixed $p\ge2$ we have
$$
 \mathbb E_{\mathbb P}\max_{i\le m}|D_i|^p\ll_p m^{(p-1)/2},
 \qquad \int l_m^p\,d\nu\ll_p m^{p/2},                        \tag{13}
$$
with constants also depending on the pair. Indeed on
$[r,2r]$ the maximal displacement from $D_r$ has Haar
$p$th moment $O_p(r^{p/2}\mathbb P(\tau>r))$ by the
conditional bounded-jump tail and persistence of merger.
Use (8) and sum the norms over dyadic $r$ along with
the initial step. For the second inequality weight by
$W_m$ and apply (10) with $B>p+3$ and the first bound
with exponents $p,p+1$.

Fix $0<\epsilon<1$, let $m=m_j=\lfloor b^j\rfloor$,
$b>1$, and $r=\lfloor m/j^\alpha\rfloor$ with $\alpha>0$
so small that $(1+\epsilon/2)^2>1+\alpha/2$. By (13)
the events $l_r>(\epsilon/2)\sqrt{m\ln\ln m}$ have
summable $\nu$-masses for $p$ large. On remaining
prefixes an absolute gap above $(1+\epsilon)\sqrt{m\ln\ln m}$
between $r$ and $m$ requires displacement at least
$a=(1+\epsilon/2)\sqrt{m\ln\ln m}$ from $D_r$.

Apply (6) with $n=m-r$, since $l_r\le\sqrt n\ln n$
for large $j$. Given the prefix, under Haar the maximum
absolute displacement $Z$ has tail at $x\ge a$ bounded by
$$
 2\exp(-x^2/(m+2m^{0.92}))+O(m^{-4}).
$$
Indeed through $q$ fair moves the bound is
$2\exp(-x^2/(2q))$ by the exponential martingale,
and $2Q_n$ on this fresh block is at most
$m+2m^{0.92}$ outside the stated error.
Discard the exceptional event of (10) at $m$. On the
rest $W_m\le l_r+Z+O(\sqrt{\ln m})$. Only prefixes
surviving at $r$ matter. Integrating the tail up to
$m$, including $a\Pr(Z\ge a)$, and using (8), gives
a total $\nu$-bound for this case of
$$
 O\left(r^{-1/2}\sqrt{m\ln\ln m}
        \exp(-a^2/(m+2m^{0.92}))+m^{-2}\right).
$$
This is summable since $\ln m\asymp j$ and by the
choice of $\alpha$. The intervals $[m_{j-1},m_j]$
are covered for all large $j$, with normalization
loss at most $\sqrt b+o(1)$. Use (10) and take
$b\downarrow1$, $\epsilon\downarrow0$ along sequences
to get (12).

Every nonsingleton subset of $\mathbb Z_2$ is contained
in a cylinder of the same diameter. Points cost zero
and have zero $\nu$-mass by (7),(9). For any Borel
$A\subset E_{gh}$ restrict to points of $A$ where
all cylinder masses from depth $n$ on are at most
$1+\epsilon$ times their gauge. By (12) the retained
mass increases to $\nu(A)$. Every cover of $A$ by
sets of diameter at most $2^{-n}$ costs at least
the retained mass divided by $1+\epsilon$. Hence
$\mathcal H^\varphi(A)\ge\nu(A)$.

## 5. A cover at the first high gap

Fix $0<\epsilon<1$. Set $h_t=(1-\epsilon)\sqrt{t\ln\ln t}$
for large $t$. Test for $l_t\ge h_t$ at dates $t_j=M^j$
with integer $M$ so large that
$$
 (1-\epsilon)^2 M/(M-1)<p_0<p<1.
$$
Write $t=t_j$, $m=Mt$. On any prefix satisfying (10)
and $t^{1/4}\le g=l_t<h_t$, we claim for large $j$
$$
 \nu(l_m\ge h_m\mid\mathcal F_t)\ge j^{-p}.                   \tag{14}
$$

Orient the current gap positively. Put $s=m-t$ and
round $q_\pm=s/2\pm 2s^{0.92}$ outwards to integers.
For a fair walk from $g$, the probability of staying
strictly positive through $q=q_-$ and ending at $y>0$ is
$$
 \Pr(S_q=y-g)-\Pr(S_q=y+g)
$$
by reflection at the first zero. Take attainable
$h_m+2\sqrt m\le y\le h_m+3\sqrt m$. Stirling's formula
gives the first term at least $c m^{-1/2} j^{-p_0}$
uniformly. In fact $|y-g|=O(\sqrt{m\ln\ln m})$,
the fourth-order exponent error is $O((\ln\ln m)^2/m)$,
and
$$
 (y-g)^2/(2q)
 \le ((1-\epsilon)^2 M/(M-1)+o(1))\ln j .
$$
The ratio of the subtracted term to the first is
$$
 \prod_{i=1}^g\frac{q-y+g-2i+2}{q+y-g+2i}
 \le\exp(-c gy/m)
$$
since $g\le y/\sqrt M$ and each factor is at most
$1-cy/q$. There are order $\sqrt m$ choices after
restricting parity. Summing gives a probability at least
$$
 c j^{-p_0}\min(g/\sqrt m,1)
 \gg j^{-p_0}g/\sqrt{m\ln\ln m}.
$$

Require that all subsequent displacements of the sign
walk from its value at $q_-$ through $q_+$ be smaller
than $\sqrt m$ in absolute value. The relative loss
is $o(1)$ by independence of future signs and the
maximal bound since $q_+-q_-=o(m)$. Discard failure
of (6) on the fresh block at absolute cost $O(s^{-4})$,
negligible even for $g=t^{1/4}$. There are at most
$q_+$ moves. The retained signs therefore exclude any
tie. All steps are active, so there are at least $q_-$
moves. This implies $l_m\ge h_m$ without any assumption
on the conditional law given the clock. To pass from
this Haar lower bound on the terminal event to (14),
weight its prefixes by $W_m/W_t\ge h_m/(2g)$ from
(7),(10). The strict slack $p_0<p$ absorbs constants.

Let $B_j$ mean avoidance of success from a fixed large
$j_0$ through $j$. The $\nu$-mass of bad prefixes among
these at $t=t_j$ is $O(t^{-1/4})$. Indeed (10) fails
at smaller cost, and on (10) with $l_t<t^{1/4}$ the
weight $W_t$ is $O(t^{1/4})$ on the surviving prefixes
of Haar probability $O(t^{-1/2})$. Thus
$$
 \begin{aligned}
 \nu(B_{j+1})&\le(1-j^{-p})\nu(B_j)+O(M^{-j/4}),\\
 \nu(B_j)&\ll_{j_0}\exp(-c j^{1-p})
 \end{aligned}                                                 \tag{15}
$$
by iteration from $\lfloor j/2\rfloor$. This proves
the reverse limsup bound in (12) by taking all $j_0$
and a sequence $\epsilon\downarrow0$.

First successes through $t_j$ give disjoint cylinders
of total gauge cost at most $d(g,h)/(1-\epsilon)$ by
(7). To cover **all** surviving inputs, also take the
cylinders surviving through $m=t_j$ with no success.

At $t=t_{j-1}$ failure of (10) has Haar probability
$O(t^{-12})$. On all remaining surviving prefixes,
(8) at the new state gives conditional probability
of survival through $m$ at most
$$
 C(1+l_t+\sqrt{\ln t})/\sqrt{m-t}
       \ll W_t\sqrt{\ln t}/\sqrt m
$$
since $W_t\ge\max(1,l_t)$. Each added cylinder has
cost $\sqrt{m\ln\ln m}$ times its Haar probability.
Their total cost is at most
$$
 O\left(\sqrt{m\ln\ln m}\,t^{-12}
       +\sqrt{\ln t\ln\ln m}\,\nu(B_{j-1})\right)=o(1)
$$
by (15). Send $j$, then $j_0$, to infinity, then
$\epsilon$ to zero. The upper cover and §4 prove
equality of total masses. Applying the lower bound
to a Borel set and its relative complement proves
$\mathcal H^\varphi|_{E_{gh}}=\nu$.

## 6. Rational maps and simultaneous splits

For a normalized rational pair stop on the first
prefix with both counts at least $m(I)$. Inputs that
never reach this stop have a row eventually even
forever. There are countably many by the bijection
of parity words with prefixes. They have zero gauge
measure and zero $\nu$-mass. Merged prefixes already
cost zero on $E_{gh}$. On each remaining stopped
prefix the renewed intercept is integral. The binary
similarity $y\mapsto w+2^t y$ multiplies gauge measure
exactly by $2^{-t}$ since for fixed $t$
$$
 \lim_{n\to\infty}
 \varphi(2^{-n-t})/\varphi(2^{-n})=2^{-t}.
$$
Apply this to covers in both directions, restricting
to the image cylinder. The conditional masses (7)
have the identical factor. Summing proves (1) and the
Borel equality for the rational pair. The same ratio
transfers the limsup on each cylinder. The normalizing
change of variable is an isometry preserving Haar
probability, so all assertions hold in the original
coordinates.

The pair measures now agree on intersections because
all restrict the same Hausdorff measure. The countable
cover gives sigma-finiteness. For a finite list containing
$g,h$, L14563 under "Consistency under restriction"
shows that the expected remaining distance for that
pair on prefixes still having three or more classes
tends to zero. This expectation is precisely the
$\nu$-mass of those prefixes. Thus on $E_{gh}$ the
eventual partition of the list almost surely has two
blocks. The same input gives the limiting expectation
on each prescribed two-block split separating $g,h$
as its split weight. The finite partitions only coarsen,
so their indicators for any fixed split converge to
the eventual indicators. Taking all finite lists and
witness pairs gives exactly two classes almost everywhere
on $E$, with the partition law of L14563. Requiring
only no crossing of a prescribed two-block split has
the same mass, since it forces separation of some fixed
pair and hence almost surely exactly that split.

The ratios $D_t/W_t$ are bounded martingales for
$\nu$, taking zero at zero-mass prefixes. Indeed their
cylinder integrals are $2^{-t}D_t$, consistent by the
Haar martingale. Also
$$
 \int(1-|D_t|/W_t)\,d\nu=d(g,h)-\mathbb E_{\mathbb P}|D_t|
       \longrightarrow0.
$$
The martingale limit therefore has modulus one
$\nu$-almost everywhere. Its sign is the eventual
strict ordering of the two counts. Members of each
class have equal counts from some date on, pairwise,
so the signs agree for any choice of representatives.
Countability gives measurable labels $p_g$ on a common
conull set. Integrating the limit on cylinders gives
(2), since the difference vanishes where the pair
merges. This finishes (a).

## 7. Branches and reversal

Right composition by $h\in G$ reindexes the maps and
adds the same degree to all counts. The isometry $h$
therefore preserves $E$ and $\mu$ and gives
$p_g(hx)=p_{gh}(x)$. After the bit $i$ the remaining
row is $\phi_i(g)$ of (3). This reindexing is onto,
since to obtain $3^a v+r$ one can begin with the
row $3^a x+2r-3^a i$.

Thus $2v+i\in E$ exactly when $v\in E$. Similarity
and comparison of the remaining rows prove the
first two identities of (3). For the identity row
$\phi_i(e)(v)=T(2v+i)$, giving the third by right
composition. In particular the inverse branches
$v\mapsto2v,(2v-1)/3$ each scale $\mu$ by half.
Countably many compositions of these changes and
their inverses preserve null sets on their domains,
so the formulas may be used repeatedly.

For a normalized pair $(d,I)$ the mass of a strict
reversal of the initial order at positive $d$ is
$(L(d,I)-d)/2$ by (1),(2). On a prefix the analogous
remaining mass is scaled by the Haar probability
of the prefix, including when the order is reversed
at that prefix. For (5) read $s=\lfloor N/3\rfloor$
bits. On $E_{hk}$ these fixed maps must still be
distinct at that date. For large $N$ the gap of $g$
against either has the initial sign of $a_g$ and
magnitude between $N/2$ and $2N$. Both remaining
intercepts have logarithmic sizes and denominator
exponents $O_{h,k,C}(N)$ after normalizing the pairs,
by the word formulas. If the label of $g$ is wrong,
it reverses against one of $h,k$ since these have
opposite labels. By (11) the mass of either reversal
given a fresh input is $O_{h,k,C}(1)$. Multiply by
the cylinder factors and sum. The fixed pair survives
with Haar probability $O_{h,k}(N^{-1/2})$ by L14682(c).
This proves (5) and completes (c).

## 8. A section and the inverse to the partition

For any $S$ of positive degree $a$, the intercepts
of $S^j$ have log heights $O_S(1+|j|)$ by the geometric
sum formula. Apply (5) on each $E_{hk}$ along positive
and negative dyadic powers $j=\pm 2^n$. Summability
and the countable cover give the claimed limits along
these subsequences. Also for every positive $n$,
$$
 \mu\{P_0=1,P_n=0\}
       =(d(e,S^n)-na)/2=O_S(1)
$$
by (11).

Let $B$ be the invariant set of infinitely many changes
towards $+\infty$. Its subset with $P_0\ne P_1$ has
finite measure. Mapping to the next change is injective
there, preserves measure piecewise by powers of $S$,
and hence is onto modulo null sets by finiteness.
It interchanges the two directions of change. Thus
$\int_B(P_1-P_0)\,d\mu=0$, and telescoping gives zero
for every signed lag $n$. For the set of infinitely
many changes towards $-\infty$ use the previous change
map in the same argument.

On either such $B$, both directions of difference
between $P_0$ and $P_n$ therefore have uniformly
bounded mass for all positive $n$ and, by invariance,
all negative $n$. Fatou along the two dyadic tails
bounds the masses of $B\cap\{P_0=0\}$ and $B\cap\{P_0=1\}$.
On this finite invariant set, dominated convergence
would make the constant integrals of $P_n$ equal
both zero and $\mu(B)$. Hence $B$ is null. Both full
tails have the required eventual values.

Consequently (4) is a finite sum pointwise and shifts
by one. The translates of the zero level partition
the retained space. Since $P_1-P_0$ is integrable,
sum it first along each orbit from this section.
The sum telescopes to one, and its integral over $E$
is $a$ by (2), proving (4).

Finally take $F(x)=3x+1$. The two tails for $S=F$
ensure a separating pair $h,Fh$ among successive
powers. Choose the first witness in a fixed enumeration
using the unordered partition. If $h(x)$ were odd,
$h$ and $Fh$ would agree after one step in both site
and adjusted count. Thus $h(x)$ is even, determining
the low bit $i$ of $x$. The explicit even preimages
of $\phi_i$ in §7 recover the entire partition at
$(x-i)/2$. Iterate on the common conull set to obtain
all bits measurably. This proves (b).
