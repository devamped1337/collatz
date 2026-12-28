---
name: theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail
desc: |
  A bound along each inverse word controls its real offset by the
  ternary density. The resulting first moment and the squared
  density admit the same two shifts in their clipped means.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail

***

This part of [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_index|L15434]] works on Haar
probability $m$ on $\mathbb Z_3$. The two limiting variables
will be compared with ordinary sites in the
[[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison|last part of the proof]].
In particular, we never evaluate an almost everywhere limit
at a specified integer.

## 1. Words and strict paths

For a binary word $w$ read from the target backwards put
$$
  j(w)=\sum_i w_i,\qquad B_w=3^{j(w)}2^{-|w|},\qquad
  Y_w=\frac13\sum_{i=1}^{|w|} w_i B_{w[1:i]} .
$$
Here $w[1:i]$ includes position $i$. Allow the empty word
with slope one and offset zero. Inverting a zero doubles the
current value and inverting a one takes $z$ to $(2z-1)/3$
on the allowed residue. Thus
$$
 I(w,z)=(z-Y_w)/B_w
 \quad\text{on}\quad z\equiv Y_w\bmod3^{j(w)} .
$$
This single test ensures all intermediate congruences, by
inverting one step and removing that bit in the test.
Every inverse word in a sum below is on this domain, whose
Haar probability is $3^{-j(w)}$. Conditional on the domain
the inverse argument is Haar. These statements follow from
translation and multiplication by powers of two on the trits.
At a positive integer, each legal inversion stays a positive
integer. Every gap word of length $n$ corresponds to a bit
word ending in its $n$th one. Appending any number of zeros
to that end preserves the domain and sums a geometric factor
two. Including $n=0$ we obtain
$$
       R_n(z)=\tfrac12\sum_{w:\ j(w)=n}B_w.
 \tag{14}
$$
The series converges at every argument since the total weight
at length $l$ before testing is $\binom ln3^n2^{-l}$.

A word is strictly above zero if
$$
    L_i=(1-\sigma)i-\theta j(w[1:i])>0
               \quad(1\le i\le |w|),\qquad
    \sigma=1/16,\quad\theta=\log_2 3 .
$$
Use $L_0=0$. Let $C_n^0(z)$ be (14) restricted to these words.
Use zero for negative indices. Write $K_J^0(z)$ for the sum
of $B_w$ over these words at length $J$, with count free.
Then there is a bounded $K^0(z)$, comparable to one on units
and zero on nonunits, satisfying for every $A>0$
$$
 \begin{aligned}
 |K_J^0(z)-K^0(z)|&\ll_A (1+J)^{-A},\\
 |C_n^0(z)-K^0(z)|+
 \sum_{i\ge n}|C_{i+1}^0(z)-C_i^0(z)|&\ll_A (1+n)^{-A}
                       \quad(n\ge0).
 \end{aligned}
 \tag{15}
$$
The estimates are uniform over all ternary arguments.

For the proof lift the argument to arbitrarily large positive
integers matching any prescribed number of trits. At an integer
$y$ the true reverse height through $i$ is
$$
 \log_2(I(w[1:i],y)/y)-\sigma i
       =L_i+\log_2(1-Y_{w[1:i]}/y).
 \tag{16}
$$
For fixed length, order comparisons among all these heights
stabilize to those for the $L_i$, which are distinct by
irrationality. Quantitatively every nonzero difference has
absolute value at least $2^{-C J}$ through length $J$, for
an absolute $C$. Indeed its exponential to base two after
multiplication by sixteen is a ratio of distinct integers of
size $2^{O(J)}$. Also $0\le Y_{w[1:i]}\le(3/2)^i-1$. Thus
all comparisons already agree at $y\ge2^{C' J}$ with $C'$
sufficiently large.

Apply the uniform bounds of
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|L15433 (4), (9), (10)]]
on these lifts. At length $J$ the strict mass differs from
its ordinary limit $K_y$ by $O_A((1+J)^{-A})$, by summing
the fair row differences in (4) there. Comparing two lengths
on the same large lift yields the first estimate of (15)
and the unit bounds. For fixed $n$ the length tail in (14)
is uniformly summable, also after the strict restriction, so
the ordinary strict columns approach $C_n^0$ on lifts of
increasing size and precision. The second estimate follows
by first taking finite sums of differences in (10) there.
In particular $K_y$ differs from $K_J^0(y)$ by
$O_A((1+J)^{-A})$ at every positive integer $y\ge2^{C'J}$.

## 2. A function of finitely many trits

By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
the $R_n$ converge almost everywhere and in $L^1$ to a density
$R$, with $m\{R>t\}\ll t^{-2}$. On units $R\gg1$ almost
everywhere by (14)–(15), and on nonunits it vanishes.

Let $\mathcal W$ consist of words with $L_{|w|}\le L_i$
for every $0\le i\le |w|$, including the empty word. Cut
each word in (14) at the last date of its minimum. What
follows is strictly above the cut, so
$$
 R_n(z)=\sum_{w\in\mathcal W}
                 B_w C^0_{n-j(w)}(I(w,z)).
$$
This uses $B_{wv}=B_w B_v$ under concatenation. At length
$l$ each such $w$ has at least $(1-\sigma)l/\theta>l/2$
ones for $l>0$. Its expected weight including the congruence
test is $2^{-l}$. By the binomial tail,
$$
 \mathbb E_m\sum_{w\in\mathcal W,\ |w|>J}B_w\ll e^{-c_0J}
$$
for some $c_0>0$. Thus dominated convergence at almost every
$z$ gives the same expansion of $R$ with $K^0$ in place of
the columns. Define
$$
       G_J(z)=\sum_{w\in\mathcal W,\ |w|\le J}
                    B_w [3\nmid I(w,z)] K_J^0(I(w,z))
                    \qquad(J\ge1).
 \tag{17}
$$
This nonnegative function uses at most $2J$ trits and has
bounded mean uniformly in $J$. On each short word with unit
inverse argument (15) gives a relative error. At a nonunit
argument $K^0=0$, so we omit the length-$J$ all-zero
continuation in (17). Markov's inequality for the long
words gives some $c_1>0$ such that outside a set of probability
$O(e^{-c_1J})$,
$$
      |R-G_J|\ll_A (1+J)^{-A}G_J+e^{-c_1J}.
 \tag{18}
$$

## 3. The real first moment

Put
$$
 A(z)=\tfrac12 R(2z),\qquad
 B(z)=\tfrac32[z\equiv2\bmod3]R((2z-1)/3).
$$
We use $A,B$ without subscripts for these branch masses.
The gap recursion and its one-bit form hold almost everywhere,
$$
            R(z)=\sum_{g\ge1}3\cdot2^{-g}
                       R((2^g z-1)/3)=A(z)+B(z)
$$
with the usual residue restrictions. For example pass from
the finite gap recursion by $L^1$ convergence since the
operator preserves the integral of nonnegative functions,
then split off the first gap. These identities and the unit
bounds hold at all finite legal inverse arguments at once
off a null set by the Haar changes of variable. We work
on that set of full probability.

For each $N\ge0$ set
$$
       M_N(z)=\sum_{|w|=N} B_w Y_w R(I(w,z)).
$$
The masses $B_w R(I(w,z))$ sum to $R(z)$ by the bit recursion.
Extending words by one bit preserves mass and increases offsets
weakly. Thus $M_N$ increases. In fact $M_N\ll R^2$ uniformly.
To see this take any word with positive final mass and expose
its full gaps. At each gap the argument before and after
inversion is a unit, since otherwise only further doublings
would be possible, with final mass zero. Reserve an unused gap
through six with a unit inverse, using the choices $4,7$ modulo
nine in Section 5 of the [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof|first part of the proof]].
Its mass at the current argument is bounded below by an absolute
positive constant. Writing $w_i'=3^i2^{-H_i}$ at the $i$th
completed gap, $w_0'=1$, this gives $R(z)\gg\sum_{i=0}^{k-1}w_i'$
if $k$ gaps are completed. Since $w_i'\le(3/2)w_{i-1}'$, it
follows that $Y_w=\sum_{i=1}^k w_i'/3\ll R(z)$ as claimed.

Write $M=\lim M_N$. Then $m\{M>s\}\ll1/s$. Splitting after
$N$ bits and using $Y_{wv}=Y_w+B_wY_v$ gives
$$
 M-M_N=\sum_{|w|=N} B_w^2 M(I(w,z)),\qquad
 \mathbb E_m(M-M_N)^q
 \le\left(\frac{1+3^{2q-1}}{2^{2q}}\right)^N\mathbb E_m M^q
 \quad(1/2<q<1).
 \tag{19}
$$
Use subadditivity of the $q$th power and the word probabilities.
The base is strictly below one by strict convexity in $q$,
with equality at both endpoints. The last moment is finite.

## 4. Two clipped means

Apply the next argument to either $F=M$ or $F=R^2$. In each
case put
$$
 X_0=\tfrac14 F(2z),\qquad X_1=\tfrac94[z\equiv2\bmod3]F((2z-1)/3).
$$
Write $F=X_0+X_1+V$. By (19) with $N=1$ the first choice
has $V=B/2$ with mean $1/4$. The second has $V=2AB$.
Set $v_F=\mathbb E_m V$. In both cases
$$
 H_F(x)=\mathbb E_m\min(F,e^x),\qquad
 D_F(x)=\mathbb E_m\left(\min(F,e^x)-\sum_{i=0}^1\min(X_i,e^x)\right).
$$
The grouped difference is bounded in absolute value by
$V+\min(X_0,X_1)\ll V+AB$, since $X_0\ll A^2$, $X_1\ll B^2$.
It equals $V$ on $F\le e^x$. By
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
we have $\mathbb E_m AB(1+R)^\xi<\infty$ for some $\xi>0$.
Also $\mathbb E_m B(1+R)^{\xi'}<\infty$ for $0<\xi'<1$
by L13779. Since $F\ll R^2$, for some $\delta>0$
$$
 D_F(x)=v_F+O(e^{-\delta x})\quad(x\to+\infty),
 \qquad D_F(x)=O(e^x)\quad(x\to-\infty).
$$

Let $W$ take values $-2\ln2$ and $2\ln(3/2)$ with probabilities
$1/4$ and $3/4$. Put $d=\tfrac34\ln3-\ln2>0$. The changes of
variable for the two branches give
$$
     H_F(x)-\mathbb E H_F(x-W)=D_F(x),\qquad \mathbb E W=2d .
$$
The weak bound $m\{F>s\}\ll1/s$ makes $H_F$ Lipschitz by
integrating the tail. Along any sequence $x\to\infty$ there
is a subsequential locally uniform limit $G(t)$ of
$H_F(x+t)-H_F(x)$. It has $G(0)=0$ and
$G(t)-\mathbb E G(t-W)=v_F$. For each fixed $h$ the
difference $G(t+h)-G(t)$ is bounded and harmonic for the
two shifts. Iterate its equation $k$ times. The binomial
distribution counting positive steps differs from its
translate by one by $O(k^{-1/2})$ in first norm by unimodality
and the maximum point mass. Thus the difference is invariant
under the separation $2\ln3$ of the shifts. Its equation then
gives invariance under $2\ln2$, hence constancy by continuity
and irrationality of $\log_2 3$.

It follows that every such $G$ is linear with slope
$\beta_F=v_F/(2d)$. Thus the increments converge without
passing to a subsequence. Integrating the decreasing function
$m\{F>s\}$ on $[s,e^h s]$ and $[e^{-h}s,s]$ bounds the lower
and upper limits of $s\,m\{F>s\}$ by
$\beta_F h/(e^h-1)$ from below and $\beta_F h/(1-e^{-h})$
from above. Let $h\downarrow0$. Integrating the renewal
equation from $-\infty$ to $x$ gives
$$
 \int_{-\infty}^x D_F(t)\,dt
 =\mathbb E\int_{x-W}^x H_F(t)\,dt
 =2d H_F(x)-\tfrac12\beta_F\mathbb E W^2+o(1),
$$
using oriented integrals and the locally uniform convergence.
Consequently, as $s\to\infty$,
$$
 \begin{aligned}
 s\,m\{F>s\}&\to\beta_F,\qquad
 H_F(\ln s)=\beta_F\ln s+C_F+o(1),\\
 C_F&=\frac{\displaystyle
     \int_{\mathbb R}(D_F(t)-v_F[t>0])\,dt
                +\tfrac12\beta_F\mathbb E W^2}{2d}.
 \end{aligned}
 \tag{20}
$$
In particular $\beta_M=1/(8d)$. The grouped difference has
an integrable error even though we needed no integrable rate
in the weak tail.
