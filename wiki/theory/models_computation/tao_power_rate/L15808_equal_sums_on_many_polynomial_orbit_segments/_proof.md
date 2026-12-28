---
name: theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_proof
desc: |
  Select a set with few compatible differences and
  estimate the information in a gap between two sites.
  Iterate over scales using rotation denominators.
tags: []
sources: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:30:17Z
---

# theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_proof

***

Take either row of the [statement](_index.md) and put
$K=N^g$. Write $d$ for the degree bound, using the actual
degree for a fixed polynomial. Use $\delta=0$ in the
coefficient-uniform case. Thus $g+\delta/2\le b$. Write
$\sigma=0.49$ or $1-\tau$ respectively for the segment
exponent. The finest precision will be $N^{-A}$, with
$$
 A=1+400g+200\delta \quad\text{in the first row},\qquad
 A=1.02\quad\text{in the second}.
$$
In particular $A\le1.04$. Use natural logarithms unless
marked otherwise. Constants may depend on the fixed parameters
in the statement. We contradict $E(P,U)\ge M^3/K$ for all
sufficiently large $N$.

The proof selects many outputs for which almost every pair
has its difference in a short list. At each scale we use
one such pair in each of two observations. A gap along the
orbit can be recovered from those observations and one
more difference. Its slope and the location of one endpoint
then give a lower bound on the entropy at that scale.

## Popular differences and compatible pairs

Translate by $-P(0)$. For a fixed polynomial we can discard inputs below
a fixed threshold depending on it, at a cost $O_P(M^2)$ identities since
a fourth value has bounded multiplicity given three. The threshold will
make the leading term dominate on all remaining input bands. Split by
sign, isolating the zero class whose energy is at most $d^4$.
Reflect the negative values and remove multiplicities. Some resulting positive set has
energy $\gg M^3/K$. Indeed mixed four-term counts are bounded by the
product of the fourth roots of the four energies by three applications
of Cauchy-Schwarz. For four multisets, compare their two histograms
of pair sums by Cauchy-Schwarz, allowing a shift on one side.
The squared norm of each histogram is an inner product of the two
individual difference histograms and is bounded by the square root
of the product of their energies. This proves the four-sample
conclusion of the statement and, by the support bound on a
histogram with $M_1M_2$ total mass, also the two-sample conclusion
once the individual estimates hold. Expanding over parts and
using the four-sample inequality shows that the fourth root is
subadditive, and each value has at most $d$ preimages.

There is a factor-four band $W$ of $m$ distinct positive values with
$E(W)\gg M m^2/K$. For completeness, cover by bands
$[2^{k-1},2^{k+1})$ with all integer $k$. A largest summand and the
larger summand on the other side of an identity share a band.
Cauchy-Schwarz on their difference counts bounds the square root of the
original set's energy by eight times the sum of the square roots of the
band energies. Indeed for each band, the chosen opposite-side
difference and the remaining difference must be equal. Their
histograms have norms the square roots of the band energy and
the original energy respectively. There are at most eight choices
of sides and positions, and we divide by the latter norm.
Band sizes sum to at most $2M$, proving this assertion.

Choose a dyadic level $R\le r_W(t)<2R$ of ordered difference counts
supporting at least a constant times $E(W)/\log N$ energy. Let $D$ be
the labels in this level and join two copies of $W$ when the left
minus right difference is in $D$. Write $\xi m^2$ for the edge count.
Then
$$
 R\xi\gg M/(K\log N),\qquad
 \xi m\gg M/(K\log N),\qquad
 |D|\ll\xi^2 m^2 K\log N/M.
$$
Call two left vertices compatible if they have at least
$\xi^2m/(\log N)^6$ common neighbors. The set $E_0$ of differences
of compatible pairs satisfies
$$
 |E_0|\le |D|^2(\log N)^6/(\xi^2m)
     \ll \xi^2m^3 K^2(\log N)^8/M^2.                 \tag{1}
$$
Each common neighbor gives a different ordered pair of labels with
that difference. Use $U$ from now on for the neighborhood of a uniform right vertex. Then
$\mathbb E(|U|^2-(\log N)^4\#\{\text{ordered incompatible pairs in }U\})$
is at least $\xi^2m^2/2$ for large $N$. Fix a realization attaining
this, and remove vertices with more than $|U|/(\log N)^2$ incompatible
partners there. At most $|U|/(\log N)^2$ are removed. The final
geometric selection below will keep $n\gg_d |U|/\log N$ vertices,
so every retained vertex will have fewer than $n/16$ incompatible
partners among the retained vertices.

## Time blocks at the current precision

For $0\le a\le A$ put
$$
 h=N^{-a},\qquad
 \epsilon=N^{-\max(a,0.51)-0.0001}.
$$
Choose the rotation exponent by the row in the statement,
$$
 \beta=
 \begin{cases}
   \min(0.50,1-0.95a-0.0003)&\text{first row},\\
   0.996\tau&\text{second row}.
 \end{cases}
$$
Let $\theta=\log_2 3$. Choose the largest integer $q\le N^\beta$
with a coprime $p$ such that $|q\theta-p|\le1/q$. Put
$u=\log_N q$. Uniformly in $a$ for large $N$,
$$
 \beta/16.1\le u\le\beta,\qquad \beta\le0.50.  \tag{2}
$$
The lower bound on $\beta$ is $0.0117$ in the first row and a
fixed positive constant in the second. In fact pigeonholing to $\lfloor N^\beta\rfloor$ and reducing gives
a candidate denominator with error at most $1/\lfloor N^\beta\rfloor$.
Use the [elementary lower bound](arithmetic.md)
$|q\theta-p|\gg q^{-16}$ on the reduced denominator and then
maximality of the chosen $q$.
Every $0<|j|\le q/2$ has $\|j\theta\|\ge1/(2q)$ by coprimality.

Cut each original segment into blocks of $\lfloor q/4\rfloor$ dates
with possibly one shorter final block. Even the final blocks number at most
$N^\sigma\le N/q$, so there are $O(N/q)$ blocks.
Discard those with reciprocal sum $\sum_i 1/x_i>\epsilon/100$.
The cost in dates is
$$
 O(q N^\sigma(1+\log N)^2 + q\epsilon^{-0.95}).               \tag{3}
$$
Indeed, put $\alpha=H_2(\log_3 2)<0.95$ and choose a fixed
$s'$ with $\alpha<s'<0.95$. Discard first all blocks meeting
$x\le N^{\sigma/s'}$. The [occupation estimate](arithmetic.md)
$$
 \#\{x_i\le 2^k\}\ll 2^{k\alpha}+(k+1)^2 N^\sigma
$$
gives the first term of (3). Above the cutoff the dyadic sum
of $x_i^{-0.95}$ is bounded. The term involving $N^\sigma$ costs
$O((1+\log N)^2 N^{\sigma(1-0.95/s')})$ since $\sigma>0$ in
both rows. The power $0.95$ is subadditive on nonnegative
numbers, so the remaining blocks with excessive reciprocal
sum cost the second term of (3). These deletions refer to
the original sample, even when only $M$ dates were retained.

The two powers of $N$ in (3) are at most $0.99$ and $0.999795$
in the first row. In the second row they are at most
$1-0.004\tau$ and $0.0249+0.95(1.02+0.0001)=0.993995$.
In both rows these are strictly less than $1-g-\delta$,
using $g+\delta\le 2b$.

Two dates in a surviving block, oriented in either order, have
$x'/x=\lambda\exp(O(\epsilon))$ for
$\lambda=3^j2^{-l}$ with signed lag $l$ and signed odd count $j$.
This follows by multiplying the exact odd factors $1+1/(3x_i)$.
Different slopes, including one, have logarithms separated by
$\gg1/q$ since differences of signed odd counts are at most $q/2$
in magnitude. The signed lag is determined by the slope. On an
input band $[Y,2Y)$ the normalized arguments $x/Y$ in a surviving
block are separated by $\gg1/q$ since $q\epsilon=o(1)$.
Thus an interval of width $r$ contains $O(N(r+1/q))$ surviving
normalized inputs. The choice of $q$ here depends only on $a,N$.

## Geometric selection

Return to the retained vertices of $U$ after the partner test. Their positive inputs lie in
$O_d(1)$ dyadic bands. If two monomial magnitudes are within a
factor $2d$ of the maximum then their ratio restricts the argument
to such a bounded number of bands. Otherwise a single monomial
controls the magnitude within a factor two, and the output band
gives the same conclusion since there is no constant. Choose a most
populated band $[Y,2Y)$. Write $w=x/Y$ and normalize the translated,
possibly reflected polynomial in $w$ by its largest absolute scaled
coefficient, obtaining $R(w)$. Set $J(w)=wR'(w)$,
$K_*=N^{g+\delta}(\log N)^4$.

In the variable-coefficient case discard at the initial precision
$a=A$ the bad blocks of (3). Discard also every input with
$|J'|<c_d K_*^{-v}$ or within distance $1/K_*$ of the real part
of any root of $R'$ or $J'$, including real roots. The first
sublevel set has length $O_d(1/K_*)$ in $O_d(1)$ intervals. Indeed,
if $R(w)=\sum_j c_jw^j$, a polynomial in $w\partial_w$ of order
$v$ applied to $J'=\sum_j j^2 c_j w^{j-1}$ has all active terms
positive and is at least $2^{-v}$ on $[1,2]$. Use one half-integer
root at each sign change of the active exponents $j-1$ and choose
the overall sign. Thus some derivative through order $v$ is uniformly
bounded away from zero. Cutting where these derivatives reach the
two signed levels of a suitably small constant partitions the band
into $O_d(1)$ intervals with a single such derivative on each.
Ignore constant derivatives in making cuts. A $k$th finite difference
inside a sublevel interval of width $r$ is $\gg_d r^k$ by integration
for $k\ge1$, while bounded by $O_d(K_*^{-v})$ there. Order zero
excludes the interval outright. For $v=0$ choose $c_d$ small enough
that no point is removed by the sublevel condition.

We have $q\gg K_*^{v+2}N^c$ at all precisions for some $c>0$.
Indeed $\delta=0$ in this case. In the first row the minimum
of $\beta$ is $\min(0.50,0.0497-380g)$, and
$$
 (16.1(v+2)+380)g\le(16.1(v+2)+380)/(330(v+26))<0.0497.
$$
In the second row $0.996/16.1>4/65$, giving the assertion
from (2) and $g\le4\tau/(65(v+2))$.
Hence the interval estimate and (3) cost $o(|U|)$ points.
Cut the remaining intervals by dyadic distances to the indicated
real parts from $1/K_*$ up to four, ignoring roots with real parts
outside $[-1,4]$ for this partition. This gives $O_d(\log N)$
intervals. Keep a most populated one. Throughout it and its
$1/(4K_*)$ enlargement the magnitudes of $R',J'$ are respectively
comparable to some $s,t>0$ and their signs are fixed, by factoring
into roots and comparing each distance. With $T_*=t/s$,
$$
      K_*^{-v}\ll_d T_*\ll_d K_* .
$$
The upper bound uses $J'/R'=1+w R''/R'$ and the sum of reciprocal
root distances. The lower bound uses $|R'|\ll_d1$.

For a fixed polynomial use the whole chosen band after the initial
low-input cutoff. Its threshold makes the leading monomial dominate
both derivatives even on $[1/2,3]$, so take $s=t=T_*=1$ with
comparisons depending only on the degree. The bounds
$K_*^2=o(q)$ and (3) suffice for this case. Indeed
$2(g+\delta)\le0.0004<0.0117/16.1$ in the first row
and $2(g+\delta)\le\tau/1500<0.996\tau/16.1$ in the second.

Call the selected normalized outputs $z=R(w)/s$ the set $S$, with
$n=|S|\gg_d |U|/\log N$. The map from $w$ to $z$ has upper and
lower Lipschitz bounds depending only on $d$ on the enlarged interval.
Rescale the compatible difference labels (1) correspondingly. Write
$B=N/n$ and $L=\max(1,|E_0|/n)$ using the rescaled labels.
The graph bounds give
$$
 B\ll K N^\delta (\log N)^2,\qquad
 B L\ll K^2 N^\delta(\log N)^{10}.                            \tag{4}
$$
Indeed $n\gg_d \xi m/\log N$ and
$BL=\max(B,N|E_0|/n^2)$, with second argument
$\ll_d NmK^2(\log N)^{10}/M^2$ by (1). Use $m\le M$.
By the exponent comparisons after (3), that deletion loses
only a fraction $O(N^{-c})$ of $S$ at every precision, for
some $c>0$. The set $S$ and the scales
$s,t$ remain fixed at all stages. Only the sites eligible as auxiliary
random choices change with the precision.

## Entropy recurrence

For a real random variable $X$ on a finite support write
$[X]_h=\lfloor X/h\rfloor$, $H_h(X)=H([X]_h)$ with Shannon entropy
in nats. Use the chain rule, conditioning, and the support and largest
atom bounds. These follow from $H=-\sum p\log p$, concavity, and
$-\log p\ge-\log p_{\max}$. Coarsening a cell of width $h$ to
width $r\ge h$ leaves at most two possibilities. Given a summand,
a cell for a sum determines the other's same-width cell up to
two possibilities. All such ambiguities cost $O(1)$.

Fix $a$ and the time blocks above. Put
$$
 W_0=\max(1,1/T_*),\quad \rho=W_0T_*/q,\quad
 \Delta=C B W_0/q
$$
with a sufficiently large constant $C$. Then $\rho\ge1/q$ and
$\Delta=o(1/K_*)$ uniformly by (2) and the geometric selection.
We show that for any law of $X$ on $S$ with atoms at most $4/n$,
if $h\le\rho$ there exists another such law $Z$ satisfying
$$
 H_h(X)\ge H_{h/\rho}(Z)+\log(1/\rho)
                      -3\log(BL)-O(1).                        \tag{5}
$$
If $h>\rho$, then $H_h(X)\ge\log(1/(Bh))-O(1)$ directly by the
interval bound for the surviving sites. Here one first conditions
on surviving the current blocks, losing $O(N^{-c}\log N)=o(1)$
in this lower bound.

For (5), within every surviving block partition $[1,2]$ into bins
of width $\Delta$ with a possible shorter last bin. Only surviving
members of $S$ count in bin populations and as alternatives.
$X$ still has its original law on all of $S$. There are
$O(N/(q\Delta))=O(n/(C W_0))$ bins. For a sufficiently large
constant multiplying $W_0$ as a minimum bin size, and then $C$
sufficiently large, fewer than $n/16$ sites are in smaller bins.
Each site in a retained bin has at least $c W_0$ alternative sites
in the same bin at distances $\gg W_0/q$, by within-block
separation. The alternatives are chosen in either time direction.

Draw $X$ as prescribed. Given $X$, take $Z$ uniformly among sites
in these retained bins compatible with $X$. Given $Z$ alone, take
$Z'$ uniformly among its alternatives. Finally take $Y$ uniformly
among surviving sites compatible with both $X$ and $Z'$.
The symbol $Y$ here denotes a random output, unrelated to the
earlier band endpoint. The pools for $Z$ and $Y$ have size at least
$n/2$ by the bad-partner bound. In particular $Z$ has atoms at
most $2/n$. Put
$$
 D_* = Z'-Z,\qquad W=X-Y,\qquad
 C_*=(X-Z,Y-Z').
$$
Both coordinates of $C_*$ and also $W$ belong to $E_0$. The
difference of the coordinates is $W+D_*$. The joint law of
$(X,Z,Y)$ has atoms $O(n^{-3})$. Since $Z'$ depends only on $Z$
and fresh randomness,
$H(X\mid Z,Z')=H(X\mid Z)\ge\log n-O(1)$.
Also $H(Y\mid X,Z,Z')\ge\log n-O(1)$. Consequently
$$
 I(C_*\,;\,(Z,Z'))\le2\log L+O(1).
$$
Here $I$ is mutual information, the drop of entropy on conditioning.
Thus
$$
 \begin{aligned}
 H_h(D_*)&\le2\log L+H([D_*]_h\mid C_*)+O(1)\\
 &\le2\log L+H_\rho(D_*)+H_h(W)-H_\rho(W)+O(1).
 \end{aligned}                                                 \tag{6}
$$
Indeed $C_*$ and the cell of $W$ at width $h$ determine the cell
of $D_*$ up to two possibilities. The cell of $W$ at width $\rho$
given $C_*$ costs at most $H_\rho(D_*)+O(1)$. Its refinement costs
at most $H_h(W)-H_\rho(W)+O(1)$.

The choice of $Y$ and the interval bound give
$H_\rho(W)\ge\log(1/(B\rho))-O(1)$ by conditioning on $X,Z,Z'$.
Moreover $H(W)\le\log(Ln)$, while
$$
 H(W\mid [W]_h)\ge H(X\mid Y,[W]_h)
      \ge \log n-H_h(X)-O(1)
$$
by the joint atom bound on $X,Y$. Indeed
$$
 H(X\mid Y,[W]_h)=H(X\mid Y)-H([W]_h\mid Y),
$$
and $Y,[X]_h$ leave at most two cells for $W$.
Hence
$H_h(W)\le H_h(X)+\log L+O(1)$.

It remains to recover entropy from the gap. For $Z=R(w)/s$ and
the chosen alternative, let $\lambda$ be its signed time slope.
Then $D_*=F_\lambda(w)+O_d(\epsilon)$ with
$$
 F_\lambda(w)=(R(\lambda w)-R(w))/s,\qquad
 F_\lambda'(w)=(J(\lambda w)-J(w))/(s w).
$$
We have $W_0/q\ll |\lambda-1|\ll\Delta$. The enlarged derivative
interval applies for every $w$ in the chosen interval, even for a
slope obtained at another $w$. Thus
$|F_\lambda'|\asymp_d T_*|\lambda-1|$ with fixed sign, bounded
below by a constant times $\rho$ and above by $O_d(B\rho)$.
For fixed $[D_*]_h$ and slope there are $O_d(1)$ possible cells of
$Z$ at width $h/\rho$.

For fixed $[D_*]_h$ there are $O_d(B)$ possible slopes. If $T_*\ge1$,
this follows from slope separation and $\Delta=C B/q$.
If $T_*<1$, evaluate all candidate $F_\lambda$ at any single point
of the interval. Their values there are separated by $\gg_d 1/q$
using the bounds on $R'/s$. Each is within $O_d(B\rho)$ of the
given gap cell by the derivative upper bound, and now $\rho=1/q$.
This proves the count in either case.

The alternatives given $Z$ have distinct slopes by uniqueness of
the signed lag. Therefore the joint entropy of $[Z]_{h/\rho}$
and $\lambda$ is at least $H_{h/\rho}(Z)+\log W_0-O(1)$.
The cell and slope counts give
$$
 H_h(D_*)\ge H_{h/\rho}(Z)+\log W_0-\log B-O(1).
$$
Since $|D_*|\ll_d\Delta$, we also have
$H_\rho(D_*)\le\log(B W_0)+O(1)$.
Substitute in (6) with the two bounds on $W$. The $\log W_0$
terms cancel and the result is (5).

## Number of steps and conclusion

Start with $h=N^{-A}$ and a uniform site in $S$. While $h\le\rho$
apply (5), replacing $h$ by $h/\rho$ and the law by that of $Z$.
Put $t_0=\log_N\max(1,T_*)$. The update
$a'=a-u+t_0$ stays nonnegative. In the fixed-polynomial case
$t_0=0$. In the other case $T_*\ll_d K_*$ and $\delta=0$,
so $t_0\le g+o(1)$.
If the number of updates is at most $D$, then (5) telescopes
with the terminal bound. By (4) we obtain
$$
 \log n\ge H_{N^{-A}}(X)\ge
 \big(A-6D(g+\delta/2)-g-\delta\big)\log N-O(\log\log N) ,
$$
where $X$ has the initial uniform law. We show for both
rows that the coefficient exceeds one, contradicting $n\le N$.

**Second row.** For large $N$, $t_0\le0.00017\tau$, so each
decrease in $a$ is at least $(0.996/16.1-0.00017)\tau>0.061\tau$.
Since $17(0.061)>1.02$, use $D=17/\tau$. The loss is at most
$$
 (17/\tau)6\tau/6000+\tau/3000<0.02.
$$

**First row.** We have $t_0\le0.000101$ for large $N$.
In particular $a$ decreases strictly by (2).
To bound the number of steps use maximality of the denominator.

While $\beta<0.50$ and its next value $\beta'$ is also below the
cap, $\beta'=\beta+0.95(u-t_0)$. Consider
$$
                  \Phi=7\ln u+\beta/u .
$$
The next $u'\ge u$ by maximality. If $r=u'/u>1$, then $u'>\beta$
by the same maximality, and
$\beta'/u\le r+1$, $r<18$ by (2). Thus
$$
 \Phi'-\Phi
 =0.95(1-t_0/u)+7\ln r-(\beta'/u)(1-1/r)>0.8.
$$
Indeed $r-1/r\le7\ln r$ for $1\le r\le18$ since
$2\sinh x/x$ increases for positive $x$ and $\ln18>2.6$.
The same increment holds for $r=1$ directly. The range of $\Phi$
has length less than 36. Write it as
$7\ln\beta+z-7\ln z$ with $1\le z=\beta/u\le16.1$.
The first term varies by less than 28 and the second lies between
$-7$ and 1 by elementary calculus. There are at most 44 such steps,
then at most one crossing step. At the cap $a\le0.4997/0.95$ and
every decrease is at least $0.50/16.1-0.000101$, permitting at
most 17 further steps.

Thus take $D=62$. The loss is at most
$(372+2)(g+\delta/2)$, strictly below $400(g+\delta/2)=A-1$.
This completes the proof.
