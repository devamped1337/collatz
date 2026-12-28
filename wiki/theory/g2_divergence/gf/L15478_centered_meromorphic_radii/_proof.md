---
name: theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_proof
desc: |
  Small windows force an analytic branch prescription on
  progressions. Two departures from the prescription on one
  class are too far apart for the permitted lengths of runs.
tags: []
sources: []
created: 2026-12-26T08:27:50Z
updated: 2026-12-26T08:27:50Z
---

# theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_proof

***

The [claim](_index.md) uses the [interpolation argument](interpolation.md),
the [prefix lemma](prefixes.md), and the paper's complex natural
boundary theorem. The contradiction at each finite prime uses only
the affine dynamics and interpolation.

## 1. Dates and growth

Let $a\ge3$ and $k$ be odd integers. The two full maps divide
even inputs by 2 and send odd $v$ to $(av+k)/2^\epsilon$,
$\epsilon=0,1$. Follow an integer orbit with no repeated state.
It never reaches zero, and every nonzero even integer reaches
an odd integer by halving. Discard any initial halvings to start
at an odd $m$. This shifts all later windows by a fixed integer and
changes generating series only by a power of $z$ and a polynomial.

The odd visits, the same for both clocks, satisfy
$$
 y_0=m,\qquad g_n=v_2(ay_n+k),\qquad
 y_{n+1}=(ay_n+k)/2^{g_n},\qquad H_n=\sum_{i<n}g_i .
$$
Conversely an all-defined nonrepeating odd orbit gives two full
orbits with no repetition. Any repetition in a full orbit would
make its odd visits eventually periodic. Along each clock the
absolute values go to infinity since bounded sets of integers
are finite. Thus
$$
 \log |y_n|=\log |m|+n\log a-H_n\log 2
       +\sum_{i<n}\log |1+k/(ay_i)|
       = n\log a-H_n\log 2+o(n).
$$
Writing $l,u$ for the lower and upper limits of $H_n/n$ gives
$1\le l\le u\le\log_2 a$.

At full time $H_n+(1-\epsilon)n$ the state is $y_n$. Until the
next odd state the absolute values are at most $(a+|k|)|y_n|$.
Hence the limsup of log absolute value divided by time is attained
along a subsequence of odd visits. Since
$(\log a-t\log 2)/(t+1-\epsilon)$ is decreasing for $t\ge1$,
the complex convergence radii for the full and odd clocks are
respectively
$$
 (2^l/a)^{1/(l+1-\epsilon)},\qquad 2^l/a .
$$
The theorem `thm_natural_boundary` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`
applies to exactly these three choices of time for an all-defined
nonrepeating integer orbit. Each circle is a natural boundary.

## 2. How long can a periodic prescription last?

Write $v_n$ for the states in any of the three clocks. The branches
are $v/2$ and $(av+k)/2^\epsilon$ on a full clock, and
$(av+k)/2^j$ for $j\ge1$ on the odd clock. Fix any periodic
prescription of branches of period $h$. There is a constant $D\ge1$
depending on the orbit and prescription such that a run agreeing
with it from index $n$ has length
$$
 \ell\le D(n+1). \tag{1}
$$

If $\epsilon=0$ and all prescribed steps are odd, the run has
length at most one. In all other cases each full period contains
at least one division by 2. Its affine map in a given phase has form
$$
 B(v)=(a^jv+d)/2^b,\qquad j\ge0,\qquad b\ge1,\qquad d\in\mathbb Z .
$$
If $t=\lfloor\ell/h\rfloor\ge1$, then
$$
 (2^b-a^j)v_{n+th}-d
       =(a^j/2^b)^t\big((2^b-a^j)v_n-d\big).
$$
The integer inside parentheses is nonzero, or the first period
would return to $v_n$. Thus $2^{bt}$ divides this integer. The
finitely many phases give $2^t\ll |v_n|+1$. Each step has
$|v_{n+1}|+1\le (a+|k|+1)(|v_n|+1)$, which proves (1), including
the short runs by increasing $D$. In particular neither the full
parities nor the odd gaps are eventually periodic.

## 3. The branch on a progression

The state series has radius one over $\mathbb C_p$. At $p=2$
there are infinitely many odd sites. For odd $p$ two consecutive
odd sites cannot both be divisible by $p^{v_p(k)+1}$ by the
recurrence in §1. Infinitely many valuations are therefore bounded
even for $p\mid k$. All states are integers.

Let $S$ be the forward shift. Suppose some nonzero polynomial
$P\in\mathbb C_p[z]$ satisfies
$$
 |(P(S)v)_n|_p=o(n^{-A}),\qquad
 A=\begin{cases}
 2 &\text{for odd returns at odd }p,\\
 1 &\text{otherwise}.
 \end{cases} \tag{2}
$$
By §§2–3 of [interpolation](interpolation.md), there is a common
$h\ge1$ and power series $U_r$ convergent on the closed unit disc
such that on $n=ht+r$, $0\le r<h$,
$$
 |v_n-U_r(t)|_p=o(n^{-A}).
$$
Use $V_r=U_{r+1}$ if $r<h-1$ and $V_{h-1}(t)=U_0(t+1)$.

On each class choose a branch $B_r$ occurring on a set of $t$ of
positive upper density. The full clocks have just two choices.
For the odd clock the mean gap on each class is bounded by §1,
so a bounded gap occurs on a set of positive upper density, as in
[the prefix proof, §4](prefixes.md). Then $V_r-B_r(U_r)$ tends to
zero there because the branch is fixed. By the small-value argument
of [interpolation, §3](interpolation.md),
$$
 V_r=B_r(U_r)
$$
identically. Thus the approximating sequence follows the prescribed
periodic branches exactly. In particular
$$
 |v_{n+1}-B_r(v_n)|_p=o(n^{-A}) \tag{3}
$$
on each whole class.

## 4. Two discrepancies in one class

A discrepancy is an index where the actual branch differs from the
prescription. The distinct branches on each clock meet at a single
input $c$ given by
$$
 c=\begin{cases}
 -2k/(2a-1)&\text{for }\epsilon=0,\\
 -k/(a-1)&\text{for }\epsilon=1,\\
 -k/a&\text{for odd returns}.
 \end{cases}
$$
At a discrepancy (3) gives
$$
 |U_r(t)-c|_p=o(1/n). \tag{4}
$$
For a full clock, subtract the two fixed affine maps, whose slopes
differ. For odd returns compare an actual gap $g_n$ to a prescribed
$j\ne g_n$. The difference is
$(av_n+k)(2^{-g_n}-2^{-j})$. At $2$ the second factor has norm
$2^{\max(g_n,j)}$. For odd $p$ its norm is $\gg_{p,j}1/n$ by
$g_n=O(n)$ and [separation of powers](interpolation.md), (2),
with $s=2$ and $d=|g_n-j|$. This explains the extra power of $n$
in (2).

Fix a class $r$. Its prescribed period gives
$$
 U_r(t+1)=sU_r(t)+d_0,\qquad s=a^j/2^b,\qquad j,b\ge0,\quad j+b>0.
$$
Thus $s>0$ is rational and $s\ne1$. Its affine map has fixed
point $u_*=d_0/(1-s)$ different from $c$. Indeed, over the reals
all branches are strictly increasing and all send $c\ne0$ to $c/2$
on a full clock or to zero on the odd clock. Each moves $c$ strictly
in the same direction. A composition also moves $c$, and all data
are rational.

Fix any $B>1$. If two discrepancies in this class occur in $[N,BN]$
at parameters $t_1<t_2$, put $d=t_2-t_1$. Then
$$
 U_r(t_2)-c=s^d(U_r(t_1)-c)+(s^d-1)(c-u_*).
$$
By (4),
$$
 \frac{|s^d-1|_p}{\max(1,|s|_p^d)}=o(1/N).
$$
This contradicts [separation of powers](interpolation.md), (2),
since $1\le d\le BN$. Thus for all large $N$ there are at most
$h$ discrepancies across all classes. The threshold for $N$ can
depend on $B$. The bound $h$ does not.

These indices split the interval into at most $h+1$ runs. By (1),
advancing over a run and one possible discrepancy multiplies the
current index plus one by at most $D+2$. Take $B>(D+2)^{h+1}$
and then take $N$ large. Starting at $N$ these runs cannot reach
the end of the interval. This contradiction rules out (2).

## 5. Windows and meromorphic continuation

For a nonzero fixed window $P(S)v$, its coefficients are bounded
in the $p$-adic norm. The failure of (2) gives a subsequence on
which the norm is at least a positive constant times $n^{-A}$.
Hence its convergence radius is one. A larger centered meromorphic
disc would give an exponentially small window of this window by
[clearing a denominator](interpolation.md). The product of the
two shift polynomials is nonzero, contradicting §4.

Over $\mathbb C$ a fixed window has convergence radius at least
that of the original series $V$. For $P(z)=\sum_{j=0}^d c_j z^j$
its series $W$ satisfies
$$
 z^d W(z)=\left(\sum_{j=0}^d c_j z^{d-j}\right)V(z)-Q(z)
$$
for a polynomial $Q$ accounting for the initial terms. Continuation
through an arc of the original circle would give continuation of
$V$ through a subarc avoiding the finitely many multiplier zeros.
Thus its radius is unchanged and its circle is a natural boundary.

## 6. Powers at the odd returns

The [prefix lemma](prefixes.md) applies to $A(z)=\sum 2^{H_n} z^n$
by §§1–2. Write $C(z)=\sum 2^{H_n}y_n z^n$. The recurrence in §1
gives
$$
 (1-az)C(z)=m+kzA(z). \tag{5}
$$
Hence $C$ and $A$ have the same centered meromorphic radius at every
place, by rational operations in both directions. The quotient at
zero recovering $A$ has a removable singularity there.

At odd $p$ the bounded valuations from §3 show $C$ has convergence
radius one. At $2$ it has radius $2^l$ since $y_n$ is odd. In
particular $1/a$ lies in the latter open disc, so the numerator on
the right in (5) vanishes there in $\mathbb Q_2$. Over $\mathbb C$,
§1 gives convergence radius $1/a$ for $C$. If $u<\log_2 a$, (5)
thus has an uncanceled simple pole at $1/a$ since this is the only
possible singularity of $C$ inside the disc of radius $2^{-u}$.
When $u=\log_2 a$, the circle through $1/a$ is itself a natural
boundary by (5).

For positive $3x+1$ we also have a real identity, including the
equal-radius case. The following counting argument is the one in
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof|the proof of L13865, (7)]],
given here to spell out its use. Among shortcut sites in
$[2^h,2^{h+1})$ the words of $h$ parities are distinct. Two sites
with the same word with $j$ odd bits have $h$th images differing
by $3^j/2^h$ times the original difference, so $2^h$ divides that
difference. Each image is below $3\cdot 3^j$, since on expanding
the recurrence one adds to the starting site at most
$\sum_{i<h}2^i$ before multiplication by $3^j/2^h$.
As the $N_h$ images are distinct positive integers, summing their
square roots gives
$$
 (2/3)N_h^{3/2}\le\sqrt3(1+\sqrt3)^h .
$$
Thus $\sum_h N_h/2^h<\infty$ since $(1+\sqrt3)^2<8$. In particular
$\sum_n1/y_n<\infty$. Now
$$
 2^{H_n}y_n/3^n
  =m\prod_{i<n}(1+1/(3y_i))
  =m+\sum_{i<n} 2^{H_i}/3^{i+1}
$$
has a finite positive limit. This proves convergence at $1/3$ for
$A$ over the reals and positivity of the right side of (5) there.
