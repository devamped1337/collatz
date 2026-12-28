---
name: theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_proof
desc: |
  Select a prefix giving the second parent a small count lead.
  Compare three marks only after controlling both reversal
  and the surviving width. Count disjoint intervals forced
  by odd predecessors.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_proof

***

For [[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_index|L16047]]
take $n$ uniform on the integers in $[2^B,2^{B+1})$.
Write $T(2u)=u$, $T(2u+1)=3u+2$ and let $J_t$ count
odd departures before $t$. The binary mark $f$ satisfies
$f(Tx)=f(x)$ above a fixed cutoff. Write $D$ for
$f(n)\ne f(n+1)$ and $F_d$ for the number of adjacent
changes on the closed grid of integers from $2^d n$ to
$2^d(n+1)$. Throughout §§1–4 assume the finite-place rational
Subspace Theorem at infinity, two and three, as in L14401,
and positive natural variance $V$ of $f$.

## 1. Applying a pair formula after a prefix

For a row $y=3^j n+c$ with nonnegative integers $j,c$, put
$$
 C_y(t)=j+J_t(y),\qquad T^t y=2^{-t}3^{C_y(t)}n+E_y(t).
$$
The initial offset is $c$. A parity bit $e$ updates it to
$(3^e E_y+e)/2$. These data depend only on the low $t$ bits
of $n$. The odd slope $3^{C_y(t)}$ in the unread quotient
gives each row fresh fair parities through date $B$ even
given the entire common prefix at $t$. The streams need
not be independent of each other. All rows stay above the
defects through $u=\lfloor B/2\rfloor$ for large $B$ since
each step at least halves the lower bound on their sites.

At any prefix of length $m$, order a pair by increasing
adjusted count, breaking ties arbitrarily. Write the two
current sites as $x,3^g x+I$, with gap $g\ge0$. The slopes
cancel, so $I$ is integral and
$H=|I|/(1+3^g)\le E_1+E_2$ for their original offsets at
this date. Merge when $g=I=0$, a permanent relation.
Let $L$ be the limit of the expected absolute gap under
continuation on common fair bits and $p_t$ the probability
of remaining unmerged after $t$ further dates. The fair
estimates of L14401 §1 and L14135 give
$$
 0\le L-g\ll\sqrt{\ln(2+H)},\qquad
 p_t\ll\frac{1+g+\sqrt{\ln(2+H)}}{\sqrt t}\quad(t\ge1).
 \tag{1}
$$
Indeed the lower row runs over a complete low-bit period
when its unread quotient does. Both expressions $L,p_t$
are zero after merger. The signed gap is a martingale, so
its absolute value is a submartingale with means at most $L$.

In the integer experiment suppose $m=o(B)$, both adjusted
counts and $\ln(2+E_1+E_2)$ are $o(B)$, and $g=o(\sqrt B)$.
Then uniformly,
$$
 \sqrt B\,\Pr(f(y_1)\ne f(y_2)\mid\text{prefix})
      =(b_f+o(1))L,\qquad
 b_f=4V\sqrt{(1-(\log_2 3)/2)/\pi}.
 \tag{2}
$$
Indeed the lower site with adjusted count $a$ is uniform
in one class modulo $3^a$ on a translate of the octave
of binary height $B-m+a\log_2 3$. Removing the translation
in this class changes probability by at most $2^{-B+o(B)}$
since the offset is at most $2^{o(B)}$. Now apply the
mark formula in L14401 on two initial intervals and subtract.
The class exponent and $\ln(2+|I|)$ are $o(B)$, so (1) gives
$L=o(\sqrt B)$ and the error function can be linearized.
The squared mark difference there is the inequality
indicator here. For distinct states $L\ge1$ by L14401 §1.
Merged states give exact zero. Applied to the parents,
(2) gives $\Pr(D)\asymp_f B^{-1/2}$.

For $m=o(B)$ without the small gap restriction, the left
side of (2) is at most $O(1+g+\sqrt{E_1}+\sqrt{E_2})$ by
(1) through date $u$. The estimates on fair bits in (1)
and this upper bound require no arithmetic input.

## 2. Selecting a favorable prefix

Let $P_k$ mean $n\equiv-1\bmod 2^k$. Fix one extra row
$z=3^h n+c$. We will prove the estimate
$$
 \Pr(D,\ f(z)\ne f(n)\mid P_k)\gg_f 1/\sqrt B
 \tag{3}
$$
uniformly for $h\to\infty$, $h=o(\sqrt B)$,
$0\le c\le 2\cdot3^h$ and $1\le k\le h/C$, with $C$
a sufficiently large absolute integer. In particular $k$
may stay fixed.

On $P_k$, after $k$ steps the parent sites are
$3^k w-1,w$ with counts $k,0$, where $w=(n+1)/2^k$.
Thus
$$
             \Pr(D\mid P_k)\ll k/\sqrt B                 \tag{4}
$$
by (1) with $I=-1$. By the same bound the parents merge
within $C_0 k^2$ further dates with probability at least
$9/10$ for a large absolute integer $C_0$. Before merger
they must visit $(g,I)=(1,1)$. Indeed a live tie cannot
merge in one step with the same parity on both rows, and
closing a gap requires gap one, lower site odd, higher
site even, and higher site exactly three times the lower
plus one.

Stop at the first such visit within that time, discarding
failures. Keep only prefixes on which each centered count
increment since date $k$ has absolute value at most $h/8$
through the stop. The loss is $O(C_0k^2/h^2)$ by the
martingale maximal inequality for the three marginal fair
walks, at most $1/10$ on fixing $C\ge12$ large enough.
The extra row now leads both parents by between $h/2$
and $2h$. Require also the original offsets through the stop
from date $k$ to be at most $\exp(C_1 h)$ for an absolute
$C_1$. This costs $o(1)$. The offsets are at most $\exp(O(h))$
at date $k$, and at each further date
$$
 \mathbb E(\sqrt{E_y(t+1)}\mid\text{prefix at }t)
 \le\alpha\sqrt{E_y(t)}+1,\qquad
 \alpha=(1+\sqrt3)/(2\sqrt2)<1 .                         \tag{5}
$$
Iterate and use a union bound over $O(h^2)$ dates with
$C_1$ large enough.

If $n+1$ has the higher count, retain this prefix.
Otherwise prescribe six parities of the lower parent,
keeping the same parent at the tie. The transitions from
direct iteration are
$$
 (1,1)\xrightarrow{0}(2,2)\xrightarrow{1}(2,-1)
 \xrightarrow{1}(1,-2)\xrightarrow{0}(1,-1)
 \xrightarrow{1}(0,-1)\xrightarrow{1}(1,2).
$$
The last step reverses order. The former lower site $x$
is odd with partner $x-1$ even. The new odd-branch image
is $3(x-1)/2+2$. The extension costs a factor $2^{-6}$
by the odd slope.

All tests use only bits through their stopping dates.
We have disjoint prefixes of total probability bounded
below given $P_k$. On each, $n+1$ leads by one with
parent intercept one or two. The extra row leads both by
at least $h/3$, the whole width is $O(h)$ and the offsets
are $\exp(O(h))$ or smaller. All subsequent estimates
are uniform over these prefixes.

## 3. Comparing marks on the surviving prefixes

Measure time now from the selected prefix, with counts
and offsets still taken from the original start. Let $S_t$
denote the parents still unmerged, $W_t$ the range of
the three counts, and $R_t$ the sum of the three square
roots of the offsets. Put
$$
       v=\left\lfloor h^2/(K\ln h)\right\rfloor,\qquad s=h^2
$$
for a large absolute $K$. Total exposed length through
$s$ is $O(h^2)=o(B)$. By (1), $\Pr(S_t)\ll(1+t)^{-1/2}$
for $t\le s$. For $t=v,s$,
$$
                 \mathbb E[\mathbf1_{S_t}R_t]\ll t^{-1/2}.
                 \tag{6}
$$
Indeed $\mathbb E R_{\lfloor t/2\rfloor}=O(1)$ by (5)
since $t/h\to\infty$. Applying (5) on the remaining
dates after enlarging $S_t$ to $S_{\lfloor t/2\rfloor}$
gives (6).

Write $A_t,B_t,Z_t$ for the counts of $n,n+1,z$.
We first bound how much either parent can overtake $z$
while both parents survive.
$$
 \mathbb E[\mathbf1_{S_s}(\max(A_s,B_s)-Z_s)_+]=o(1).
 \tag{7}
$$
By the initial lead and marginal binomial tails, the
extra row is still at least level with each parent at $v$
outside probability $O(h^{-10})$ on choosing $K$ large.
The exceptional contribution is $O(h^{-10}(h+s))$ by
unit count increments. For any remaining prefix at $v$,
let $g$ be the gap of $z$ over one parent. The expected
positive part of the reversed gap at $s$ is at most
$(L-g)/2$ by the martingale mean and the absolute gap
bound. This costs $O(1+R_v)$ by (1). Restrict to $S_v$,
sum over parents and use (6). This proves (7).

At the later date we have
$$
 \mathbb E[\mathbf1_{S_s}W_s^2]\ll h,\qquad
 \mathbb E[\mathbf1_{S_s}W_s]\ll1 .                       \tag{8}
$$
For each row stop the centered count increment at parent
merger or $s$. Its second moment is at most
$\sum_{t<s}\Pr(S_t)\ll h$ by orthogonality of martingale
increments. On $S_s$ the width is bounded by its initial
value plus twice the sum of the absolute increments so
stopped. Its initial square contributes $O(h^2)\Pr(S_s)$.
This proves the first estimate, and Cauchy–Schwarz gives
the second. The two cuts serve different purposes.
The earlier cut makes reversal unlikely and the later
one keeps the surviving first moment bounded.

For each pair $i,j$ of rows let $g_{ij}$ be its gap at $s$.
Then, conditional throughout on our selected prefix,
$$
 \sqrt B\,\Pr(S_s,\ f(i)\ne f(j))
             =b_f\mathbb E[\mathbf1_{S_s}g_{ij}]+o(1).
             \tag{9}
$$
On $W_s\le Mh$ for fixed $M$ apply (2) at date $s$
relative to the restart. Counts and log offsets are
$O(h^2)$ even by the deterministic recurrences, and
$Mh=o(\sqrt B)$. Replacing $L$ by $g_{ij}$ on $S_s$
costs $O(1/h)$ in expectation by (1) and (6). Thus
the relative error contributes $o(1)$ by (8).
On $W_s>Mh$ bound the two sides on that event separately
using the upper bound after (2), (6) and
$\mathbb E[\mathbf1_{S_s}W_s^2]/(Mh)\ll1/M$.
Let $M$ tend to infinity after $B$.

For binary marks
$$
 2\mathbf1_{\{D,\ f(z)\ne f(n)\}}
 =\mathbf1_D+\mathbf1_{\{f(z)\ne f(n)\}}
              -\mathbf1_{\{f(z)\ne f(n+1)\}} .
$$
Multiply by $\mathbf1_{S_s}$ without changing the left
side, as merger by this date prevents $D$. On the right
apply (9) three times. The signed difference $B_s-A_s$
has mean one and vanishes off $S_s$. Moreover
$$
 \left||Z_s-A_s|-|Z_s-B_s|-(B_s-A_s)\right|
 \le 2(\max(A_s,B_s)-Z_s)_+ .
$$
By (7) the difference of the two gaps to $z$ integrates
to $1+o(1)$ on $S_s$, and the absolute parent gap
integrates to at least one. Thus the probability of the
joint event times $\sqrt B$ is at least $b_f-o(1)$
on each selected prefix. Their total conditional mass
proves (3).

## 4. Disjoint intervals and the conditional mean

Let $d\to\infty$, $d=o(\sqrt B)$, $t=\lfloor d/2\rfloor$,
$\ell=d-t$ and $1\le k\le d/(2C)$. Define
$$
                 M=\left(2\left\lfloor t/(6k)\right\rfloor\right)^k.
$$
There are at least $M$ distinct offsets $0\le i<2^t$ with
$$
             J_t(i)=k,\qquad T^t i=3^k-2^k.              \tag{10}
$$
Indeed the target $y=3^k-2^k$ is a positive unit modulo
three. Choose $1\le r\le 6\lfloor t/(6k)\rfloor$ with
$2^r y$ congruent to four or seven modulo nine and replace
$y$ by $(2^r y-1)/3$. There are two choices every six
steps since two generates the units modulo nine. The new
value is positive, odd and prime to three. An odd step
followed by $r-1$ even steps recovers the old value.

Repeat $k$ times, then double to fill the unused steps.
Forward odd positions distinguish the choices. The target
is less than $3^k$ and at least $2^{-t}3^k i$, proving
the range in (10). On $P_k$ these offsets satisfy
$$
 T^t(2^t n+i)=3^k n+3^k-2^k=2^k T^k n,
$$
so the marked value is $f(n)$.

In the depth $d$ grid take the disjoint offset intervals
$$
            2^\ell i\le j\le 2^\ell i+2^\ell-1
$$
for these $M$ choices. The left endpoint keeps the value
$f(n)$ on $P_k$. The right endpoint has $\ell$ low bits
equal to one, giving at least $\ell$ initial odd steps.
Its mark equals $f(3^h n+c)$ where $h=J_d(j)$ is between
$\ell$ and $d$, and $c=T^d j<2\cdot3^h$. Indeed
$T^d j\le 3^h2^{-d}(j+\sum_{a<d}2^a)$. All paths here
stay above the defects. Thus (3) applies at each right
endpoint.

Let $Y$ count intervals of unequal endpoint marks on
$P_k$ and put $Y=0$ elsewhere. Each contributes at least
one distinct change. Since $\Pr(P_k)=2^{-k}$, summing
(3) and using (4) gives constants $a_f,A_f>0$
depending only on $f$ with
$$
 \mathbb E(F_d\mid D)\ge\mathbb E(Y\mid D)\ge a_f M2^{-k},
 \qquad
 \Pr(P_k\mid D)\le A_f k2^{-k}.
$$
Where $Y<a_f M/(2A_f k)$ its contribution to the
conditional mean of $Y$ is at most half that lower bound.
As $Y\le M$, this yields
$$
       \Pr(F_d\ge a_f M/(2A_f k)\mid D)\ge(a_f/2)2^{-k}.
$$
For fixed $k$, $M\asymp_k d^k$. For $k=\lfloor d/(2C)\rfloor$
one has $t\ge Ck\ge12k$ and $M\ge4^k$, giving the
exponential mean with $\lambda=2^{1/(2C)}$.

**Two applications.** A positive natural variance for the
indicator of reaching five follows from L13795. Starts
visiting five and those visiting $85$ have positive lower
density and are disjoint, since five goes to eight and
$85$ to $128$, both then reaching the cycle at one by
halvings. This mark is invariant except at five. Natural
densities for fixed visit marks follow from L14401.

For the indicator of reaching one, suppose any positive
start misses. Passing to its odd part and then if necessary
taking one odd step and removing twos gives an odd target
prime to three still missing one. By L13795 both the visitors
to that target and the visitors to one have positive lower
density. Thus $V>0$, and §§1–4 force
$\sqrt B\,\mathbb E[\mathbf1_D F_d]\gg_f\lambda^d$.
Conversely, if all starts visit one this expression is zero.

## 5. The typical interval conditional on a change

Here assume only $\Pr(D)\gg_f B^{-1/2}$ for the binary
mark above. Let $1\le a\le H=o(\sqrt B)$ and take
$m=\lfloor B/2\rfloor$. Call the parent of higher count
at $m$ the high parent, choosing $n+1$ on a tie.
Use the interval estimates in L16118 with survival through
$q=\lceil3B/4\rceil$. Indeed $D$ implies this survival
since the parent paths stay above the defects through $q$,
and (1) bounds the survival probability by $O(B^{-1/2})$.
Thus any failure estimate conditional on that survival
transfers to conditioning on $D$ with factor $O_f(1)$.

Consequently, except with conditional probability
$$
       O_f\left(\frac1{\sqrt{a\ln(2a)}}+\frac{H^2}B\right),
       \tag{11}
$$
all rows $3^j n+c$ for $a\le j\le H$ and
$|c|\le 2^{2j-K_1\sqrt{j\ln(2j)}}$ have the high
parent's mark for a sufficiently large absolute $K_1$.
In fact the offsets are within $2^{3H}$, have one
of the two parent states at $m$, and are strictly
closer than the nearest low state. Paths from the
signed offsets also stay above the defects through $m$
since $2^{3H}=2^{o(B)}$.

There is a witness on the positive side for each parent
$p=n,n+1$. Denote the dates of its odd departures by
$s_i$, starting at $i=1$. For a sufficiently large absolute
$K_2$, simultaneously for all $a\le j\le H$, $1\le i\le j$,
$$
                 s_i\le 2i+K_2\sqrt{j\ln(2j)}
                 \tag{12}
$$
except with conditional probability $O_f(a^{-2})$.
Indeed failure means fewer than $i$ odds by the first
$\lfloor2i+K_2\sqrt{j\ln(2j)}\rfloor+1$ departures.
For large $j$ this is $O(j)$ steps and the binomial tail
is $O(j^{-6})$. On each failing prefix the conditional
chance of $D$ is $O(j/\sqrt B)$ by (1) to date $m$,
since the gap and log offsets are $O(j)$. Sum over
$i,j,p$ and divide by $\Pr(D)$.

The identity
$$
 2^{s_j+1}T^{s_j+1}p
       =3^j n+3^j(p-n)+\sum_{i=1}^j3^{j-i}2^{s_i}
$$
now gives positive offsets at most $2^{2j+K_1\sqrt{j\ln(2j)}}$
after increasing $K_1$, by summing a geometric series
of ratio $3/4$ backwards. The left side keeps mark $f(p)$
by halving the extra powers of two. Thus both marks occur
in the positive range. Restricting the inner conclusion to
nonnegative offsets therefore has the same logarithmic
threshold.

## 6. A finite list for both counts

For any fixed conditional error tolerance choose $a$ a
large constant in (11) and take $B$ sufficiently large.
If $H<a$, no threshold event is needed. In the half-open
grid at depth $d\le H$, the point with offset $i$ has
the mark of $3^j n+c$ for $(j,c)=(J_d(i),T^d i)$, using
$T(0)=0$. Since $0\le c<2\cdot3^j$, for $j\ge a$ the
inner bound puts this point at the high mark. The number
of other candidates in the half-open grid is at most
$\sum_{j<a}\binom dj$, since each parity word occurs
exactly once. This follows by lifting one bit at a time
using the odd slope.

Read $i$ in exactly $d$ bits, low bit first. Start from
$(0,0)$. The next bit $b$ sends $(j,c)$ to
$$
         (j+(w\bmod 2),Tw),\qquad w=3^j b+c.
$$
Indeed adding $b$ in the next position changes the current
site by $3^j b$ after the bits already read. At $j=a$
enter a permanent state with the high mark. There are
only finitely many other states and hence only finitely
many choices for their binary marks, the common high
mark and the right endpoint mark $f(n+1)$. Require the
two endpoint marks to differ. Each such choice defines
grids at every depth, agreeing through $H$ with the
observed grids for the actual choice. Even offsets on
the next grid keep the old marks since reading zero
first leaves $(0,0)$ unchanged.

For any choice let $M_d'$ count points opposite the
high mark including any such right endpoint. A finite
machine counts these in the half-open grid, with the
endpoint added separately. For $F_d$ run two copies on
$i,i+1$, propagating a carry from the low bit. A carry
past the last bit of the second word selects the right
endpoint. Accept when the marks differ.

Both counts grow at most polynomially by the parity
bound and $F_d\le 2M_d'$. To see the exact consequence,
in either machine keep just states on accepting walks.
Every strongly connected component containing a cycle
must be a simple directed cycle, counting parallel edges.
Indeed any other such component has a vertex with two
different outgoing edges inside it. Complete them to
two return walks and repeat each to a common length.
Independent concatenations between fixed entrance
and exit walks contradict polynomial growth. Thus
on any fixed route through components, with entrances,
exits and partial turns specified, the generating
function for lengths is $x^b\prod_i(1-x^{p_i})^{-1}$
for fixed $b$ and cycle lengths $p_i$. There are finitely
many routes since the component graph is acyclic.
Taking a common multiple of all the $p_i$ and expanding
shows that both counts are eventually polynomials in
$d$ on residue classes, also after the fixed endpoint
contribution.

Both counts are positive and nondecreasing by the
even-offset embedding. Comparison with the preceding
and following values on any fixed residue shows that
each count has the same degree and the same positive
leading coefficient on all its residues. Every $2^a$
successive half-open offsets at depths $d\ge a$ include
one with $a$ initial odd steps, hence the high mark.
Even allowing the endpoint, each opposite run has
length at most $2^a$. Thus $M_d'\le 2^a(F_d+1)$ and
the two degrees coincide. Distinct endpoint marks
give odd $F_d$ at every depth.
