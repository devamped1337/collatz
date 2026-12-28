---
name: theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_proof
desc: |
  Sum losses over dates, depths, and prices. Transfer two
  counts from binary prefixes to distinct odd sites by
  rational approximation to the rotation angle.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_proof

***

For [[theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/_index|L15713]]
we first estimate the probability of the actual inverse
word. Sections 3 through 6 treat scaled starts separately.
Use binary logs, $\theta=\log 3$, and $M_0=1$, $U_0=0$.

## 1. Inverse sums

At $y$ the legal words are precisely those for which
each move $y\mapsto(2^g y-1)/3$ is integral in
$\mathbb Z_3$. Indeed reduce $U_k\equiv y\bmod 3^k$
modulo three and iterate. At a positive odd integer
all the resulting parents are positive and odd.
For $T_0\ge1$ define
$$
 N_k(y,T_0)=\sum_{\text{legal}}\frac{M_k}{T_0+U_k},
 \qquad N_0(y,T_0)=1/T_0.
$$
All sums converge since even unrestricted $\sum M_k=3^k$.
Uniformly in $y$,
$$
                    N_k(y,1)\ll(k+1)^2.                    \tag{1}
$$
At fixed total $l\le10k$ the integers $2^l U_k$
lie in one residue modulo $3^k$. They are distinct.
Subtract the last term $3^{k-1}$ and take the binary
valuation to find the last gap, then divide and repeat,
using the total to get the first gap. Thus the offsets
start at least at $M_k/3$ with spacing at least $M_k$.
There are at most $2^l$ choices, giving $O(l+1)$ by
a harmonic sum. Larger totals cost at most
$3^k 2^k(3/4)^{10k}$ by the moment at $4/3$ of the
gap law $2^{-g}$.

At every unit root and every length, the legal words
satisfying $M_i<2^{-H_i/128}$ at each positive prefix
have total multiplier bounded below absolutely. In
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, §1 and §4]]
choose an odd positive representative of the root
modulo $3^k$. At all sufficiently large $k$ the strict
mass $\sum y/x_k$ is bounded below uniformly. Each
strict word has $x_i=(y-U_i)/M_i>2^{H_i/128}y$ and
$y/x_k\ll M_k$ there. For bounded lengths take
$3\le g\le8$ sending $2^g y$ to $4\bmod 9$ at each
step, possible since two generates the units there.
All these words have $U_k$ bounded absolutely by a
geometric sum.

Consequently $R_b(y)\gg R_a(y)$ for $b\ge a\ge1$
at units. For $b>a$, group the last gap at depth $a$
by its preceding word. The sibling multipliers sum to
at most three relative to that word. Some gap through
six leads to a unit, so retain this choice and extend
as above. This also covers nonunit parents at depth $a$.

Fix large even $r$, $s=r/2$, and integers
$10\log r\le B\le r$. Call $y$ high if $R_s(y)\ge2^{4B}$.
By (1) some legal word then has $U_s\ge2^{3B}$.
At every prefix of length $i<s$ the current root is
a unit. Two gaps through six give unit parents by
reduction modulo nine. Choose one differing from the
next true letter of this witness and complete to
$k\in[s,r]$ using the strict bound above. The families
are disjoint by first disagreement. Each has multiplier
sum $\gg M_i$ and offsets at most $U_i+C M_i$.
Since $M_i\le3U_i$ for $i>0$ and
$U_{i+1}-U_i\le M_i/2$, for $1\le T_0\le2^B$,
$$
 N_k(y,T_0)\gg\sum_{i<s}\frac{M_i}{T_0+U_i}
 \gg\log(1+U_s/T_0)\gg B.                                  \tag{2}
$$

## 2. Summing the error on a path

Let $1\le m\le r/8$ and $j\ge m$. For the actual
recent word $w_j$ put $G_j=H_m(w_j)$ and denote its
probability at $k,t$ by $q_{j,k,t}$. Concatenation gives
$$
 q_{j,k,t}=
 \frac{N_{k-m}(y_{j-m},T')}{N_k(y_j,2^t)},\qquad
 T'=\frac{2^t+U_m(w_j)}{M_m(w_j)}\in[1,2^{t+G_j}].
$$
The interval follows by iterating $T_0\mapsto
(2^g T_0+1)/3$. Put $F_{j,k}(t)=\log^+N_k(y_j,2^t)$,
with $\log^+0=0$. These functions decrease weakly
from at most $C\log r$ on $t\ge0$. Then
$$
 [y_j\text{ high}]\,(1-q_{j,k,t})
 \le F_{j,k}(t)-F_{j-m,k-m}(t+G_j).
$$
The right side is nonnegative by the exact ratio and
monotonicity. At high dates the first term is at least
one by (2), so the difference dominates
$\min(1,-\log q_{j,k,t})$ even for zero numerator.

Average over $0\le t<B$. Removing the shift in the
second term costs $O(G_j\log r/B)$. Sum over
$m\le j\le J$, $s\le k\le r$. After cancellation
only the last $m$ rows and columns can contribute
positively. Divide by $r-s+1$. Since
$\sum_j G_j\le m(2J+\log z)$ by $3x+1\le4x$ and
positivity of the endpoint, the averaged law $Q_y$
satisfies
$$
 \sum_{m\le j\le J}[y_j\text{ high}]\,(1-Q_{y_j}(w_j))
 \ll m\log r\left(1+\frac{J+\log z}{B}\right).              \tag{3}
$$

For $r\le d<2r$ choose $B,m$ as in (a). For large $r$
the conditions above hold and eligibility implies
$R_s\gg R_{\lfloor d/4\rfloor}\ge2^{r^\alpha/10}
\gg2^{4B}$. Every failure costs at least $r^{-\gamma}$
in (3). All depths in this range use the same rule,
so count the date only once. Summing over powers of
two from $R/2$ through $J$ proves (a) since
$\beta+\gamma<\alpha\le1$.

## 3. Transfer of leading bits

For (b) and (c) suppose $\|n\theta\|\gg n^{-a}$
with distance to the nearest integer. For (b) use
$a=4.12$ from
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
under the stated prime bound. For distinct consecutive
odd sites, the phases $\log v\bmod1$ advance by $\theta$
plus errors $\log(1+1/(3v))$ of total $O(\log N)$ by
distinctness. Their discrepancy on intervals is
$$
                     O(N^{-1/(a+1)}\log N).                 \tag{4}
$$
Indeed for $Q=\lfloor N^{a/(a+1)}\rfloor$ take a
reduced approximation $p/q$ with $q\le Q$ and
$|q\theta-p|\le1/Q$ by the pigeonhole principle.
Then $q\gg Q^{1/a}$. Split into blocks of $q$ sites.
Within each full block the phases lie within
$1/Q$ plus the block's total error of a shifted uniform
grid of size $q$. The incomplete block costs $q/N$.
Adding the grid and displacement errors gives
$O(1/q+q(1+\log N)/N)$ as required.

Thus a property of $u\in[1,2)$ failing on length $o(1)$
with $o(N^{1/(a+1)}/\log N)$ interval boundaries holds
for $u=2^{\{\log v\}}$ outside $o(N)$ targets, since
$du/(u\ln2)$ has bounded density.

For the probabilistic estimates below use
$C_l(x)=(T^l x,J_l(x))$, where $J_l$ counts odd
departures. We use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
in the form
$$
 \Pr\{C_l(x)\ne C_l(3^a x+I)+(0,a)\}
 \ll (1+a+\sqrt{\ln(2+|I|/(1+3^a))})/\sqrt l              \tag{5}
$$
for integer $a\ge0$, integer $I$, and positive starts
with $x$ uniform in its low $l$ bits. The identical case
is immediate. Failure depends only on those bits since
a lift by $2^l$ changes the two final sites by the same
amount when adjusted counts match. Thus a density bound
of two on those bits costs at most a factor two.

## 4. Visitor labels along binary prefixes

Let $u$ be uniform on $[1,2)$, $y_j=\lfloor2^ju\rfloor$,
and $\mathcal F_j$ reveal the first $j$ fractional bits.
Take $f$ indicating a visit to $z$, including the initial
site. It is invariant off $z$. On the range of (b),
$$
            \sum_j f(y_j)/j=(d_z+o(1))L\ln2                 \tag{6}
$$
in mean square after division by $L$. First work on
$[0,2)$ with $f(0)=0$. For $j\le k$ the variance of the
conditional mean of $f(y_k)$ given $y_j$ is
$O(\sqrt{(j+1)/(k+1)})+o(1)$ uniformly by
`thm_arcsine_leading_digits` in
`paper/parts/p02_two_starts/erased_digits.tex` applied
to $u/2$. Hence the covariance is at most
$O(((j+1)/(k+1))^{1/4})+o(1)$ in absolute value.
The weighted double sum is $O(L)+o(L^2)$ by summing
$j^{-3/4}$ through $k$. The means tend to $d_z$ and
$\sum_j1/j=(L+o(L))\ln2$. Restrict to $[1,2)$.

For $0\le i\le l/10$ the marks at $y_l,y_{l+i}$
agree except with probability $O((i+1)/\sqrt l)$.
Indeed condition on the appended $i$ bits $w$.
Then $T^i y_{l+i}=3^a y_l+T^i w$ with $a=J_i(w)$,
$T^i w\le3^i$ by $Tx+1\le3(x+1)/2$, extending
$T$ by $T(0)=0$. Use (5) with $\lfloor l/2\rfloor$
low bits. Pure halving keeps both sites above $z$
through the comparison, so on agreement first visit
dates differ by exactly $i$ if finite. Also in each
large octave the fraction visiting after $9l$ for
the first time, with finite visit date, is $o(1)$
by [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
Its Gaussian center is $(l+O_z(1))/(1-\theta/2)$,
the width is $O(\sqrt l)$, the periodic factor is
bounded, and the summed absolute error tends to zero.

## 5. Rare fractional hits

We count indices $j$ of (b) with
$$
 j\equiv a'\bmod 2A,\qquad y_j\equiv b\bmod 2M,\qquad
 \{2^j u\}<1/j
$$
and a visit by $11j$. Work in shells $2^l\le j<2^{l+1}$.
In each shell make successive blocks of length $l$,
allowing a shorter final block. For one starting at $s$
put $h=s-l$. Use three weights $D_s$ measurable at $h$,
namely one, $f(y_h)$, and the visit indicator by $10h$
at $y_h$. The latter two bound the desired mark above
and below except at comparison failures in §4. The
expected number of failed hits before imposing residues
is $o(1)$ since the comparison is determined at $j$,
the fractional test has independent probability $1/j$,
and $\sum_{l\ge\sqrt L}l2^{-l/2}=o(1)$.

Round $1/j$ down to $2l$ fractional bits. The total
chance of changing any hit is $o(1)$ by summing $2^{-2l}$.
At most one hit per block is possible since a hit forces
the next $l$ bits to zero and $b$ is odd. For the weighted
block count $Z_s$ the conditional mean at $h$ is
$$
 p_s=D_s\sum_{\substack{j\text{ in block}\\j\equiv a'\bmod 2A}}
 (1/(2M)+O(2^{-l}))(1/j+O(2^{-2l})).                       \tag{7}
$$
The residue estimate uses at least $l$ new bits. The
sum of the absolute rounding errors is $o(1)$.

To evaluate (7) even when $A>l$, partition each shell
also into intervals of length $L^3$ with a possible
short end. For each interval let $t$ be its start minus
$2L$. Compare $y_t$ to each $y_h$ used there. The total
expected weight of failures with weights $1/j$ is
$O(L^4 2^{-\sqrt L/2})$ by §4. Thus outside negligible
weight both visitor weights are bounded above by
$f(y_t)$ and below by the indicator of a visit at $y_t$
by $9t$, by time alignment. These long interval weights
both have total harmonic sum $(d_z+o(1))L\ln2$ in
probability by (6), the same comparison, and the
negligible late fraction. On a long interval replacing
the progression by its proportion $1/(2A)$ costs
$O(2^{-l})$ by monotonicity. Summing gives $O(L^{-2})$.
Consequently for either visitor weight, uniformly,
$$
             \sum_s p_s=(d_z+o(1))L(\ln2)/(4AM)
$$
in probability. With weight one replace $d_z$ by one.

Color by parity of $l$ and block number within the
shell modulo four. Within a color each earlier count
is known by the next conditioning time, since the count
uses at most $s+3l-1$ bits. For $|t|\le1$ the conditional
exponential moment of $t(Z_s-p_s)$ is at most
$\exp(t^2 p_s)$ by $0\le Z_s\le1$. Also $\sum p_s\ll
L/(AM)$ deterministically by (7) without the weights.
Iterating the compensated bound within each color gives
a tail $2\exp(-c_0\eta^2 L/(AM))$ at error $\eta L/(AM)$
for $0<\eta<1$ and an absolute $c_0>0$. Take
$\eta=L^{-\epsilon/4}$ and sum over colors, three
weights, and polynomially many choices of residues
and moduli. This proves the simultaneous count.

The final count test depends only on the prefix cells
and their fractional cutoffs, giving $O(2^{2^L})$
boundaries, at most a constant times $N^{1/6}$.
Apply (4) and discard $v\le4N^{1/6}$ by distinctness.
For $p=\lfloor\log v\rfloor$, choose $a'=p-2a\bmod 2A$.
Then $k=(p-j)/2$ is positive and $y_j=\lfloor v/4^k\rfloor$.
Conversely every pair in (b) gives such an index, since
taking the integer part preserves the leading position.
The prefixes are distinct. This proves (b).

## 6. Opposite marks at one height

Use the notation of (c). First take $u$ uniform on
$[1,2)$ and $y=\lfloor2^e u\rfloor$ for either $e$.
We claim
$$
 \frac1L\sum_{q=d}^{d+L-1}f(\lfloor3^q2^e u\rfloor)
                   \longrightarrow p\quad\text{in }L^2.       \tag{8}
$$
First take $u$ uniform on $[0,2)$, $t=u/2$,
$F_b(t)=f(\lfloor2^b t\rfloor)$ with $f(0)=0$.
For $b=e+1+\theta q\sim j$ use
`prop_two_marks_one_argument` in
`paper/parts/p02_two_starts/erased_digits.tex`.
Expanding half the squared difference gives
$$
 \mathbb E[(F_b-p)(F_{b+\theta i}-p)]
 =2p(1-p)(1-\Phi(i\sqrt{2(1-\theta/2)/b}))+o(1)
$$
uniformly for $0\le i\le C\sqrt j$ at fixed $C\ge1$,
with $\Phi$ the standard normal distribution function.
Thus a block average over $\lfloor C\sqrt j\rfloor$
counts has mean squared error $O(1/C)+o(1)$ by
integrability of the Gaussian tail. Split into such
blocks with $o(L)$ leftover terms. Use Jensen, then
let $C$ grow and restrict to $[1,2)$.

Put $l=\lfloor e/2\rfloor$. For each integer shift
$|a|\le H$ the records $C_l(3^q(y+a))$ and
$C_l(3^qy)$ agree except with probability
$O(\sqrt{(1+q+B)/j})$ by (5) since $3^q$ is odd.
Conditioning on the independent fractional part gives
the same estimate for comparison with
$\lfloor3^q2^e u\rfloor$. No exceptional site of $f$
is reached before the comparison ends, by halving.
Thus (8) holds with $f(3^qy)$ in place of the summand.
Average the shift failures over $-H\le a<0$ and the
counts. By Markov, outside probability $o(1)$, for all
but $o(L)$ counts the fraction of integers $s\in[y-H,y)$
with $C_l(3^qs)=C_l(3^qy)$ is $1-o(1)$.
Label these counts by $f(3^qy)$.

Each parity word specifies one $b\in[0,2^h)$ by
successively lifting one binary digit, which flips
the next parity by the odd slope numerator. For
$x=2^h s+b$ with $q$ ones,
$$
                   T^h x=3^q s+A,\qquad 0\le A\le2\cdot3^q .
$$
Indeed $T^i b/3^{J_i(b)}$ at each step is at most
half its preceding value plus $1/2$, starting below
$2^h$. The trit requirement fixes one class of $s$
modulo $D$. There are $H/D+O(1)$ such starts.

For $s$ uniform in this class in $[y-H,y)$, add a
uniform $i\in[0,D)$ independently. The resulting
distribution is uniform on the full interval to
total variation $O(D/H)$ by the two ends. At fixed
$i$ compare $3^qs+A$ to $3^q(s+i)$ by (5) for
$\lfloor B/2\rfloor$ steps. Their difference is at
most $3^q(D+2)$ in magnitude and the low bits have
density at most two since $3^qD$ is odd and
$H/D\gg 2^{B/2}$. Thus the record at time $l$ has
total variation error $O(\sqrt{(1+r+q)/B}+D/H)=o(1)$
against the full interval comparison. This bound is
deterministic and uniform in the word and residue,
with no union cost. The resulting common record is
$C_l(3^qy)+(0,q)$ at date $h+l$. Through that date
even pure halving leaves at least $(y-H)2^{-l}$,
so the asserted marks agree.

The conditions on $y$ have $O(2^{j+1})$ boundaries
for both choices of $e$ together. Use (4), discarding
also $v<N^{1/2}$ by distinctness. Now $k>0$, and
comparison of $x/2^h$ with $v/2^{u-e}\in[y,y+1)$,
using $u=\lfloor\log v\rfloor$ again, gives the log
bound in (c).

Suppose $0<p<1$. Fix any class modulo $P$. Its low
$d$ bits prescribe $d$ letters. Choose one retained
count of each label. Both extend the prescribed letters
to words of length $h$ since $d\le q<d+L\le h-d$.
In each full block of $D$ consecutive values of $s$
there is one candidate for each word after prescribing
the trits. Outside $o(H/D)$ blocks both candidates have
their labels. The corresponding interval of $x$ contains
an adjacent change along the class. Different blocks
give disjoint pairs.

For the upper bound two adjacent starts in a class
differ after $d$ steps by $3^iD$ where $i\le d$ is
the common count. The smaller site runs through an
odd-step progression of length comparable to
$2^{h-d}H/D$. Its low $\lfloor B/2\rfloor$ bits again
have density at most two. Equation (5) at that depth
bounds the fraction failing to agree by
$O(\sqrt{(1+i+r)/B})$. Agreement forces equal marks
since the comparisons stay above all exceptions.
This proves (c).
