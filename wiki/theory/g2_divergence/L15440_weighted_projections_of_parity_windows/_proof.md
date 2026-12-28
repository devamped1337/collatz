---
name: theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof
desc: |
  Weight the shifts of rounded increments conditionally on
  residue shifts. One zero suffices to sum the weights through
  the rest of a side. Three four-point counts use the penalties
  for gains on successive parts of the same list of windows.
tags: []
sources: []
created: 2026-12-26T07:54:03Z
updated: 2026-12-26T07:54:03Z
---

# theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_proof

***

For [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]].
The main estimate is for uncorrected $T=T_1$ on arbitrary intervals.
We use the family of L15072, the separation argument of L13886,
and the local bounds of L14098. Section 7 handles offsets and
corrections. Section 8 gives the visit estimates, including
those using record cells.

## 1. One family and its windows

Use binary logarithms unless written $\ln$. Let $N(K,m)$ be the
largest number of distinct $T^{Km}$ images on an interval of $2^m$
consecutive integers. Put
$$
 \alpha=\inf_{K\ge1}\limsup_{m\to\infty}m^{-1}\log N(K,m),
 \qquad a_*=0.905947.
$$
Suppose $\alpha\ge a_*$. Apply the extraction in
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_proof|L15072, “The translated family”]].
It uses only $\alpha>0$. In particular, at the first crossing of
$3^{J_i}2^{-i}\le2^{-\nu m}$ before $Hm$, for fixed $H$ and
$0<\nu<1$, grouping by $i,J_i$ puts the states in intervals
of diameter at most $2^{(1-\nu)m}+Hm$. The infimum defining
$\alpha$ makes the number of remaining distinct endpoints from
these groups exponentially negligible, by taking a sufficiently
long common suffix. The compactness step thus gives one family
of $2^{(\alpha+o(1))m}$ starts on an interval $(b,b+2^m]$ along
a subsequence, with the following estimates uniform on each
bounded interval of $i/m$. Write $y_i=T^ix$ and
$$
 L_i=3^{J_i(x)}2^{-i},\qquad W_i=y_i/L_i .
$$
Then
$$
 \log L_i=mF(i/m)+o(m),\qquad W_i=x+O(2^{o(m)}),\qquad
 W_{i+1}-W_i=\frac{y_i\bmod 2}{2 L_{i+1}} .
$$
Here $F(0)=0$, $F\ge0$, and
$-v\le F(t+v)-F(t)\le(\log 3-1)v$ for $t,v\ge0$.

Put $g(t)=\inf_{w\ge t}F(w)$. Then $g$ is nondecreasing,
$(\log 3-1)$-Lipschitz, and locally constant off $\{F=g\}$.
For tolerance $\epsilon>0$ start a window at $t$ with
$F(t)-g(t)\le\epsilon$. Its width is $b_i>0$, its end
$u=t+b_i$, its gain $d_i=g(u)-g(t)$, and its size $s_i=b_i+d_i$.
The next start is the first admissible time at or after $u$.
It exists by continuity and the definition of $g(u)$. No open
gap skipped this way contributes gain. One can
prescribe $s_i$ since $u+g(u)$ is continuous, strictly increasing,
and unbounded. Put $p=1/\log 3$. Then
$$
 b_i\ge p s_i,\qquad 0\le d_i\le(1-p)s_i .
$$

Use a fixed finite schedule starting at zero, and write $t_i,u_i$
for the starts and ends. Set $r_i=\lfloor mt_i\rfloor$,
$l_i=\lfloor mb_i\rfloor$. Restrict to a largest part on which
the odd counts at $r_i,r_i+l_i$ are fixed. This costs $o(m)$
bits. The number of odd departures within the window is at least
$mp(s_i-\epsilon)+o(m)$. An ordinary symbol is
$$
 \left(y_{r_i}\bmod 2^{l_i},
       \left\lfloor 2^{mg(u_i)}(W_{r_i+l_i}-W_{r_i})\right\rfloor
 \right).
$$
The residue determines the parity word and hence the second
coordinate, by the increment identity and the frozen starting
count. A terminal observation may keep only its residue. Then
count only its width for separation, with gain level $g(t_i)$.
We can freeze several fixed schedules at once, including different
residue widths at one terminal start.

### Separation and completion

Use [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886 (M5) to (M7)]]
on a difference of two rows of the family, or a difference of
two such differences. Write $U_i$ for the signed integer at
$r_i$, $X_i=U_i/L_{r_i}$, and $\widehat V_i$ for the signed
second coordinate. For $j>i$,
$$
 \begin{aligned}
 |X_j-X_i|&\le2^{-mg(t_i)+o(m)},\\
 \widehat V_i&=2^{mg(u_i)}(X_{i+1}-X_i)+O(2^{o(m)}),\\
 |X_j-X_i|&\le2^{-mg(u_i)+o(m)}\quad(\widehat V_i=0).
 \end{aligned}                                                     \tag{1}
$$
Indeed sum the increments from the start or end, allowing for
rounding. Suppose the signed symbols vanish on a nonempty set
$O$ of observed positions with last index $j$. Then at least one
$U_i$, $i\in O$, is zero for all sufficiently large $m$ if
$$
 \sum_{i\in O} b_i+\sum_{i\in O,\ i<j}d_i
                >1+g(t_j)+|O|\epsilon .                            \tag{2}
$$
Only the last observation in $O$ may be residue alone. For a last
ordinary symbol add $d_j$ on both sides to count its full size.

Here are the hypotheses for (2). The common interval origin $b$
cancels in $X_i$, so $|X_i|\le2^{m+o(m)}$ even on a distant
interval. At the places two and three the coordinate product
is at most $2^{-r_i-l_i}3^{J_{r_i}}$ by divisibility of $U_i$.
At infinity take consecutive differences in observed order and
the last coordinate. By (1) the product over all forms and
places is exponentially small under (2). Clearing by a common
power of three leaves the product unchanged and gives integer
height $2^{O(m)}$. Thus the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
applies with fixed forms, dimension, and positive exponent, if
all coordinates are nonzero and the dimension is at least two.

In the reduction of (M6) each surviving coordinate ends a
consecutive group and has the ternary bound from its first
index, up to a constant. On a subsequence use the resulting
fixed rational relation to bound the last participant at three
by the bound of its immediate surviving predecessor $i$. Delete
$i$ and merge the groups. If $\iota$ began the participant's
group before merging, the increase in the normalized log product
bound is at most
$$
 t_i+b_i+g(u_i)-(\log 3)J_{r_\iota}/m+o(1)\le o(1),
$$
since $t_\iota\ge u_i$ and $F(t_\iota)\ge g(u_i)$. The real
difference before the deleted coordinate still obeys (1).
This also covers zero coefficients on intervening positions.
Iteration would give a nonzero integer in dimension one with
product below one, impossible. This proves (2).

**After a zero.** If $U_i=0$ before all the positions in $O$,
the 1 on the right of (2) may be omitted. Indeed (1) now gives
$|X_j|\le2^{o(m)}$ since $g\ge0$. Only the last real form
uses this improvement and the reductions keep its coordinate.

From $U_j=0$, every earlier $|U_i|$ is at most
$2^{\epsilon m+o(m)}$ by (1). From $U_i=\widehat V_i=0$,
$$
 |U_j|\le 2^{m(g(t_j)-g(u_i)+\epsilon)+o(m)}\qquad(j>i).           \tag{3}
$$
If an agreeing residue has greater width than this exponent
per bit, its signed integer vanishes by divisibility.
Thus if the integer at some start vanishes, all earlier integers
and the rounded discrepancies up to but excluding that start
cost a factor
$$
              \mathcal B=2^{(O_k(\epsilon)+o_m(1))m}
$$
in our counts with $O(k)$ fixed observations, by (1). We use
the same notation for bounded products of such factors at
fixed $k$. For a single difference a zero implies
$|x-x'|\le2^{o(m)}$ by the formula for $W_i$. In the forward
direction, given $U_i,\widehat V_i$, (1) leaves at most
$2^{\epsilon m+o(m)}$ possibilities for $U_{i+1}$ since
$F(t_{i+1})\le g(u_i)+\epsilon$.

### Alphabet costs

Use the parameters of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098 §§1 and 4]].
Write $H_2$ for binary entropy and put
$$
 \begin{aligned}
 h&=H_2(p),& J&=-\log(1-p),& P&=\frac p{4(1-p)\ln2},\\
 R&=\log 6.37675795,& C&=R-4p\log 1.52,\\
 \sigma&=3(h+C)/7,& \tau&=\sigma-R/4,\\
 \chi&=(J-h)/2,&\Delta&=J/2-R/4 .
 \end{aligned}
$$
Costs are binary logarithms divided by $m$. For ordinary
symbols of total size $u$ and gain $d$, the product alphabet
costs at most
$$
                  hu-Jd-2P d^2/(u-d) .                            \tag{4}
$$
A terminal residue of width $v$ costs at most $hv$. Allow
errors vanishing as $m\to\infty$ and then $\epsilon\downarrow0$
with bounded window count and aggregate width bounded below
in (4). Indeed the product of binomial counts is at most the
binomial count for the combined widths and odd count. Its
odd fraction is at least $p(1+d/(u-d))$ up to vanishing errors.
Use the entropy tangent at $p$, $pH_2'(p)=h-J$, and
$H_2''(x)\le-1/(p(1-p)\ln2)$ for $p\le x<1$. The quadratic
upper bound is decreasing with bounded derivative up to one.
An odd fraction just below $p$ can use the tangent alone.

For a residue alphabet at $i$ let $P_{i,0}(v)$ count bases $x$
with $x,x+v$ present. Let $Q_{i,0}(z,v)$ count bases with
$x,x+v,x+z,x+v+z$ present. Write $P_i,Q_i$ for these counts
on the full symbols in the product of the residue group and
the integers. Use counting measure for all norms. Put
$$
 \begin{aligned}
 (z_{10},V_{10})&=(1.722,3.97089988),\\
 (z_{11},V_{11})&=(1.678,3.81937414),\\
 e_q&=p\log z_q,\qquad m_q=\tfrac12\log V_q-e_q .
 \end{aligned}
$$
Then for $q=10,11$,
$$
 \begin{aligned}
 \frac1{2m}\log\|P_{i,0}\|_q
   &\le m_q b_i-e_q d_i+O(\epsilon)+o_m(1),\\
 \frac1m\log\|Q_{i,0}\|_6
   &\le C s_i-R d_i+O(\epsilon)+o_m(1).
 \end{aligned}                                                     \tag{5}
$$
Indeed the common odd count $j_i$ is at least
$mp(s_i-\epsilon)+o(m)$. L14098 (1) bounds the two norms
by constants times $V_q^{l_i}z_q^{-2j_i}$ and
$6.37675795^{l_i}1.52^{-4j_i}$ respectively. This uses the
three integer vector inequalities in its (2).

## 2. Weighted projections

Call some of the ordinary positions main and put them on
two sides $X,Y$. Retain one row per joint main vector. We
will ensure by (2) that equal main vectors force a zero, so
the representatives still number $N=2^{(\alpha+o(1))m}$.

In the pair count draw one edge per representative between
its two side vectors. In the four-point count we also have
matching data $M$ off the main list. For fixed full main
shift $z$ consider pairs of representatives agreeing on $M$
with second main vector equal to first plus $z$. Draw the
first member of each pair as an edge. Both graphs are simple
since in the second case $z$ and the first member specify
the second.

In either graph let $A_X,A_Y$ count ordered pairs of vertices
on each side sharing a neighbor, once per pair including
diagonal pairs. The number of edges is at most $\sqrt{A_X A_Y}$.
For a vertex of positive degree the number sharing a neighbor
with it is at least the average degree of its neighbors. Summing
on the two sides bounds $A_X,A_Y$ below by the sums over edges
of one degree ratio and its reciprocal. Use Cauchy-Schwarz.

### Weights on one side

Fix a side. Its vertex pairs give a set of realized shifts
$v$, each with a witness consisting of two edges with the same
opposite vertex. Write $v_i=(b,j)$ for its residue and rounded
increment shifts at $i$. With the horizontal shift $z$ fixed
in the four-point case, put
$$
 F_i(b,j)=P_i(b,j)\quad\text{or}\quad
 F_i(b,j)=Q_i(z_i,(b,j))
$$
respectively. At fixed $v$ the number of vertex pairs is at
most $\prod_i F_i(v_i)$ over this side. The bases and shifts
specify both vertices. In the four-point graph the two partners
supply the other two required corners. No factor for the number
of witnesses is needed.

On the positive support put
$$
 \bar F_i(b)=\sum_j F_i(b,j),\qquad
 \mu_i(j\mid b)=F_i(b,j)/\bar F_i(b),\qquad
 \mu(v)=\prod_i\mu_i(j\mid b)
$$
using $(b,j)=v_i$ in the product. Consider a projection to
a subset $I$ of this side. Require that for two realized shifts
agreeing **in full** on $I$, comparison of their witnesses
gives an actual zero of the signed integers at a start from
which all positions through the last varying one belong to
$X\cup Y$. Here the signs compare the two edge differences,
so the signed symbols vanish on $I$ and on the opposite side.

Under this requirement the total $\mu$ weight with prescribed
**residue** shifts on $I$ is at most $\mathcal B$. First
prescribe also the increment shifts there, omitting the weights
on $I$. Choose one realized reference with these data and one
witness for it. For each other realization take one witness
and one zero as above.

* Sum over the bounded number of possible zero positions.
  Up to that start, the earlier integers and earlier shifts
  have at most $\mathcal B$ choices by Section 1. Bound the
  weights there by one.
* From the zero on, at an unprojected position on this side
  the current integer $U_i$ and the reference specify the
  residue shift $b$. Sum the choices of $j$ with their weights
  $\mu_i(j\mid b)$, of total at most one. On the opposite
  side and on $I$ the increment discrepancy is already fixed.
  Each step leaves at most $2^{\epsilon m+o(m)}$ choices for
  the next integer. We need no further integer at the last
  varying position.

Successive summation costs at most $\mathcal B$. Every possible
shift is covered, even if some descriptions are counted more
than once. Finally sum the omitted weights on $I$ over the
prescribed increment shifts. Their product sums to at most
one and the reference could depend on these shifts.

Take a distribution $\pi_I$ of such projections with
$\sum_{I\ni i}\pi_I=1/q_i$. Hölder under the measure $\mu$
on realized shifts now gives
$$
 \begin{aligned}
 \sum_v\prod_i F_i(v_i)
 &=\sum_v\mu(v)\prod_i\bar F_i(b)\\
 &\le\prod_I\left(\sum_v\mu(v)
            \prod_{i\in I}\bar F_i(b)^{q_i}\right)^{\pi_I}\\
 &\le\mathcal B\prod_i
       \left(\sum_b\bar F_i(b)^{q_i}\right)^{1/q_i}.
 \end{aligned}                                                     \tag{6}
$$
Here each $b$ in a product is the residue part of $v_i$.
The last step uses the weight bound on each fiber, then sums
freely over its projected residues.

### The two graph bounds

In the pair case $\bar F_i=P_{i,0}$. By the edge bound, (6)
and (5), up to $O_k(\epsilon)+o_m(1)$,
$$
                  \alpha\le\sum_i(m_{q_i}b_i-e_{q_i}d_i)            \tag{7}
$$
when each $q_i$ is ten or eleven.

In the four-point case take $q_i=6$ on each side and retain
the full horizontal shift $z_i=(a,l)$ in $\bar F_i(b)$, now
written $Q_i'((a,l),b)$. For a base residue $x$ and fixed
$a,b$, the residues $x,x+a,x+b,x+a+b$ determine all four
increments. At most one horizontal increment difference $l$
works and the vertical one is also unique. Thus
$$
 \sum_{a,l,b}Q_i'((a,l),b)^6
 \le\sum_{a,b}\left(\sum_l Q_i'((a,l),b)\right)^6
 \le\sum_{a,b}Q_{i,0}(a,b)^6 .                                     \tag{8}
$$
In particular, forgetting the vertical increment has not
forced us to forget the horizontal increment.

Assume the main list is also partitioned into twelve outer
bundles. Require that the full shift $z$ on any one bundle
specifies the full main shift up to $\mathcal B$ choices among
the pairs agreeing on $M$. By (6) and the geometric mean the
edge count for fixed $z$ is at most
$$
            \mathcal B\prod_i
               \left(\sum_b Q_i'(z_i,b)^6\right)^{1/12}.
$$
Sum by ordinary Hölder on the twelve bundles. In each twelfth
power sum the outer requirement permits projection at cost
$\mathcal B$, then (8) applies. At least $N^2/|M|$ ordered
pairs agree on $M$, by Cauchy-Schwarz with $|M|$ the product
alphabet size. Hence
$$
 \frac{N^2}{|M|}
 \le\mathcal B\prod_i\|Q_{i,0}\|_6^{1/2},\qquad
 \alpha\le\frac{\log|M|}{2m}
          +\frac14\sum_i(C s_i-R d_i)+O_k(\epsilon)+o_m(1).        \tag{9}
$$
Here both products or sums are over the main positions.
The conditional weights were used only inside each side.

## 3. Pair projections with ten successive groups

Take $6k$ consecutive ordinary observations of size $1/k$,
starting at zero. Put $\delta=k^{-1/2}$. For each sufficiently
large integer $k$ take $m\to\infty$, then $\epsilon\downarrow0$,
then let $k\to\infty$. The starts may be arbitrarily far out
as $\epsilon$ decreases. They are fixed before the first
limit, as required by (2). All counts use the same list and
family. We may take common subsequential limits of bounded
sizes and gains.

Write $G(w)$ for cumulative gain against cumulative width on
this list, interpolating linearly between cuts. At a cut
the gain equals $g$ at the next admissible start since gaps
have no gain. Also write $G_s(w+G(w))=G(w)$ for cumulative
gain against cumulative size. The slopes of $G,G_s$ lie in
$[0,\log 3-1]$ and $[0,1-p]$ respectively. The available
width is at least $6p>3$. We specify cuts and bundles before
rounding, then use whole positions to within $O(1/k)$ for
each size, width and gain. Only a bounded number of cuts and
quotas occur. These errors fit inside the slack $\delta$
in (2), with $k$ large and then $\epsilon$ sufficiently small.
An inequality obtained in the limit with strict slack also
holds for small errors along the subsequence used.

Put
$$
 w_0=1+\delta,\qquad D_0=G(w_0),\qquad T_0=w_0+D_0 .
$$
Split this prefix between $X$ of size $x=T_0-y$ and $Y$ of
size $y$. To $Y$ add ten successive groups of widths $u_i$.
Use the following equations, with $E_0=0$,
$$
 \begin{aligned}
 u_i&=0.99y+E_{i-1},& w_i&=w_{i-1}+u_i,\\
 D_i&=G(w_i),& E_i&=D_i-D_0\qquad(1\le i\le10),\\
 S&=\sum_{i=1}^9 E_i,& 10.8y+S&=0.9T_0.
 \end{aligned}
$$
For solving the equations extend $G$ constantly past the list.
The last left side is continuous and strictly increasing from
zero and reaches at least $0.9T_0$ by $y=T_0/12$. At the solution
the total added width is
$$
 W=9.9y+S=0.9x=0.825T_0+S/12 .
$$
Thus $w_{10}$ lies within the list since $T_0\le w_0/p$ and
$1+0.9/p<3$. All groups have widths bounded below uniformly.
Indeed $E_i\le(\log 3-1)\sum_{l\le i}u_l$ gives $S=O(y)$,
so $y$ stays bounded away from zero.

* On $X$ take one of ten equal bundles with probability $1/10$.
  Together with the whole opposite side it supplies size
  $x/10+y+W+E_{10}=1+D_{10}+\delta$.
* On $Y$ use 110 equally likely tests. Ten take all its initial
  part alone, giving $T_0$ with $X$ through level at most $D_0$.
  Divide that initial part into 100 equal pieces. Each added
  group occurs in ten tests, each with one piece, using every
  piece once. With $X$ these tests supply
  $x+y/100+u_i+E_i-E_{i-1}=1+D_i+\delta$ through level $D_i$.

The observed size gives (2) in every case. These sides cover
the entire prefix, so any such zero suffices for (6), and
equal main vectors also force a zero. The reciprocal
frequencies are ten on the initial part, including $X$,
and eleven on all added groups. Put
$$
 \begin{aligned}
 \Pi&=m_{10}+0.825m_{11},& \kappa&=m_{10}+e_{10}-\Pi,\\
 u&=e_{11}-9m_{11}/12,& v&=u+m_{11}/12 .
 \end{aligned}
$$
We have $0<\kappa<u<v$. In the limit (7) gives
$$
 \begin{aligned}
 \alpha
 &\le m_{10}-e_{10}D_0+m_{11}W-e_{11}E_{10}\\
 &=\Pi-\kappa D_0-\sum_{i=1}^{10}
       \left(e_{11}-(10-i)m_{11}/12\right)(D_i-D_{i-1})\\
 &\le\Pi-\kappa D_0-u(D_1-D_0)-v(D_{10}-D_1).
 \end{aligned}                                                    \tag{10}
$$
In particular, in the limit,
$$
 D_{10}\le D_*=(\Pi-a_*)/\kappa<0.034,\qquad
 w_{10}\ge1.825,\qquad w_1\le1+0.0825(1+D_0).
$$

## 4. Three matchings on that list

Define $a,D,L$ by
$$
              7a=1+D+\delta,\qquad D=G_s(12a),\qquad
              D+L=G_s(18a).
$$
The first cut exists uniquely since $12(1-p)<7$. It precedes
the end of the pair count. Indeed there, at size $w_{10}+D_{10}$,
the expression $7(w_{10}+D_{10})/12-D_{10}$ exceeds $1+\delta$
for small errors by Section 3. Thus $D\le D_{10}$ and the
size $18a$ fits on the list. Also $w_1+D_1<1.13<12a$ for
small errors. Hence $D_1\le D$.

For each matching choose a prefix with main size $12c$ and
matched ordinary size $b$ inside it, where
$$
 7c=1+D+t+\delta,\qquad D+t=G_s(12c+b),\qquad 12c+b\le18a .
$$
Use the following three choices.

1. Take $b=t=0$ and $c=a$. This will give $L<0.0045$ in the
   limit before using the other two choices.
2. Take $b=b_0=0.08$. A solution with $0\le t\le L$ exists by
   continuity at the endpoints $c=a$ and $c=a+L/7$, since
   $b_0+12L/7<6a$.
3. Take $b=6a-12L/7$, $t=L$ and $c=a+L/7$. This prefix ends
   exactly at $18a$.

In the prefix select the $b$ of matched positions by taking
the largest gains among positions through width $w_1$. All
positions have equal size. This is possible since
$b\le6a<0.89$ and even the initial group through $w_0$ has
size at least one. Denote the selected gain by $d_b$.
Also match all ordinary positions from the prefix end to
size $18a$, and a terminal residue at the next start of width
$L+11t/7+2\delta$. The total matching size is
$$
 b+18a-(12c+b)+L+11t/7+2\delta=6c+L-t+2\delta .
$$
We use the ordinary list only through size $18a$ in this
count. The terminal residue need not be a symbol of the list.

### Inner and outer projections

Use twelve bundles of size $c$, six per side. On each side
keep one consecutive block of size $0.06$ after width $w_1$
and before size $12a$ in one of its bundles. All positions
there are main and the available size exceeds $12/7-1.13$.
In count 3 also put in each bundle one consecutive block of
size $a/2$ from the final $6a$ by size. These positions are
main in count 3 and each bundle has room for both blocks
since $a/2\ge1/14>0.06$. Round the block cuts and quotas,
then fill each remaining space with arbitrary main positions.

For the inner projections observe one whole side and one
of the six bundles on the other, giving size $7c$ through
level at most $D+t$. Thus (2) supplies a zero. If the zero
is before the observed side's $0.06$ block, apply (2) again
on that block with the 1 omitted. Its size exceeds $D+t$
since $D<0.034$ in count 1 and $D+L<0.0385$ in counts 2
and 3. Thus a zero occurs after all matched positions inside
the prefix. This is the condition of (6) and also proves
the required bound for equal main vectors.

For the outer projections take one bundle and all matching
positions, giving size $7c+L-t+2\delta$ through level $D+L$.
This again supplies a zero by (2).

* In counts 1 and 2 a zero at or after the first matched
  position following the prefix suffices. If the first zero
  is earlier, use (2) with the 1 omitted on that matched
  suffix of ordinary positions. In count 1 it has size $6a$,
  exceeding $D+L\le D+(1-p)6a$. In count 2 it has size
  $6a-b_0-12t/7>0.75>D+L$.
* In count 3 a zero before the last $6a$ by size reaches the
  observed block of size $a/2$ there, by (2) with the 1
  omitted since $a/2>D+L$. From any observed zero in those
  last positions the remaining gain is at most $L$ up to
  rounding. Its increment discrepancy vanishes. By (3) the
  terminal width forces a zero at the terminal start, unless
  already supplied.

In each case the zero is now beyond all main positions.
Comparing to one reference with the same full projection,
backward completion through the last main increment costs
at most $\mathcal B$. This proves the outer requirement of (9).

### The matching inequality

Apply (4) to the selected positions and separately to the
rest of the ordinary matching list, retaining the quadratic
term only for the selected positions. The matched ordinary
gain is $d_b+L-t$ and the main gain is $D+t-d_b$. From (9)
in the limit,
$$
 \begin{aligned}
 \alpha
 &\le\frac{h(6c+L-t)-J(d_b+L-t)}2-\frac{P d_b^2}{b-d_b}
       +\frac{12cC-R(D+t-d_b)}4\\
 &=\sigma+\tau(D+t)-\chi(L-t)-\Delta d_b-\frac{P d_b^2}{b-d_b}.
 \end{aligned}                                                     \tag{11}
$$
Read the fraction as zero for $b=0$. For $b>0$ its denominator
is at least $pb$. All four parameters $\tau,\chi,\Delta,P$
are positive. Count 1 gives the promised estimate
$$
               L\le L_*=(\sigma+\tau D_*-a_*)/\chi<0.0045 .
$$
This conclusion uses only count 1 and (10). We can thus make
the other choices on the same subsequence. Freezing additional
counts at the terminal widths does not change the exponent.

In count 2 put $Z=D+t$. Its prefix ends at width
$(12+5Z)/7+b_0<1.825$ in the limit since $Z\le D+L<0.0385$.
Thus $D_1\le Z\le D_{10}$. Write
$$
 z=1.0825,\qquad H=\max(D_0,D_1/z),\qquad f=b_0/1.034,\qquad
 f_3=0.849 .
$$
The average gain per unit size of the selected positions
dominates that of either prefix ending at width $w_0$ or
$w_1$, since each contains at least the selected size. In
the limit $w_0+D_0=1+D_0$ and $w_1+D_1\le z(1+D_1)$.
Thus $d_{b_0}\ge fH$ since $D_1<0.034$. In count 3,
$b=6(1+D-2L)/7$ and $D\ge D_1$, giving $d_b\ge f_3 H$
since $6(1-2L)/7>f_3$.

## 5. Elimination

Combine counts 2 and 3 of (11) with respective weights
$\tau/(\tau+\chi)$ and $\chi/(\tau+\chi)$. This cancels $L$.
Enlarge the two quadratic denominators to $b_0$ and $0.9$.
Thus
$$
 \begin{aligned}
 \alpha&\le \sigma+\tau Z-c_1H-c_2H^2,\\
 c_1&=\Delta\frac{\tau f+\chi f_3}{\tau+\chi},\qquad
 c_2=P\frac{\tau f^2/b_0+\chi f_3^2/0.9}{\tau+\chi}.
 \end{aligned}                                                     \tag{12}
$$
For any $u\le q\le v$, use $D_1\le Z\le D_{10}$ in (10) to get
$$
 \begin{aligned}
 \alpha&\le\Pi-q Z+(q-u)D_1+(u-\kappa)D_0\\
       &\le\Pi-q Z+\big((q-u)z+u-\kappa\big)H .
 \end{aligned}
$$
Use $H^2\ge2rH-r^2$ with $r=0.03$ in (12). Weight (12) by $q$
and the last bound by $\tau$, choosing $q$ to cancel both
linear terms. Then
$$
 q=\frac{\tau((z-1)u+\kappa)}{\tau z-c_1-2c_2r},\qquad
 \alpha\le B_*=\frac{q(\sigma+c_2r^2)+\tau\Pi}{q+\tau}
              <0.905946825<a_* .                                  \tag{13}
$$
The denominator defining $q$ is positive and $u<q<v$.
This contradicts $\alpha\ge a_*$. The conclusion is
$\alpha<0.905947$, since (13) used that particular threshold
to bound $D_*$ and $L_*$.

## 6. Scalar checks

The following strict lower endpoints have upper endpoints
obtained by adding $10^{-10}$.

| Quantity | Lower endpoint | Quantity | Lower endpoint |
| --- | ---: | --- | ---: |
| $\Pi$ | $0.9088392376$ | $\kappa$ | $0.0858937553$ |
| $u$ | $0.0994977517$ | $v$ | $0.1407915790$ |
| $D_*$ | $0.0336722690$ | $L_*$ | $0.0044775278$ |
| $c_1$ | $0.0240704535$ | $c_2$ | $0.2760901771$ |
| $q$ of (13) | $0.1037937348$ | $B_*$ | $0.9059468249$ |

The [[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/_index|evidence]]
uses rational intervals. For $x>0$, $z=(x-1)/(x+1)$, enclose
$\ln x$ by $2\sum_{j=1,3,\ldots,239}z^j/j$ with error at most
$2|z|^{241}/(241(1-z^2))$ from the remaining geometric series.
Round outwards to multiples of $10^{-26}$, evaluate at both
endpoints of interval arguments and divide by the enclosure
for $\ln 2$ for binary logs. All further operations use rational
interval endpoints. This also checks the ordering, cut and
bundle comparisons.

## 7. Pairs, offsets and sparse corrections

Take $\max(\alpha,1/2)<s_0<s<a_*$. From the definition of
$\alpha$ choose an integer $K_0\ge1$ for which the upper exponent
is strictly below $s_0$. For all large $m$ there are at most
$2^{s_0m}$ pairs $(T^{K_0m}x,J_{K_0m}(x))$ on every interval of
$2^m$ consecutive integers. The $K_0m+1$ possible odd counts
fit inside the strict margin. Fix these constants.

### Multiplicities and multiplier minima

Choose a positive integer $B$ with $s_0/B<(s-s_0)/3$ and
put $K=(B+2)K_0$. On an interval $I$ of $2^m$ consecutive
integers under $T$, let $M(j,y)$ count starts with
$(J_N,T^Nx)=(j,y)$ at $N=Km$. Let
$\mu(x)=\min_{0\le i\le N}3^{J_i}2^{-i}$. Then
$$
          \sum_{j,y} M(j,y)^{s_0}+\sum_{x\in I}\mu(x)^{1-s_0}
          \le2^{(s_0+s_0/B)m+O(\log(m+2))}.                       \tag{14}
$$
Use the argument of
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_proof|L14043 (1) and (2)]]
with exponent $s_0$. The image bound on every scale $\ell\ge1$
is $C2^{s_0\ell}$, enlarging $C$ for small scales, and
$BK_0(m+2)\le N$ for large $m$.

Here are the details. Splitting a group can only increase the
sum of $s_0$ powers, and a pair at one date determines all
later pairs. At a new minimum of $L_r=3^{J_r}2^{-r}$ we have
$0\le T^r x-L_r x\le r/2$ by the increment identity. Group
first crossings of $L_r<2^{-m}$ by $r,J_r$. In each group
the diameter at the crossing is at most $1+N/2$. This gives
only polynomially many pairs and a contribution at most
$2^{s_0m+O(\log(m+2))}$.

On remaining paths let
$H_j=\min_{i\le jK_0(m+2)}(m+\log L_i)$ for $0\le j\le B$.
Some $j<B$ has $H_{j+1}\ge H_j-m/B$, since $H_0=m$ and
$H_B\ge0$. Choose a first minimizing date $r$ for $H_j$.
Put $\ell=\lceil H_j\rceil+1$ and $v=r+K_0\ell$. Group by
$j,r,J_r,J_v$ at polynomial cost, fixing $\ell,v$. At $r$
the diameter is at most $2^{\ell-1}+N/2$. Cover by $O(N+1)$
intervals of $2^\ell$ consecutive integers. This gives at most
$O((N+1)2^{s_0\ell})$ pairs at $v$. For each pair $W_v$ is
fixed and
$$
             0\le W_v-x\le N2^{m-\ell+1+m/B}
$$
since $m+\log L_i\ge H_{j+1}>\ell-2-m/B$ through $v$.
The multiplicity to power $s_0$ thus adds at most
$s_0(m-\ell+m/B)+O(\log(m+2))$ bits, as needed.

In one final pair order its starts from largest to smallest.
At rank $l>1$, $l-1\le W_N-x\le N/(2\mu(x))$. Summing the
resulting powers gives a bound
$O((1+N)^{1-s_0}M(j,y)^{s_0})$ for the second sum restricted
to that pair. This proves (14).

### Transfer within a class

Let $q$ be any odd integer, $r$ an integer and $y_0=r+qt$
with $t\in I$. Write $T_q$ for halving evens and taking
$(3y+q)/2$ on odds. Allow a common family of at most $2^{\eta m}$
integer schedules $(c_i)_{i<N}$, each with at most $\eta m$
nonzero entries of arbitrary magnitude. For each schedule take
$y_{i+1}=T_q(y_i)+c_i$, and let $J_i$ count odd departures on
that path.

Combine the translations of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_proof|L15322(a)]]
and L14043, “Sparse families”. Fix a schedule and the
nondecreasing list of $J_{i+1}$ at the nonzero corrections.
Set
$$
 B_i=\sum_{j<i}2^{j+1}3^{-J_{j+1}}c_j,\qquad
               qz\equiv r+B_N\pmod {2^N}.
$$
All these $B_i$ are fixed in the group. An integer $z$ exists
since the denominators and $q$ are odd. For all $i\le N$,
$$
       qT^i(t+z)-y_i=3^{J_i}2^{-i}(qz-r-B_i).                    \tag{15}
$$
Indeed the identity holds at zero. Before each step the right
side is even since $B_N-B_i$ is divisible at two by $2^{i+1}$.
Thus the two departures agree in parity. Applying the common
branch gives the next identity. In particular the minimum
multiplier $\mu(t,c)=\min_{i\le N}3^{J_i}2^{-i}$ is preserved.
For fixed final count the endpoint map in (15) is injective,
so pair multiplicities within the group are preserved as well.

With $l=\lfloor\eta m\rfloor$ there are at most
$\binom{N+l}l$ lists per schedule. Choose $\eta>0$ so small
that
$$
      \eta+(K+\eta)H_2(\eta/(K+\eta))<(s-s_0)/3 .
$$
Apply (14) on the translated interval in each group. Sum
by subadditivity for the first term. Writing $M(j,y)$ now
for the multiplicities of $(J_N,y_N)$ among all $(t,c)$,
we get uniformly in $r,q,I$ and the family for all large $m$
$$
          \sum_{j,y}M(j,y)^{s_0}+\sum_{t,c}\mu(t,c)^{1-s_0}
                       \le 2^{sm}.                               \tag{16}
$$
This bounds the number of distinct pairs. At $q=1$ it also
bounds the number of distinct endpoints for a common schedule
of total cost $\sum_i\log(1+|c_i|)\le\eta m$, even if only
positive paths are counted. Each nonzero entry costs at least
one. The gap between $s_0$ and $s$ matters. Taking power $s$
in the first sum would already give at least $(2^m|\mathcal F|)^s$
for the schedule family $\mathcal F$.

### Adaptive descent

For a fixed $0<u<1$ use (16) with the margin chosen so
that $s-s_0<(a_*-s_0)u$. Equivalently, choose $s$ this close
to $s_0$ before choosing $B,K,\eta$. Take $q=1$, $r=0$,
and positive integer paths starting at $2^{m-1}\le x<2^m$.
Suppose they stay at least $x^u$ through $Km$ and have total
cost at most $\lambda m$. Choose $0<\lambda<\min(u,\eta)$
small enough that
$$
             K H_2(\lambda/K)+6\lambda<\eta,\qquad \lambda<K/2 .
$$
There are at most $2^{\eta m}$ such schedules for large $m$.
The support costs at most $Km H_2(\lambda/K)$ bits. At each
nonzero entry encode the sign, the binary length in unary
with a terminator and the remaining digits. This costs at
most $6\log(1+|c_i|)$ bits, as in L13886. This union includes
every adaptive realization.

Each ratio of the actual step to its linear part differs
from one by at most $(1+2|c_i|)/x^u$. The sum of these bounds
is $O(m2^{\lambda m-u(m-1)})=o(1)$. Therefore
$y_i=(1+o(1))x3^{J_i}2^{-i}$ uniformly and
$\mu(x,c)\ge 2^{-(1-u)m}/2$ for large $m$. By (16) the number
of such starts is at most a constant times
$$
       2^{[s+(1-s_0)(1-u)]m}\le 2^{[1-(1-a_*)u]m}.
$$
For paths of length $\lceil2K\log x\rceil$ and total cost at
most $\lambda\log x$ the required prefix exists for $m\ge2$.
Summing over the shells gives the asserted bound through $V$.

## 8. Visits and high orbits

### Distinct states

Use (16) with zero corrections, $Q=|q|$ and an interval $I$
of $D\ge1$ consecutive integers. Put $m=\lceil\log D\rceil$.
On the progression $r+qI$ there are $O(D^s)$ pairs at $Km$
by padding, with small $D$ absorbed in the constant. On $I$
itself split into the at most $\min(D,Q)$ nonempty classes
modulo $Q$. For class lengths $D_r$ use the preceding estimate
at $K\lceil\log D_r\rceil\le Km$. A pair determines every
later pair. Concavity therefore gives at most
$$
             O\left(\sum_r D_r^s\right)
                 =O\left(\min(D,Q)^{1-s}D^s\right)                \tag{17}
$$
pairs on $I$ at $Km$, uniformly in $q,D$. In particular there
is a common exponent below $a_*$ for intervals for every
fixed $q$, with a threshold that may depend on $Q$. The
class estimate has no dependence on $Q$.

Any set on which all iterates of $T_q$ are injective therefore
meets $r+qI$ in $O(D^s)$ sites and $I$ in the bound (17).
This includes the union of all periodic sites. For a segment
of an orbit with distinct states, discard its last $Km$ states.
The other states still have distinct images at that date.
The discarded $O(\log(D+1))$ is absorbed in either bound.
This works on every finite prefix of an infinite simple path.

Let $m_*$ be the least positive start never reaching 1, if
there is one. Its states $x_i=T^i m_*$ are all at least $m_*$.
Use the distinct segment up to but excluding the first repeat,
or the infinite path if it has none. In each interval
$[2^j m_*,2^{j+1}m_*)$ there are $O((2^j m_*)^s)$ visits.
Summing the geometric series gives
$$
             \sum_i x_i^{-a_*}\ll m_*^{s-a_*},\qquad
             \sum_i x_i^{-1}\ll m_*^{s-1}.
$$
For each prefix of $n$ departures on this segment, including
one ending at the first repeat,
$$
   0\le\ln\frac{2^n x_n}{3^{J_n}m_*}
      =\sum_{i<n,\ x_i\ {\rm odd}}\ln(1+1/(3x_i))
      \le\sum_{i<n}1/(3x_i)\ll m_*^{s-1}.
$$

### Equal odd return classes

Use $q=1$ and odd starts $b>0$. Write $S$ for the map to
the next odd site. We adapt the summation of
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|L14035 (6) and (7)]].
Fix $\beta>0$ so small that $K\beta<a_*-s$.
For each $b$ take the first minimum of $2^{\beta i}T^i b$
over all $i\ge0$. It exists by positivity and occurs at an
odd site $z$ since a halving decreases the tilted value.
Write $l$ for its date and $j=J_l(b)$. Then $S^jb=z$.

First count all possible $z$ in $2^{m-1}<z\le2^m$.
Since $T^iz\ge2^{-\beta i}z$, the product of the correction
factors $1+1/(3T^iz)$ over odd departures through $Km$ is
at most $\exp(Km2^{\beta Km}/(3z))=1+o(1)$. Thus
$\mu(z)\ge 2^{-\beta Km}/2$ for large $m$. By (16) their
number is
$$
           O(2^{[s+(1-s_0)K\beta]m})=O(2^{(s+K\beta)m}).
$$

For fixed $z,l,j$ put $w_i=3^{j-J_i(b)}2^{i-l}$ for $i\le l$
and $w=w_0$. For $i<l$, strictness before the first minimum
gives $w_i\le z/T^i b<2^{-\beta(l-i)}$. Thus
$$
              z=wb+\tfrac13\sum_{i<l,\ T^ib\ {\rm odd}} w_i
                 =wb+O_\beta(1).
$$
The segment through $z$ has distinct sites since any repeat
would give an earlier occurrence of $z$. Its reciprocal sum
is uniformly bounded by (17) and dyadic summation. Hence
$z\ll wb$ by the product formula. There are $O_\beta(1/w)$
possible $b$ and their reciprocal squares sum to
$O_\beta(w/z^2)$. For $l>0$ we have
$l>j\log 3/(1-\beta)$, so summing in $l$ and including $l=0$
gives $O_\beta(z^{-2}2^{-\beta j\log 3/(1-\beta)})$.

Each group at fixed $z,j$ lies in one equal odd return class.
By subadditivity at $p_*=a_*/2=0.4529735$ the sum over
classes of their reciprocal-square masses to this power
is bounded by a constant times
$$
       \sum_z z^{-a_*}\sum_{j\ge0}2^{-p_*\beta j\log 3/(1-\beta)}
                    <\infty
$$
since $s+K\beta<a_*$. This includes classes entering cycles.

### Estimates using record cells

Now take $q$ odd and prime to three, and set $g_*=1-a_*=0.094053$.
We use
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|L15324 §§1 to 6]]
with the image bound of (16). Its proof uses the record cell
recursion of L15323, hence the residue estimate T1
(`ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex`), and
`walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

Here is the parameter substitution. Take the saving
$\sigma'=g_*<1-s$, a level $L_0$ beyond which (16) holds,
and
$$
 e=\min((1-s-\sigma')/2,1/8),\qquad
 \eta'=1-s-\sigma'-e,\qquad a'=\min(e/(2K),1/32).
$$
Both $e,\eta'$ are positive, $a'K<e$ and $0<a'<1/16$.
In Lemma 2.1 there let $2^L\ge Q$ and
$\ell=\max(L_0,\lceil\log\lceil 2^L/Q\rceil\rceil)$.
Each class of a length $2^L$ interval translates by (15)
with zero corrections to at most $2^\ell$ consecutive
integers under $T$. For the starts with
$R_i=2^i3^{-J_i}\le2^{e\ell}$ through $K\ell$ there are
at most $2^{s\ell}$ groups by final pair. Within each group
the initial integer differs from $R_{K\ell}$ times the
endpoint by $-\tfrac13\sum_{i<K\ell,\ x_i\ {\rm odd}}R_i$.
This leaves at most $1+K\ell2^{e\ell}/3$ integers. Thus
there are at most
$$
 Q(1+K\ell)2^{(s+e)\ell}\ll Q^{\sigma'}2^{(1-\sigma')L}
$$
passing starts since $2^\ell\ll2^L/Q$.

This is the only use of the image bound there. The record
cell estimates of Section 3 there apply at tilt $a'$.
In the short first-arrival case of Lemma 5.2 the other
bound is $O((Q/2^L)^{\sigma'+s})$ using
$e+\eta'=1-\sigma'-s$. Thus Sections 4 to 6 give clauses
(a) to (c) of L15324 with saving $g_*$ and the same threshold
form $m_y\ge cQ$. In all these bounds a height
$h\ge Q^{94053/364}$ satisfies
$(Q/h)^{g_*}\le h^{-0.093689}$. Keep also $m_y\ge cQ$ in
the arrival bound.

For $q=1$, the minimum of a positive component is the least
integer in the set of positive starts whose forward orbits
eventually meet each other. Each such minimum stays above
or at itself, and every start in a component of minimum at
least $M$ stays at least $M$. Finally all positive visitors
of any $x_i=T^i m_*$ miss 1, while $m_*$ itself visits $x_i$.
Thus $m_{x_i}=m_*$, including after repeats. This proves
the stated component and first-arrival consequences.
