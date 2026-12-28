---
name: theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_proof
desc: |
  Compare the fair and distance-weighted laws at two
  deadlines. Estimate the move frequency on short blocks.
  A power change of measure supplies a flow to the
  prescribed leaves under the inverse-square penalty.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_proof

***

Use the [[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_index|statement]].
Write $\mathcal F_t$ for the first $t$ low bits, $E$ for
expectation under $P$ and $m_t$ for the indicator that $D$
changes on step $t$. Put
$$
 A_j(s)=\sum_{t<j}(1+g_t)^{-s},\qquad A_j=A_j(2).
$$

## 1. Two laws on prefixes

For a prefix $w$ of length $t$, write $x=w+2^t y$ with
$0\le w<2^t$. The sites are
$$
 T^t(w+i)+3^{J_t(w+i)}y,\qquad i=0,1.
$$
This follows one step at a time. Equal counts give equal
slopes, so merger is prefix determined and persists. Each
row separately has independent fair parities by its odd
slope. The next two parities differ or agree as determined
by the prefix. Thus $m_t$ is predictable and $D$ is a
martingale with a fresh fair sign at each move.

Order by count and write the higher site as $3^{g_t}$ times
the lower plus $I_t$, taking either order at ties. The
intercept is integral and constant on the prefix. Put
$Z_t^2=|I_t|/(1+3^{g_t})$, $Z_t\ge0$. The lower site is
fresh Haar by its odd slope. Set
$$
 H_t=\lim_{j\to\infty}E(g_j\mid\mathcal F_t),\qquad L=H_0.
$$
By [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406 §1, (3),(4)]]
with integral intercept, the limit exists and
$$
 0\le H_t-g_t\ll 1+\sqrt{\ln(2+Z_t^2)},\qquad
 E(Z_{t+1}\mid\mathcal F_t)\le\alpha Z_t+{\bf1}_{S_t}
 \quad(0<\alpha<1).                                                  \tag{6}
$$
Indeed $Z,H,g$ all vanish after merger. The drift of $g$
is $\mathbf1_{\{g_t=0\}}m_t$, so $H_t$ is the starting gap
plus the expected number of future departures from ties.
This identifies it with the parameter in L14401. At a live
tie $I_t\ne0$ there are exactly $v_2(I_t)$ holds before a
departure, as matching parities multiply the difference by
an odd number divided by two. Thus $H_t\ge1$ on $S_t$.
By conditioning on one bit, $H_t$ is a martingale. This
defines the probability $Q$ on infinite words by
$dQ/dP|_{\mathcal F_t}=H_t/L$.

For $h\ge1$, [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives
$$
 P(S_{t+h}\mid\mathcal F_t)\ll
 \frac{{\bf1}_{S_t}(1+g_t+\sqrt{\ln(2+Z_t^2)})}{\sqrt h}.             \tag{7}
$$
Any full period of positive lifts suffices by prefix
determination. For live states with $g_t=O(\sqrt h)$ and
$\ln(2+|I_t|)=o(h)$, the fair part of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the uniform relative equivalent
$$
 P(S_{t+h}\mid\mathcal F_t)\sim\operatorname{erf}(H_t/\sqrt h).
                                                                         \tag{8}
$$
In particular $P(S_j)\sim2L/\sqrt{\pi j}$. Also
$$
 E Z_j\ll (1+j)^{-1/2},\quad
 E(H_j-g_j)\ll (1+j)^{-1/2},\quad
 E(g_j^2+H_j^2)\ll\sqrt{1+j}.                                           \tag{9}
$$
Iterate (6) for the first bound. For the second and its
square-moment analogue use $(H_j-g_j)^2\ll{\bf1}_{S_j}+Z_j$
and the same upper bound for $H_j-g_j$. Finally
$E g_j^2=\sum_{t<j}E m_t\le\sum_{t<j}P(S_t)$.
Deterministically $\ln(2+|I_j|)\ll1+j$ by the site formulas
at $y=0$, hence $H_j\ll1+j$.

**A terminal estimate.** Put $n=B-b$. Consider either
the root or a prefix $v$ at the depth $m$ in (5) in its
indicated gap range. Let $h_v$ be its $H$ value and $P_v$
the fair law given $v$. Then $1\le h_v=o(\sqrt B)$
uniformly by (6) and the deterministic intercept bound. For
fixed $0<u<1$,
$$
 P_v(S_n,\ g_n\le u\sqrt B)
   \le (C u^{2/3}+o(1))h_v/\sqrt B.                                    \tag{10}
$$
To see this extend by $\ell=\lfloor \delta B\rfloor$ steps
for fixed $0<\delta<1$. By (8) at $n,n+\ell$ from $v$,
the probability lost between the two deadlines is
$$
 \frac{2h_v}{\sqrt{\pi B}}
 \left(1-(1+\delta)^{-1/2}+o(1)\right).
$$
For the part still live at $n+\ell$ apply (7) at date $n$.
On the small-gap event the $g_n$ term contributes at most
$C u P_v(S_n)/\sqrt\delta$. The others contribute at most
$C\sqrt{P_v(S_n)}/\sqrt{\delta B}$ by Cauchy–Schwarz,
since $E_v Z_n=O(1)$ by (6) after $B-o(B)$ steps from
$Z(v)\le\exp(o(B))$. This last bound is $o(h_v/\sqrt B)$.
Take $\delta=u^{2/3}$ to obtain (10).

In particular, if $E_n\in\mathcal F_n$ and $Q(E_n)\to0$,
then
$$
               \sqrt n\,P(E_n\cap S_n)\longrightarrow0.               \tag{11}
$$
Use (10) at the root with $B=n,b=0$. On $g_n>u\sqrt n$
the scaled probability is at most $LQ(E_n)/u$. Take limits
first in $n$, then in $u$.

## 2. Energy on a finite tree

Write $W(v)$ for the product of retention probabilities on
the path to $v$, with root value one. A probability measure
$\sigma$ on the nonempty target $F$ gives a mass $\sigma(v)$
to the descendants of $v$. For parent $v^-$ put
$$
 I(\sigma)=1+\sum_{v\ne\mathrm{root}}
 (W(v)^{-1}-W(v^-)^{-1})\sigma(v)^2,\qquad I_*=\min_\sigma I(\sigma).
$$
Then
$$
                         1/I_*\le R\le 2/I_*.                          \tag{12}
$$
Indeed sum $\sigma(v)/W(v)$ over connected target leaves.
The mean is one. A pair of leaves with last common vertex
$w$ contributes the product of its masses divided by $W(w)$
to the second moment, giving $I(\sigma)$ by telescoping.
Cauchy–Schwarz proves the lower bound.

For the upper bound reset the product to one at each child.
Write $I_i,r_i,p_i$ for its minimum energy, connection
probability in the subtree, and incoming edge probability.
Discard empty branches. The parent minimum is
$$
           1+\left(\sum_i(I_i/p_i-1)^{-1}\right)^{-1}.
$$
This minimizes $1+\sum_i (I_i/p_i-1)x_i^2$ over masses
summing to one, with value one if a coefficient vanishes.
Inductively $I_i\le2/r_i$, true at a target leaf. Put
$a_i=p_i r_i$, $u_i=a_i/(2-a_i)$, using zero for missing
children. Then $R=1-(1-a_1)(1-a_2)$ and
$$
             R/(2-R)=(u_1+u_2)/(1+u_1u_2)\le u_1+u_2.
$$
Each nonempty branch contributes at least $u_i$ to the
reciprocal sum. This gives $I_*\le2/R$ as claimed.

At every depth $0\le j\le B$, Cauchy–Schwarz and the number
of prefixes in $S_{\min(j,B-b)}$ give
$$
               \sum_{|v|=j}\sigma(v)^2\gg_b a_j,\qquad
               a_j=2^{-j}\sqrt{1+j}.                                   \tag{13}
$$
For $j>B-b$ include all descendants at depth $j$.
The reverse inequality holds simultaneously for the uniform
law on any $F$ satisfying (1), with constant depending on
$b,c$. Its left side equals
$$
       2^{-j} E\big(P(F\mid\mathcal F_j)^2\big)/P(F)^2.
$$
For $j\le(B-b)/2$ the expectation is
$O_b(\sqrt{1+j}/B)$ by (7),(9). For later $j$ it is at most
$P(F)$, which suffices by (1).

For probabilities by depth, $a_{j+1}/a_j\le1/\sqrt2$, so
$$
 1+\sum_{j=1}^B a_j(W_j^{-1}-W_{j-1}^{-1})
  =\sum_{j=0}^{B-1}(a_j-a_{j+1})/W_j+a_B/W_B
  \asymp\sum_{j=0}^B a_j/W_j .
$$
This proves (2), including the upper bound for any target
(the empty case is immediate). For $S_B$, existence of a
retained live path to every depth gives an infinite one by
finite branching. Take the decreasing limit. At constant
$p=1/2+\epsilon$ the sum is
$\sum_{j\ge0}\sqrt{1+j}\,(1+2\epsilon)^{-j}$, of order
$\epsilon^{-3/2}$ by integral comparison for small positive
$\epsilon$ and divergent for $0<p\le1/2$.

## 3. Move counts on short intervals

For a large horizon $N$ let
$$
 r=\lceil(\ln N)^6\rceil,\quad K=\lceil(\ln N)^4\rceil,\quad
 t_0=\lceil(\ln N)^{12}\rceil .
$$
For any fixed $D>0$ the following properties hold together
outside fair probability $O_D(N^{-D})$. Call such words good.
At all dates through $N$ we have $Z_t\le N^{C_D}$. Every
block of $K$ steps beginning at $l\ge t_0$ with $g_l\ge r$
and ending by $N$ has move fraction within $1/\ln N$ of
$1/2$.

Here is a proof retaining the dependence on $r,K$. At date
$l$ a row with $j$ odd departures at $i_1<\cdots<i_j$ has
site $2^{-l}3^j$ times its initial site plus $U$, with
$$
          2^l U=\sum_{h=1}^j 2^{i_h}3^{j-h}.
$$
At fixed $j$ this integer determines the parity word by
successive binary valuations and removal of the lowest
term. The update $U\mapsto (3^e U+e)/2$ for the next
parity $e$ gives $EU=l/4$. We may require $Z_l$ and both
offsets to be at most $M=N^{C_D}$ for all dates by (9)
and Markov's inequality, choosing $C_D$ sufficiently large.
Also require $g_l\le l/8$ from $t_0$ onward, by binomial
tails in each row. The total exceptional probability so
far is $O_D(N^{-D})$.

Fix a block start $l$, the two counts and their order,
and write $d=g_l\ge r$. Impose the bounds at this date
only. For the higher row
$$
                 2^l U\equiv 2^l I_l\pmod{3^d}.
$$
Indeed its initial site is integral on a representative
of the prefix and its count is at least $d$. Thus the
joint probability of these restrictions and one given
$I_l$ is at most
$$
         2^{-l}(1+2^l M/3^d)\ll M3^{-d},
$$
since $3^d\le2^l$ and each parity word has mass $2^{-l}$.
The possible intercepts fit in $O(M^2)$ intervals of
$3^d$ consecutive integers by the bound on $Z_l$.

For a fixed past the lower site modulo $2^K$ is uniform.
The upper one is $3^d$ times this site plus $I_l$. Average
the conditional bad-block probability over a full interval
of $3^d$ consecutive intercepts. The two sites are then
within $O(2^K/3^d)$ in total variation of two independent
uniform residues. Under the latter law both parity words
are independent uniform words, so the average is at most
$$
            2\exp(-2K/(\ln N)^2)+O(2^K/3^d).
$$
Multiply by the bound on each intercept mass and sum over
the covering intervals. Even after summing over counts,
orders and dates, the polynomial factors are absorbed by
these errors. This proves the simultaneous assertion.

On a good word take any $t_0\le u\le v\le N$ with
$g_t\ge r$ for $u\le t<v$. By complete blocks and one
remainder,
$$
 \sum_{u\le t<v}\frac{m_t}{g_t^2}
   =\left(\tfrac12+O(1/\ln N)\right)(A_v-A_u)+O(K/r^2).                 \tag{14}
$$
On each block the weights $g_t^{-2}$ and $(1+g_t)^{-2}$
differ from the initial weight by relative $O(K/r)$ since
the gap changes by at most one per step. No restriction at
the end $v$ is needed.

## 4. Typical charges and deletions

We first show that $Q$-almost surely
$$
 \begin{aligned}
       g_j&=j^{1/2+o(1)},\\
       A_\infty(s)&<\infty\quad(s>2),\\
       A_j&\sim2\ln j,\qquad
       A_j(s)=j^{1-s/2+o(1)}\quad(0<s<2).
 \end{aligned}                                                          \tag{15}
$$
The upper gap bound follows by transferring fair binomial
tails from each row using $H_j\ll 1+j$. On the dyadic
interval $n\le j\le2n$, exclude any $Z_j>n^6$. By (9)
and the same transfer the resulting probabilities are
summable over dyadic $n$. Stop at the first gap at most
$n^{1/2-\epsilon}$ in the interval for fixed
$0<\epsilon<1/2$. On the stopping prefixes with
$Z_j\le n^6$ the density is $O(n^{1/2-\epsilon}+\sqrt{\ln n})$
by (6). Only prefixes alive at $n$ can contribute under
$Q$, so their total $Q$-mass is $O(n^{-\epsilon})$.
Summation over dyadic $n$ gives the lower gap bound. The
two cases $s\ne2$ follow by comparison with powers, using
the last half of the sum for the lower estimate when $s<2$.

In particular the gap eventually stays positive. On any
fixed prefix at date $l$ with $g_l=d>0$, let $\tau$ be the
next tie date. Under fair continuation the gap killed on
tying has constant expectation $d$. As $j\to\infty$ the
expected difference between $H_j$ and $g_j$ on these
surviving extensions tends to zero by (9), even after
conditioning on this fixed prefix. Thus the $Q$-probability
of never tying again given the prefix is $d/H_l$. Applying
this also at every later prefix shows that, conditionally
on no more ties, the density through $j$ relative to fair
continuation is
$$
                   \mathbf1_{\{\tau>j\}}g_j/d .
$$
These conditional laws suffice by countability and eventual
positivity. At a move the probabilities of $g\mapsto g\pm1$
are $(1\pm1/g)/2$. The conditional mean increment of $\ln g$
is
$$
 \tfrac12 m_t\sum_{\pm}(1\pm1/g_t)\ln(1\pm1/g_t)
      = m_t\big(1/(2g_t^2)+O(g_t^{-4})\big)
$$
with zero contribution from a transition of probability
zero. Its conditional variance is $O(m_t/g_t^2)$ by the
same expansion, with $g_t=1$ treated directly.

Set $C_j=\sum_{l\le t<j}m_t/g_t^2$. The martingale of
centered log increments is bounded when $C_\infty<\infty$
and is $o(C_j)$ when $C_j\to\infty$. Indeed stop at the
first $C_j\ge2^i$. At every finite horizon the stopped
second moment is $O(2^i+1)$ by summing conditional variances.
The probability of ever exceeding $2^{3i/4}$ in absolute
value before or at the stop is $O(2^{-i/2})$, by the same
bound stopped also at the crossing. Sum over $i$.
Since $\ln g_j\sim\tfrac12\ln j$ and $\sum_{t\ge l}g_t^{-4}$
is finite almost surely, this proves $C_j\sim\ln j$.

Use (14) on successive dyadic intervals ending at $N=2^i$,
allowing a partial last interval. The bad probabilities are
summable under $Q$ by the deterministic density bound and
the arbitrary choice of $D$. Eventually the gap throughout
each interval exceeds $r$. The absolute errors $O(K/r^2)$
are summable over $i$ and the relative errors tend to zero.
Hence $A_j$ diverges and $C_j\sim A_j/2$, proving (15).

Now transfer (15) to the live leaves at $n=B-b$ using
(11). One can allow the last $b$ extra charges, each at
most one. In (1) we can therefore retain at least half
of $F$ subject to $A_B(s)\le U$, where
$$
 U=
 \begin{cases}
 O_{b,c,s}(1)&s>2,\\
 (2+o(1))\ln B&s=2,\\
 B^{1-s/2+o(1)}&0<s<2.
 \end{cases}
$$
In the bounded case, failure of such a uniform cap would
give a subsequence of caps tending to infinity with failed
mass at least $c/(2\sqrt B)$, contradicting (11). In the
other cases take errors tending to zero sufficiently slowly.

At a prefix of length $j$,
$W(v)=2^{-j}\exp(-\lambda A_j(s))$. For the uniform law on
the retained set the upper estimate of §2 gives energy
$O_{b,c}(B^{3/2}e^{\lambda U})$. Conversely $p\le1/2$
on each edge gives the upper bound in (2) with all
probabilities $1/2$. This proves (3).

For sharpness take $b=0$ and retain only the live words
with charge at $\lfloor B/2\rfloor$ at least
$U_-=(2-o(1))\ln B$ when $s=2$, or
$U_-=B^{1-s/2-o(1)}$ when $s<2$. Again (11),(15) allow
errors tending to zero so slowly that the deleted fraction
tends to zero. On all later levels carrying mass, each
coefficient in the energy is at least
$2^{j-1}\exp(\lambda U_-)$. Summing (13) there gives
$I_*\gg B^{3/2}\exp(\lambda U_-)$, proving sharpness by
(12). Passing to any prescribed fixed fraction below one
can only decrease $R$, and still satisfies (1) with some
fixed positive $c$.

## 5. A change of measure and the upper bound

For the rest of the proof $s=2$. Take the parameters of
§3 for horizon $N$. For fixed $a\ge1$, from a prefix at
$u\ge t_0$ with $g_u\ge r$ multiply the fair transition
probability on step $t$ by
$$
                    1+a(g_{t+1}-g_t)/g_t .
$$
Stop multiplying after the first exit below $r$, including
the exit step. For $N$ large $r>a$. Each factor has
conditional mean one because the absolute gap, away from
zero, either holds or moves by a fair sign. Write
$Y_{uv}(a)$ for the product through date $v$. For $v$ up to
and including the exit,
$$
 \begin{aligned}
 Y_{uv}(a)&\le(g_v/g_u)^a,\\
 \ln Y_{uv}(a)
 &=a\ln(g_v/g_u)
   -\left(a(a-1)/2+O_a(1/r)\right)
      \sum_{u\le t<v}m_t/g_t^2 .
 \end{aligned}                                                          \tag{16}
$$
The first bound is the tangent inequality at one for the
power $a$. For the second subtract $a\ln(1+z)$ from
$\ln(1+az)$ at $z=(g_{t+1}-g_t)/g_t$ and sum. On good
words (14) and $q(q-1)/4=\lambda$ give
$$
 \begin{array}{ll}
 g_v^a e^{-\lambda(A_v-A_u)}\ll_{a,\lambda}g_u^aY_{uv}(a)
     &1<a<q,\\
 g_v^a e^{-\lambda(A_v-A_u)}\gg_{a,\lambda}g_u^aY_{uv}(a)
     &a>q .
 \end{array}                                                            \tag{17}
$$
The strict inequalities in $a$ absorb the relative errors
for large $N$ and the absolute error stays bounded.

Fix $1<a<q$. We claim
$$
              E(\mathbf1_{S_N}e^{-\lambda A_N})
                        \le N^{-a/2+o(1)}.                             \tag{18}
$$
Choose $z=\lceil\sqrt{N/(C\ln N)}\rceil$ for a large
constant with $\lambda C>a/2+1$. Paths never reaching $z$
cost at most $\exp(-\lambda N/(1+z)^2)$ in this expectation.
Exclude bad words with $D>a+2$. The first hit of $z$ is
after $t_0$ since $g_t\le t$. Trace the last segment at
gaps at least $r$ ending at the hit back to its start
$u\ge t_0$. Either $u=t_0$ or $g_{u-1}=r-1,\ g_u=r$.
In both cases $g_u\le t_0$.

Apply the first inequality of (17) at the hit. For each
possible start retain the condition on the starting prefix
and then drop all subsequent restrictions in the upper
bound. This is valid because the product stopped at the
hit, exit or horizon is nonnegative, with conditional mean
one at the start by finite stopping. Omitting charges after
the hit, the total from good words hitting $z$ is at most
$$
 C_{a,\lambda}(t_0/z)^a
 E\left(1+\sum_{u=1}^N\mathbf1_{\{g_{u-1}=r-1\}}e^{-\lambda A_u}\right).
$$
The sum is at most $r^2/\lambda$ on each word, since on
the indicated step the decrease of $e^{-\lambda A}$ is
$(e^{\lambda/r^2}-1)e^{-\lambda A_u}$. This proves (18).

At each depth $\lceil B/2\rceil\le j\le B-b$, the sum
of $W(v)$ over live vertices is the left side of (18)
at $N=j$. Each energy coefficient there is at least
$1/(2W(v))$. By Cauchy–Schwarz the level contributes at
least $B^{a/2-o(1)}$ to the energy of any unit flow to
$F\subset S_{B-b}$. There are order $B$ such levels.
Use (12) and let $a\uparrow q$ to obtain the upper bound
in (4).

## 6. Reaching the intermediate depth

For the lower bound suppose (5) holds. For the full tree
this follows already from the lower bound of L14135 at
each indicated prefix, since $g_m=o(\sqrt B)$. Now take
$N=B$, fix $a>q$ and set $k=\lfloor\exp\sqrt{\ln B}\rfloor$.
We have $t_0<k<m$ eventually. Through $k$ use $Q$ conditioned
on
$$
            k^{0.4}\le g_k\le k^{0.6},\qquad A_k\le3\ln k .
$$
By (15) the conditioning probability tends to one. From
$k$ to $m$ use (16), with fair steps after an exit. Use
fair steps from $m$ to $B$. Call the resulting law $P'$.
Its density relative to $P$ is $O(k B^a)$, by the bound on
$H_k$ and the first part of (16) at the stop. Hence bad
words in §3 cost $O(B^{-10})$ under $P'$ if $D>a+12$.

We show that with $P'$-probability tending to one the
following prefix conditions $G$ hold. There is no exit
through $m$, the largest gap from $k$ to $m$ is at most
$\sqrt m\ln B$, the gap at $m$ is at least $\sqrt m/\ln B$,
and $Z_m\le B^{C_D}$. The last follows from goodness.
For the others, until exit, at a move from $g$ the tilted
means of the reciprocal and the square of the next gap are
$$
               \frac{g-a/g}{g^2-1}\le1/g,\qquad g^2+2a+1.
$$
Thus exit costs $O(r/k^{0.4})$ by stopping the reciprocal.
Stopping also at the first crossing of the upper cutoff
gives probability $O_a((k^{1.2}+m)/(m\ln^2 B))$ of crossing
before exit by the square drift.

Let $z_0=\lceil\sqrt{m/\ln B}\rceil$. Stop at its first
hit, exit or $m$. The expected number of moves from $k$
to the stop is at most $z_0^2/(2a+1)$ by summing the square
drift, since the starting gap is below $z_0$. A good path
without either hit or exit takes at least $m/3$ moves by
the block counts in §3. Markov's inequality makes its
probability $o(1)$. After hitting $z_0$ before exit the
reciprocal bound gives probability $O(1/\sqrt{\ln B})$
of a fall to or below $\sqrt m/\ln B$ by $m$. This proves
$P'(G)\to1$.

## 7. Paying for the prescribed suffix

For fixed $\epsilon>0$ put
$$
 D_* = E_{P'}(\mathbf1_G g_m/\sqrt B)\gg(\ln B)^{-3}.
$$
By (5), $P'(G\cap F)\ge cD_*$. We show that
$$
 P'(G,\ F,\ \text{good},\ A_B-A_m\le\epsilon\ln B)\gg D_* .             \tag{19}
$$
The suffix is fair given the prefix. On each $v$ in $G$
put $d=g_m$. By (6) and the bound on $Z_m$,
$H_m=d+O_D(\sqrt{\ln B})\sim d$ uniformly. Write $n=B-b$.

First, by (10), paths on $G\cap S_n$ with
$g_n\le u\sqrt B$ cost at most $(C' u^{2/3}+o(1))D_*$
for fixed $0<u<1$. Choose $u$ small enough to lose less
than $cD_*/3$ for large $B$. Exclude bad words as well,
at cost $o(D_*)$.

Next, stop a fair suffix on the first fall below $r$
by $n$. If the stop occurs and $Z$ there is at most
$B^{C_D}$, conditional expectation of $g_n$ at the stop
is at most $H$ there, hence $O_D(r+\sqrt{\ln B})$ by
(6). The probability of this stop and $g_n>u\sqrt B$ is
$O_D((r+\sqrt{\ln B})/(u\sqrt B))=o(D_*)$. This bounds
the remaining paths with such a fall without conditioning
the future on goodness.

For the rest, on each suffix use a temporary change of
measure from $m$ stopped at the earlier $\tau$ of that
fall and $n$. Use (16) at $a=1$, so the density is exactly
$g_\tau/d$. Under this law, with expectation $\widehat E$,
the log drift of §4 is at least a fixed positive constant
times $m_t/g_t^2$ before the stop. The square drift is
$3m_t$. Consequently
$$
 \widehat E\sum_{m\le t<\tau}m_t/g_t^2
     \ll\widehat E\ln(g_\tau/d)
     \le\tfrac12\ln(1+3B/d^2)\ll\ln\ln B .
$$
The middle inequality is Jensen's inequality with
$\widehat E g_\tau^2\le d^2+3B$. On good paths without a
fall, (14) shows that $A_B-A_m>\epsilon\ln B$ requires the
sum to be at least $\epsilon\ln B/4$ for large $B$, allowing
the last $b$ terms. The temporary probability is therefore
$O_\epsilon(\ln\ln B/\ln B)$. Returning to fair bits on
$g_n>u\sqrt B$ and no fall multiplies this bound by at
most $d/(u\sqrt B)$. Integrating over $G$ gives $o(D_*)$.
This proves (19).

Normalize $P'$ restricted to the event of (19) to get
a flow $\sigma$ to $F$. For every prefix $v$ of depth $j$
carrying positive mass we have
$$
                     \sigma(v)/W(v)
                  \le B^{a/2+\lambda\epsilon+o(1)}.                      \tag{20}
$$
Indeed normalization costs at most a power of $\ln B$.
Bound the unnormalized mass by $P'(v)$ and multiply its
density relative to $2^{-j}$ by $e^{\lambda A_j}$. Through
$k$ the density is $O(k)$ and $A_j\le3\ln k$ on the support.
From $k$ through $m$ the density is at most
$O(k)Y_{kj}(a)$. The second inequality of (17) gives
$$
 Y_{kj}(a)e^{\lambda(A_j-A_k)}\ll_{a,\lambda}(g_j/g_k)^a
                   \le(\sqrt m\ln B)^a .
$$
This use of goodness needs just one successful extension
of $v$, since both sides depend only on the prefix.
After $m$ the density stays fixed and the extra factor is
at most $B^{\lambda\epsilon}$ by (19). Since $k=B^{o(1)}$
this gives (20). Multiply by $\sigma(v)$ and sum over
each depth to get $I(\sigma)\le B^{1+a/2+\lambda\epsilon+o(1)}$.
Apply (12), then let $a\downarrow q$ and $\epsilon\downarrow0$.
This proves (4). The difference of the two exponents is
$3/2+2\lambda-(1+q/2)=(q-1)^2/2$.

## 8. Integer labels

Choose $b$ so $2^b$ is above every defect of $f(Tx)=f(x)$.
Both rows from the given interval stay at least $2^{B-t}$
at date $t$. Thus disagreements are in $S_{B-b}$ and the
initial labels can be read after any $l\le B-b$ steps.

Take $l=0$ or $l=m$ and a prefix $v=w$ as in (10).
Put $j$ equal to the smaller count at date $l$. As $x$
ranges in the interval of the statement with that prefix,
the lower-count site runs through a single class modulo
$3^j$, with $2^{B-l}$ terms, starting at
$$
                 X+O(\exp(O(1+l))),\qquad X=3^j2^{B-l}.
$$
Indeed it is $T^l(w+i)+3^j y$ for one $i=0,1$ and
$2^{B-l}\le y<2^{B+1-l}$. The other site is $3^{g_l}$
times this site plus $I_l$. We have $\log_2 X=B+O(l)$,
$j\le l=o(B)$, $g_l=o(\sqrt B)$ and
$\ln(2+|I_l|)=O(1+l)=o(B)$. The pair is distinct as
affine maps because $v$ is live.

Use the label part of L14401 in this class under the
finite-place rational Subspace Theorem. Take the finite
set there to contain all defects. The Boolean value is
determined by the first defect visited or by the eventual
meeting component if there is no visit. Thus the product
law gives unequal values with probability $2p(1-p)+o(1)$
conditional on permanent disagreement, and other unequal
values have probability little-oh of the permanent
disagreement probability. At either initial endpoint
$X$ or $2X$ the latter probability is asymptotic to
$$
                  2H_l\sqrt{\gamma/(\pi B)},\qquad
                  \gamma=1-(\log_2 3)/2,
$$
by the error-function estimate since $H_l=o(\sqrt B)$.
The errors are uniform by the parameter bounds just
checked. Rounding, the offset of the endpoints and
nonpositive second sites affect a proportion at most
$2^{-B+o(B)}$. Subtracting the counts for the two initial
segments, of sizes in ratio tending to two, gives
$$
         P(F\mid v)\sim4p(1-p)H_l\sqrt{\gamma/(\pi B)} .
$$
At the root this gives (1). At depth $m$ use $H_m\ge g_m$
to get (5). Finally the indicator of reaching one is an
invariant since $1$ returns to itself. A miss makes it
nonconstant, so
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559(a)]]
gives existence of its natural mean strictly between zero
and one. This proves (d).
