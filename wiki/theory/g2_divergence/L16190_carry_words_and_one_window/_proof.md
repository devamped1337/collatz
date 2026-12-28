---
name: theory/g2_divergence/L16190_carry_words_and_one_window/_proof
desc: |
  Select odd sites meeting every sufficiently costly simple segment.
  Near a rational phase, only one residue class can change its floor
  choices, and it can switch at most once. The cumulative correction
  bounds a test on one fixed phase interval.
tags: []
sources: []
created: 2026-12-27T11:48:13Z
updated: 2026-12-27T11:49:18Z
---

# theory/g2_divergence/L16190_carry_words_and_one_window/_proof

***

For [[theory/g2_divergence/L16190_carry_words_and_one_window/_index|L16190]]
we count words using only the affine law and parity bijection
(4) and (5) of
[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_proof|the proof of L16188]].
For the escape criterion we also use the correction bound (2)
and descent through $M=3\cdot2^{33}$ from
[[theory/g2_divergence/L16189_sum_over_initial_rays/_proof|the proof of L16189]].

Let $x_t=T^t x$ on positive integers, with $T(x)=x/2$ for even
$x$ and $T(x)=(3x+1)/2$ for odd $x$. Let $y_j=x_{t_j}$ at
successive odd departures starting with index zero. Write
$\lg=\log_2$, $\theta=\lg3$, $\beta=\theta-1$,
$c(y)=\lg(1+1/(3y))$ and $J_t$ for the odd count before $t$.
A path escapes if it tends to infinity. This is equivalent to
never repeating a site.

At any integer resolution $r\ge1$ read the increments between successive odd dates of
$$
                   K_r(t)=rt+\lfloor r\lg(x_t/9)\rfloor .
$$
Over **all** positive integer starts the number of distinct length-$N$ words is
$O(rN^2)$, with an absolute constant, including windows with repeats. At resolution
one write the increments as $1+D_j$, $D_j\in\{0,1\}$, and $u_j=\{\lg(x/9)+j\theta\}$.
Then
$$
 x\text{ escapes}\quad\Longleftrightarrow\quad
   \text{for every }j\ge0,\quad u_j\in[0,1/8)\ \Longrightarrow\ D_j=0.  \tag{3}
$$

## 6. A quadratic clock language

An even step leaves $K_r$ unchanged. For the odd map (4) gives the real lift
$$
 z_i=r\lg(y_i/9)+rt_i,\quad
 z_j-z_i=(j-i)\omega+r C[i,j),\qquad
 \omega=r\theta,\qquad C[i,j)=\sum_{l=i}^{j-1}c(y_l).             \tag{23}
$$
The symbols are $\lfloor z_{i+1}\rfloor-\lfloor z_i\rfloor$. In particular a terminal
odd label determines the terminal fractional part, independently of the history. A
length-$k$ word is mechanical if it is given by the same floor differences with lift
$v+i\omega$ for some $v$. There are at most $k+1$ such words, since for $0\le v<1$
there are $k$ possible noninitial jumps, with the value at a jump belonging to the
interval on its right.

### 6.1. Sets hitting intervals of large correction

An interval $[i,j)$ lists departures only, and is simple if the listed odd labels are
distinct. We first recall and prove a covering estimate. For $0<D\le1$ set
$$
                 n_D(x)=\max(0,\lfloor\lg(xD/4)\rfloor).
$$
Call odd $x$ good when $4T^{n_D(x)}x>x$. For a list with $C[i,j)\ge D$, the sum of
$1/x$ over good departures exceeds $3D/4$. Indeed sum reciprocal odd weights to get
$Z>2D$ from $c<1/(2x)$. Start at the first odd and stop just after the last odd step,
with exclusive shortcut date $b$. All shortcut weights in the interval sum to at most
$2Z$ by grouping each run of evens with its next odd. The dates $t+n_D(x_t)$ strictly
increase between successive odd departures since the untruncated clock is
nondecreasing and increases by at least one at an odd step, and the maximum with $t$
has the same properties. Nongood sites assigned inside the interval cost at most
$2Z/4$. For assignments outside, $n_D(x_t)\ge b-t\ge1$ gives total at most
$(D/4)\sum_{t<b}2^{-(b-t)}=D/4$. Subtraction proves the assertion.

Give good sites weight $\min(1,2/(Dx))$, others zero. The sum on any required list is
at least one, including when a single cap is reached. At level $n=n_D(x)\ge1$ one has
$4\cdot2^n/D\le x<8\cdot2^n/D$. The multiplicative correction through $n$ steps is at
most $\exp((2^n-1)/(3x))<2$ by $T^t x\ge x/2^t$. Hence good sites require
$3^{J_n}2^{-n}>1/8$. Majorizing the indicator by $\sqrt{8\cdot3^{J_n}2^{-n}}$ and
summing all bit words gives at most
$$
             \sqrt8\,2^n\rho^n,\qquad
                   \rho=(1+\sqrt3)/(2\sqrt2)<1
$$
eligible words. By (5) the total weight on a level is $O(\rho^n/D)$, and level zero
costs $O(1/D)$ by the cap.

There is a restricted version. Let $\mathcal G=q^{-1}\mathbb Z$ for an integer
$q\ge1$, write $\operatorname{dist}$ for distance on the line and suppose
$0<L<1/(2q)$. Restrict the weights to odd sites with
$$
                   \operatorname{dist}(r\lg(x/9),\mathcal G)\le L .
$$
They still cover lists of correction at least $D$ lying entirely there and their mass
is
$$
                         O\big(rq(1+L/(rD))\big).               \tag{24}
$$
On each octave the phase crosses $O(rq)$ relevant grid neighborhoods, each inverse
interval of length $O(L\,2^n/(rD))$ on level $n\ge1$, by the derivative $r/(x\ln2)$.
Each is covered by $O(1+L/(rD))$ intervals of length $2^n$. Apply the good word count,
multiply by the maximum weight $O(2^{-n})$ and sum. At level zero use the following
elementary fact, also needed below. For odd $x\le H$, the number in the strip is
$O(rq(1+LH/r))$ for $H\ge1$. Multiply each odd $x$ by a power of two to place it in
$[H,2H)$, retaining its strip membership. The resulting integers are distinct by their
odd parts. The derivative bound and integer counting on this single octave prove the
fact. Take $H=8/D$.

Finite total vertex weight covering simple directed lists in the odd successor graph
gives a hitting set of size at most three times that mass, within the weight support.
Cut one outgoing edge per cycle. A simple list splits into at most two uncut lists,
since after entering a cycle a path stays there. One part has weight at least $1/2$.
In the cut graph let $a_x$ be the sum of weights strictly after $x$ on its remaining
path to a sink or infinity. The intervals $[a_x,a_x+w(x))$ abut along an uncut list in
reverse order. Select vertices whose intervals contain a point of
$h+\tfrac12\mathbb Z$. Every shift hits all required lists. Averaging over
$0\le h<1/2$ gives expected count at most twice total weight by summing interval
lengths modulo $1/2$, first on finite subsets and then by increasing limits. Some
shift achieves the stated bound. Zero mass is immediate. This argument includes lists
whose excluded terminal label is a repeat.

In particular take $a=1/(100N)$ and a set $H_0$ of $O(rN)$ odd sites meeting every
simple list of length at most $N$ with $rC\ge a$. We may take this set so that in
**any one prescribed strip** of width parameter $L$ above its count is also
$O(rq(1+L/a))$. To see this, use separate random-shift expectations for the total and
the restricted count with the original unrestricted weights at $D=a/r$. A single shift
controls both within an absolute factor by averaging the sum of the two counts divided
by their respective positive bounds.

### 6.2. Isolating a close return of the rotation

Let $d=\min_{1\le i\le N}\|i\omega\|$ where the norm is distance to the nearest
integer. It is positive since a positive power of three cannot be a power of two. For
a simple prefix of length $k\le N$ terminating at fractional phase $v=\{z_k\}$, the
relative floors read backwards are
$$
                   \lfloor v-l\omega-rC[k-l,k)\rfloor,
                               \qquad 0\le l\le k .             \tag{25}
$$
Whenever the total scaled correction is less than $d$, the word is mechanical and for
fixed $v$ has at most two possibilities. Indeed the fractions $\{v-l\omega\}$ are
$d$-separated on the circle. At most one floor can change from its prediction without
correction, by one down. If it changes, lower $v$ by slightly more than that fraction
but less than $d$. Only that floor changes and the terminal floor stays fixed. Reading
forwards proves the assertion. This reasoning does not need simplicity.

If $d\ge a$, avoiding $H_0$ suffices on simple lists. A repeated departure on a list
avoiding $H_0$ is impossible since the enclosed simple lap of odd length $p\le N$ has
$rC=rS-p\omega\ge d$, where $S$ is its shortcut length. Words with a first hit have a
simple preceding prefix, as a prior repeat would prevent arrival at a new label. The
hit label determines the entire suffix. Hence there are at most $2N|H_0|+N+1$ words in
this case.

Suppose $d<a$ and choose $q\le N$ attaining $d$ with nearest integer $p$ to $q\omega$.
Then $p,q$ are coprime by minimality. Write
$$
      \lambda=p/q,\qquad W=N|\omega-\lambda|=Nd/q,\qquad
      d\le W<1/(100q),\qquad a\le1/(100q).
$$
Use the grid $\mathcal G=q^{-1}\mathbb Z$ and choose $H_0$ with the additional
estimate of Section 6.1 in the strip $2a$. Thus only $O(rq)$ of its vertices are in
that strip. A site is in the strip $L$ when its phase has distance at most $L$ from
$\mathcal G$. This is independent of the shortcut date. Add the following sets.

* $H_1$ hits simple lists in strip $8W$ with $rC\ge d/3$. It is contained in that
strip and has size $O(rq(1+W/d))=O(rN)$ by (24).
* $H_2$ hits simple lists in strip $16W$ with $rC\ge W$. It lies there and has size
$O(rq)$.
* $H_3$ consists of every odd site at most $2r/W$ in strip $16W$. The odd-part
argument gives size $O(rq)$.

All lists here have length at most $N$. Write $H$ for the union including $H_0$. We
need careful control at its *first* hit because the hitting estimates apply only to
departures.

### 6.3. Simple prefixes before a hit

Consider a simple length-$k$ prefix avoiding $H$ on its departures, allowing the
terminal site in $H$. Its scaled correction is below $a$. For two dates within the
prefix including its terminal, the distance of their phase difference from the grid is
at most $W$ plus the scaled correction between them, by (23). Write $c_i^*=rc(y_i)$.

If any **departure** is in strip $2W$, the total scaled correction is less than $d$.
Indeed look both ways from that date, stopping in either direction at the first
accumulated correction at least $d/3$, if any. Before the crossing all these phases
are in strip $2W+W+d/3$. In the forward direction the next step costs less than $W$
since its departure is outside $H_3$ and $c_i^*<r/(2y_i)$. In the backward direction
the current site is a departure outside $H_3$, and the preceding odd site is at least
half as large, since $y_{i+1}\le2y_i$. Thus that step also costs less than $W$. At the
crossing the whole traversed list is inside strip $8W$, contradicting $H_1$. Both
directional sums are below $d/3$. This includes the forward step into an unrestricted
terminal, since its cost uses the departure.

If the **terminal** is in strip $8W$ and outside $H_3$, the total scaled correction is
less than $W$. Repeat the backward argument with threshold $W$, starting at that
terminal. Up to the crossing the current phase stays in strip $10W$ and is outside
$H_3$. The crossing step costs less than $W$, so all traversed sites lie in strip
$16W$, contrary to $H_2$. Consequently there are at most two possible words at any
such fixed terminal. If the terminal is within $4W$ of the grid, every departure is
now within $6W$, forcing $rC<d/3$ by $H_1$. Otherwise the floors of $v-l\lambda$ in
(25) are unaltered by perturbations of size at most $2W$.

For each fixed prefix length and arbitrary terminals we claim $O(1+N/q)$ possible prefixes per fixed $v$ and $O(N)$
over varying $v$. Those with a departure in strip $2W$ have already been covered by
mechanical words. Otherwise all departures have distance strictly greater than $2W$
from the grid. This restriction need not hold at the terminal. Use (25) with rational
reference $v-l\lambda$. The perturbations have size at most $a+W$, so only one residue
class of $l\bmod q$ can be close enough to an integer to be uncertain. In forward
order along this class there is at most one switch, from below to above the
corresponding integer. Indeed between any two such dates the lift increases by at
least their rational advance minus $W$, by positivity in (23). If it was already on or
above the candidate integer at the earlier date, it was more than $2W$ above it since
that date is a departure. More explicitly, for dates $i<j$ of the same class let
$e_i,e_j$ be the differences of the actual lifts from the corresponding candidate
integers. Then $e_j-e_i=(j-i)(\omega-\lambda)+rC[i,j)\ge-W$. The earlier date is a
departure even if the later one is the terminal. Subtraction of the terminal integer
in (25) has no effect on this comparison. Hence an earlier nonnegative difference
implies strict positivity at every later occurrence. There are $O(1+N/q)$ choices of
cutoff, including no switch. Over varying phases, off the disjoint neighborhoods of
radius $a+W$ of the $q$ grid points the rational floors are constant on each
complementary interval. Inside each neighborhood keep the nearest grid point as
reference, so all other residues have fixed floors and the exceptional one has the
stated cutoff. Split at 0 if necessary. This gives $O(q(1+N/q))=O(N)$ words.

In fact all but $O(rq)$ possible first-hit labels have $O(1)$ prefixes per fixed
length. Count $H_2,H_3$ among the exceptions. The terminal argument handles $H_1$ and
all other hits inside strip $8W$. For an $H_0$ hit outside that strip a correction to
the predicted floors in (25) requires distance of $v$ to the grid at most $a+W$. Since
the distance exceeds $8W$, this implies $W<a/7$ and distance less than $2a$. There are
only $O(rq)$ such sites by the choice of $H_0$. Thus per hit index the count is
$O(rN+rq(1+N/q))=O(rN)$. Summing over indices gives $O(rN^2)$, with deterministic
suffixes even for trajectories containing repetitions.

### 6.4. Repetitions without a hit

For a length-$N$ departure list avoiding $H$ with a repetition, take the simple
initial segment through the first complete lap, excluding its return label. With odd
lap length $m$ and shortcut length $S$, we have
$$
                    d\le rS-m\omega<a .
$$
It follows that $rS/m=p/q$. Indeed $|qrS-mp|\le qa+md<1$ and the left side is
integral. In particular the lap's scaled correction is at most $W$. The simple initial
segment cannot have any departure in strip $2W$, by Section 6.3 since its total scaled
correction is at least $d$. The same is true throughout the repetitions.

For any subinterval of the entire word the lift differs from rational advance by at
most $a+2W$, and is at least the rational advance minus $2W$. On the part before the
lap the two errors are at most $a+W$ in magnitude and $W$ downward. On the cyclic part
full laps have zero error, and a remaining partial lap contributes the difference of
two numbers in $[0,W]$. Thus the single-cutoff argument at the end of Section 6.3
applies unchanged with radius $a+2W<1/(2q)$ and downward error $2W$. There are $O(N)$
such words in total. This proves the word count. In particular a word can be specified
in $2\lg N+\lg r+O(1)$ bits given $N,r$ and message boundaries. Enumerate odd starts
in increasing order and index words by first appearance. Integer comparisons compute
every floor via powers of the integer ratio, and decoding terminates for every valid
index.

## 7. One interval detects escape

The increment at resolution one is one or two since $\theta<\theta+c(y)\le2$ for odd
$y$. Write $C_j=C[0,j)$ with $C_0=0$. Initial halvings leave the lift unchanged.
Subtracting the integral part of $\lg(x/9)+j\theta$ gives
$$
       1+D_j=\lfloor u_j+\theta+C_{j+1}\rfloor-\lfloor u_j+C_j\rfloor .
$$
On escape every cumulative correction $C_j$ is below $0.276$ by (2). Since
$1/8+1.585+0.276<2$, $D_j=0$ throughout $I_0=[0,1/8)$. Also $D_j=1$ throughout
$I_1=[1/2,5/8)$ since $5/8+0.276<1$ and $\theta>1.5$.

On a bounded orbit the bits are eventually periodic. On a lap of $S$ shortcuts with
$m$ odd departures the clock advances by $S$, giving period $m$ in odd steps and mean
$(S-m)/m>\beta$ by (4). Each residue class of dates modulo $m$ sees $u_j$ uniformly
distributed on the circle. To recall the elementary proof, for an irrational step
$\xi$ pigeonhole the first $k+1$ multiples into $k$ equal arcs to get arbitrarily
small nonzero $h'=\|q'\xi\|$. Along steps of stride $q'$ a block of
$\lfloor1/h'\rfloor$ points forms a grid with gaps $h'$ apart from a single remaining
gap in $[h',2h')$. Its count in any fixed interval differs from the length divided by
$h'$ by a bounded constant, by splitting at the beginning of the grid. Divide the
original dates into classes modulo $q'$ and such blocks. For fixed $q'$ the last
incomplete blocks are negligible in the limit, leaving frequency error $O(h')$. Let
$h'$ tend to zero, using $\xi=m\theta$ here.

Thus the limiting frequency of $u_j\in I_0,\ D_j=1$ among all odd
dates is zero on escape and $(S-m)/(8m)>\beta/8$ otherwise. This proves (3) even if finitely many initial test dates are
omitted. For the trivial lap the bit is always one. For any nontrivial lap with
largest odd label $B$, the first failure after entry occurs within $4B+54$ odd steps.
Indeed $1/(4B)\le c(y)<1/(2M)$ there, so within $4B$ steps $C_j$ reaches the next
half-integer of the form $k+1/2$ with overshoot below $1/(2M)$. For the next 53 tests
its fractional part stays between $1/2$ and $1/2+54/(2M)$, forcing a one whenever
$u_j\in I_0$. In any 53 consecutive dates the phases are within $0.004$ in one
direction of a translate of the $1/53$ grid since $84<53\theta<84.004$ and
$\gcd(84,53)=1$. The largest gap is below $1/8$. This also gives a 53-test bound on
the trivial lap.

For an exact weighted criterion, the limit
$$
 \lim_{m\to\infty}\frac8m\sum_{x=1}^m\frac1{x(x+1)}
      \sum_{j<m}D_j(x)\big({\bf1}_{I_1}(u_j)-{\bf1}_{I_0}(u_j)\big)
         =\sum_{x\ {\rm escaping}}\frac1{x(x+1)}
$$
follows by uniform distribution. On escape only the positive window
contributes, with frequency $1/8$ by the same argument at step $\theta$.
On a periodic tail the two windows have equal frequency within each
class of odd dates and the bit is constant there.
The normalized contribution from $x>X$ is bounded by $8/(X+1)$, allowing passage to
the limit on finite heads first. The phases in both windows can be tested by
normalizing $x3^j/9$ to $[1,2)$ and taking the eighth power. Compare the result with
$[1,2)$ and $[16,32)$ respectively. These tests supply no uniform bound on the time to
enter a cycle or a proof of vanishing of the limit.

## 8. Control audit

The input test for a shortcut edge $x\to y$ is positive integer membership and
$$
                      2y-3^e x-e=0,\qquad e=x\bmod2.
$$
Check it at every departure. The graph estimates also require the stated determinism,
disjointness or simplicity exactly where used. In the following table digits are
successive odd gaps. Check odd valuations and returns. For any lap with length $S$ and
$p$ odd steps consider the diagnostic $D=2^S-3^p$. This diagnostic is relative to
three even in the five-multiplier test.

| Control | Exact examples | Effect on the arguments |
|---|---|---|
| $3x-1$ | $1,5,17$ with $1,12,1112114$ | Odd residual $-2$. The sign in (23) reverses. Positive charges, the descent certificate and the one-sided cutoff argument do not transfer. |
| $3x+5$ | $19,1$ with $113,3$ | Residual $4$. The excess at 1 exceeds one. The exact prefix tables and numerical bound depend on the adder. |
| $3x+7$ | $5,7$ with $13,2$ | Residual $6$ despite agreement modulo six. The intercept and inverse congruences change, as do the finite floor tests. |
| Odd-denominator rationals | $1/17,19/5$ with $25,113$ | Native residual zero but no positive integer membership. The numerator grids use different adders, and across grids a real interval has no such parity-residue count or odd-part separation. |
| $5x+1$ | $1,13,17$ with $14,115,133$ and 513 distinct shortcut labels from 7 | Residual $2x$. Growth, tilt and inverse drift change. Even the analogue of $\rho$ in Section 6.1 exceeds one. The finite trace proves no divergence. |
| Relaxed 445 relation | $445,668,334,167$ natively, alternatives 83 and 41 by rounded halving | The alternatives violate exact division. Branching also destroys determination of the suffix by one hit. |
| One-point trap | $10^{12}+3$ fixed, natively reaches 1 in 162 steps | Residual $-x-1$ at the trap. The finite floor by itself cannot give the all-height identities. A single edit introduces no new simple infinite tail unless there is a native escaping tail after it. |

For three deterministic versions of the 445 test set the first image to $668,664,656$
respectively and send 167 to 250 if encountered, using native steps otherwise. The
first odd successors are $167,83,41$ respectively. Each of the three paths gives a
simple return in 27 steps with 17 odd and ten even departures, and exactly one
residual $-2,-8,-24$ respectively. In the first case the change is later than the
initial edge. For the single-site control, replacing the native successor by any
different target gives a nonzero residual. The unmodified lap through 1 has odd gap
two.

**Bounded edits.** A unit is an integer prime to three. Use $Q=-1,m=2$ or $Q=2^s w$
with $w$ positive odd divisible by three and $m=2^{s+1}$. Here $s\ge0$ is integral
and readiness means $m\mid x+1$. From a ready odd unit
$x\ge5$ with $x+1=mu$ set $F(x)=T(x)+Q{\bf1}_{u\ {\rm odd}}$ along the chain. Leave
other edges native. Since $T(x)+1=3mu/2$, the output is ready. It is a unit since the
native odd output is 2 modulo three and the change is either $-1$ or a multiple of
three. Growth is at least $4x/3$. An edit-free tail would keep multiplying $x+1$ by
$3/2$ in the integers, so residuals $2Q$ recur. Positive $Q$ preserves the output
modulo $Q$. Among the links $T(x)+kQ$, $0\le k<m$, the $s$-step native images vary by
odd stride $3^{J_s}w$ from (5), so exactly one is ready modulo $m$. The finite checks
cover 216 links and 37 chains of 128 steps, with 2,267 edits. Geometric growth proves
actual escape on the constructed maps. Such tails satisfy polynomial maximum lower
bounds and can even have tiny total correction for high starts. Distinct labels all
have the same all-odd futures, contradicting the native parity count.

**Slow edits.** For any positive $Q$ divisible by three use $x_0=2Qk-1$ arbitrarily
high with $k\ge3$. Set $F(x_i)=x_{i+1}=x_i+2Q$, native elsewhere. These odd units
preserve the exact output modulo $Q$ because $F(x_i)-T(x_i)=2Q-(x_i+1)/2$. They form
an injective escaping ray of linear height, with $\lfloor(X-x_0)/(2Q)\rfloor+1$ visits
up to $X\ge x_0$. Their $c^\gamma$ sum at $\gamma=0.9405$ and even their $c$ sum diverge. The unbounded
residual $4Q-x_i-1$ breaks (4), and (5) again fails. In fact the bits for the clock at
resolution one have limiting mean zero for $D_j$, since the lift grows by
$j+O(\log(j+2))$ and $D_j\ge0$ on this chain. Thus the contrast limit for this start
would miss its escape. Six moduli are tested for 4,096 steps each. These edits differ
from the bounded changes above. They demonstrate why neither injection nor congruences
plus a verified initial range suffice.

Parts of the proof such as the correlation bound for fixed odd slopes, the graph
inequality and grid rounding can survive individual controls. A bounded planted lap
alone need not violate a power count. The controls isolate the assumptions of the
combined conclusions. None of the foreign cycles is evidence against a native escape
claim.

## Finite checks and limits

These examples test the clock formulas. They do not prove a bound on the frequency of
a given word. For every odd start through 8,191 at resolutions $1,2,5$ and lengths
$1,2,3,5,8,13,21$, the verifier tests mechanical membership by the spread of prefix
advances minus $i\omega$, including zero. Their spread is less than one exactly when
the half-open constraints on one intercept have nonempty intersection. Exponentiating
in base two makes this an exact ratio comparison. In all 9,746 nonmechanical cases it
finds a suffix on which the backward prediction (25) changes and the scaled correction
is at least half the minimum rotation distance. Indeed if all changes had correction
below that threshold, the single-floor argument of Section 6.2 would still apply.

For the same starts through 21 odd steps there were 9,049 zero-window and 8,610
one-window probes with correction through the next odd site below $276/1000$. The
comparison uses the thousandth power of the actual growth divided by its homogeneous
prediction. On odd starts below 4,096, the first 24 odd departures at scales $2^{-l}$,
$0\le l\le12$, give 26,624 injection and end-of-list checks. In 21,447 cases the
reciprocal mass was at least twice the scale and the good mass bound was checked.
