---
name: theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison
desc: |
  At most sites in an octave every long path has small reciprocal
  mass outside its last short segment. The same finite trit tests
  approximate the supremum, the variation, and every late row.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/integer_comparison

***

We finish [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_index|L15434]]. The numbered estimates
refer to the [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/_proof|positive loss calculation]]
and the [[theory/models_computation/tao_power_rate/L15434_peaks_and_tails_of_positive_gap_sums/haar_tail|two Haar variables]].
Write $\operatorname{Var}_{n\ge l} a_n=
\sum_{n\ge l}|a_{n+1}-a_n|$. An exponent denoted by $\delta$
may decrease between estimates. Every exceptional set below is
common to the stated range of depths.

## 1. A uniform path estimate

Fix a small $b>0$ and let $N=\lfloor b\log_2 X\rfloor$.
For some $\delta>0$, outside $O(X^{1-\delta})$ integers
$y\in(X,2X]$, for **every** $j\ge N$ and $T^j x=y$ we have
$$
          x>X^{1+\delta},\qquad
          \sum_{i=0}^{j-N}\frac1{T^i x}\ll X^{-1-\delta}.
 \tag{21}
$$
In particular such a $y$ cannot be periodic.

To prove the size assertion choose $Z=X^{1+\delta_0}$ for
small enough $\delta_0>0$. Both the size of $T^N[1,Z]$
on integer starts and the number of $x\le Z$ with
$T^Nx>Z$ are $O(X^{1-2\delta_0})$. Indeed starts with
more than $3N/5$ odd bits cost $O(Z e^{-cN}+2^N)$ by the
parity bijection. The other images are at most
$3^{3N/5}2^{-N}(Z+2^N)$ by
[[theory/models_computation/tao_power_rate/L15433_two_bias_thresholds_at_a_fixed_target/_proof|L15433 (1)]]. Use $3^3<2^5$ and fix
$\delta_0$ after $b$.

Remove all images of $[1,Z]$ at distances $N$ through
$2N$, costing $O(N X^{1-2\delta_0})$ since further
iteration cannot increase the size of the image. If a
remaining $y$ has a predecessor at most $Z$ at distance
at least $N$, choose the nearest such predecessor $x$.
Its distance is larger than $2N$, so $T^Nx>Z$. Its first
positive return to $[1,Z]$ must be less than $N$ steps
before $y$, by minimality. Such a return exists since $y$
itself lies below $Z$. Each of the exceptional $x$ therefore
costs at most $N$ endpoints. This proves the first assertion
with exponent $\delta_0$ outside $O(X^{1-\delta_0})$ sites.

Repeat that size argument on dyadic intervals $(D,2D]$
above $Z/2$, with lengths $\lfloor b\log_2 D\rfloor$.
On a single path all good visits in each interval lie in
a time span shorter than this length, by using the earlier
one as predecessor of the later one. Their reciprocal sum
over these intervals is $O((\ln Z)/Z)$. Each bad site in
these intervals can reach at most $N$ good endpoints in
$(X,2X]$ by the same time span argument. A path to a good
endpoint cannot repeat a site. Thus the sum over good
endpoints of the worst remaining reciprocal sum on any
one path is at most
$$
      N\sum_{D\ge Z/2,\ {\rm dyadic}}O(D^{-\delta_0})
                \ll N Z^{-\delta_0}.
$$
All sites at distance at least $N$ exceed $Z$ by the size
assertion. Markov's inequality with a sufficiently smaller
$\delta>0$ proves (21).

## 2. All late columns at one ordinary site

Set $J=\lfloor\epsilon\log_2 X\rfloor$ with a sufficiently
small fixed $\epsilon>0$. Uniformly on every interval
$(D,2D]$, $X^{1/2}\le D\le X^2$, outside $O(D^{1-\delta})$
integers $v$ we have
$$
 \sup_{n\ge2J}|R_n(v)-G_J(v)|
       +\operatorname{Var}_{n\ge2J} R_n(v)
       \ll_A (1+J)^{-A} G_J(v)+D^{-\delta}
 \tag{22}
$$
for every fixed $A>0$. Here even $v$ are allowed. Use the
size assertion of (21) at scale $D$ with length $J$. The
proof is uniform as $J/\log_2 D$ stays between two positive
constants depending on $\epsilon$.

For each nonperiodic $v$ apply (14) and cut every word at
the last minimum in reverse time of the **actual** heights
(16), including time zero. This gives a sum over words
$w$ whose last height is at most every earlier one. Each
contributes
$$
                   B_w C_{n-j(w)}(1/2,I(w,v))
$$
with the ordinary strict column of L15433 (10). The formula
works at both parities by (14). The column is zero at negative
depth and has bounded variation including the initial jump.
For $|w|\le J$ the tests coincide with $\mathcal W$ of
(17) by (16), since $v\ge X^{1/2}$. Also
$I(w,v)\ge v/2^J$ since $Tx\le2x$. Choose $\epsilon$ small
enough to use the comparison with $K_J^0$ after (16) at all
these arguments. At a nonunit the column vanishes at positive
depth. Otherwise $n-j(w)\ge J$ gives error and tail variation
$O_A((1+J)^{-A})$ by L15433 (10) and (15) relative to
$K_J^0(I(w,v))\gg1$. Thus the short part satisfies (22).

For a longer word put $u=I(w,v)$, $l=|w|$. The good sites of
the size assertion have $u>D^{1+\delta_0}$ for some
$\delta_0>0$. The minimum test gives
$$
       2^{\sigma i}T^iu\ge u\quad(0\le i\le l),
       \qquad l\ge16\log_2(u/v),\qquad B_w\le v/u .
$$
For $u\in(R,2R]$ with $R>D^{1+\delta_0}/2$ we have
$i=\min(l,\lfloor\log_2 R\rfloor)\gg_\epsilon\log R$.
Combining the test with $T^iu\le3^{J_i(u)}2^{-i}(u+2^i)$
forces $J_i(u)\ge(1-\sigma)i/\theta-O(1)$. The parity
bijection and the binomial tail summed over possible $i$
therefore give $O(R^{1-\delta_1})$ such $u$ for some
$\delta_1>0$. Each one can visit at most $J$ good
endpoints by the time span argument of Section 1,
each at just one date. Summing $1/u$ over the long words
and all good endpoints costs $O(J D^{-\delta_1})$ by
dyadic summation. Consequently except for $O(D^{1-\delta})$
endpoints their sum of $B_w$ is $O(D^{-\delta})$, by
Markov with $\delta$ small. The uniform bound on the
columns and their variation proves (22).

## 3. Approximation at the scale of the real offset

After fixing $\epsilon$ choose $b$ sufficiently small for
$N=\lfloor b\log_2 X\rfloor$. Use
$$
     \widehat M(z)=
          \sum_{|w|=N}B_wY_w G_J(I(w,z)).
 \tag{23}
$$
This is a nonnegative function of at most $2J+N$ trits.
For Haar $z$, (18) applies at all its inverse arguments
outside a set of probability $O(2^N e^{-c_1 J})$. Since
$Y_w\le (3/2)^N$, $B_w\le(3/2)^N$, even the sum of additive
errors saves a power if $b$ is small enough. Apply (19)
with $q=3/4$ and Markov. We get for some $\delta>0$,
outside a set of probability $O(X^{-\delta})$,
$$
             |M-\widehat M|
          \ll_A (1+J)^{-A}\widehat M+X^{-\delta}.
 \tag{24}
$$

For positive odd $y\in(X,2X]$ use (22) at $y$ itself and at
every legal $I(w,y)$ through length $N$, including those
shorter than $N$. These inverse arguments lie between
$X/2^N$ and $2^{N+1}X$. Each inverse is injective on its
domain. For the exponent $\delta_1$ of (22) the total
number of excluded $y$ is at most
$O((N+1)4^N X^{1-\delta_1/2})$ by a union over words and
dyadic intervals. Take $b$ small enough to save a power
here and to absorb $2^{O(N)}$ in the summed additive errors
of (22). In what follows the factors multiplying these
errors are at most $O(2^{4N})$, using $B_w,Y_w\le(3/2)^N$
or $y/I(w,y)\le2^N$.

Also impose (21) at length $N$. For any small fixed
$\rho>0$ we may assume
$$
      \sup_{n\ge2J}R_n(y)+y\lambda_y\ll X^\rho
 \tag{25}
$$
after a further exceptional set of size $O(X^{1-\delta})$.
Indeed $G_J$ has bounded Haar mean by (17). Its mean on
these odds is bounded since $3^{2J}\le X^{1/2}$ for small
$\epsilon$ and each trit class has relative frequency
$3^{-2J}+O(1/X)$. Use Markov, (22) at $y$, and (5).
The estimates for $\rho$ below use the exponents in (21)
and (22) **before** this further exclusion.

Suppose $n\ge n_0(y)$ as in (13). Then $n\ge\log_3(X/2)$,
so $n-N\ge2J$ by the choices of $\epsilon,b$. In (1) the
mass at $y$ before restricting duration, multiplied by $y^2$,
is the sum over compatible gap words of
$$
             3^n2^{-H_n}\frac{Y_n}{1-Y_n/y}.
$$
The last $N$ shortcuts give a reverse bit word $w$. By (21)
on each such path
$$
      0\le Y_n-Y_w\ll y X^{-1-\delta}\ll X^{-\delta}.
 \tag{26}
$$
Indeed the offset from the earlier path is multiplied by
$B_w$ and is at most $y$ times one minus the product of the
$b(u)$ on those earlier odd departures. Sum their reciprocals
using (21). Since $Y_w\le(3/2)^N-1$, replacing
$Y_n/(1-Y_n/y)$ by $Y_w$ therefore costs $O(X^{-\delta'})$
per unit mass for some $\delta'>0$, taking $b$ small.
By (25) with $\rho<\delta'$ the total cost saves a power.

The sum of $3^n2^{-H_n}$ at a given $w$ is exactly
$B_w R_{n-j(w)}(I(w,y))$. This follows from (14) since
there are still positive counts left after those $N$ bits
and appending zeros preserves the first $N$ bits. Thus by
(22) and positivity, outside a common set of $O(X^{1-\delta})$
sites, simultaneously over $n\ge n_0(y)$,
$$
       |y^2 D_n(y)-\widehat M(y)|
              \ll_A (1+J)^{-A}\widehat M(y)+X^{-\delta}.
 \tag{27}
$$
The same estimate holds for $y^2D_\infty(y)$ by (12).
The duration error in (13), after multiplication by $y^2$
and summation from $n_0(y)$, is $O(X^{-\delta})$ by (25)
with sufficiently small $\rho$. This proves (27) for $k_n$
in that range and for the supremum since earlier terms
vanish.

## 4. Variation after the first possible term

In (4) at a good endpoint $y$, separate the ancestors $u$
at shortcut distance less than $N$. For such $u$ the number
of odd returns $r'$ is at most $N$, and $n_0(y)-r'\ge2J$.
Thus a nonunit contributes nothing in the range of (27).
On a unit, (22) and its limit imply
$$
  \operatorname{Var}_{i\ge 2J} R_i(u)
           \ll_A (1+J)^{-A} R_+(u)+X^{-\delta_1/2}.
$$
Here the exponent still comes from (22). Summing with the
factor $1/(u(3u+1))$ and using (12), the contribution of
these ancestors to $\operatorname{Var}_{n\ge n_0} D_n(y)$
is at most
$$
         O_A((1+J)^{-A}D_\infty(y))+O(X^{-2-\delta}),
$$
since there are at most $2^{N+1}$ such ancestors and
$y/u\le2^N$.

For more distant ancestors apply (21) to the finite-subset
average of (10) to obtain
$$
       \sum_{\substack{u\in V(y)\\\text{distance}\ \ge N}}
                   \lambda_u/u\ll X^{-1-\delta}\lambda_y .
$$
Use (11) for the unit terms. A nonunit affects this range
only at depth $r'\ge n_0(y)$, so $Su$ still has shortcut
distance at least $n_0(y)-1\ge N$. Charge it to this image
by (7) and L14132 as in the proof of (12). By (25), making
$\rho$ smaller if necessary, the resulting variation is
$O(X^{-2-\delta'})$. The duration restriction adds another
power-saving error of the same form by (13).
Consequently $y^2\operatorname{Var}_{n\ge n_0} k_n(y)$ is
$O_A((1+J)^{-A}y^2D_\infty(y)+X^{-\delta'})$. The jump from
zero at $n_0$ differs from $D_\infty$ by at most this tail
variation before scaling. Thus (27) holds also for the
full variation after scaling.

On odd units $y^2D_\infty(y)\gg1$ by retaining a unit
parent of size $\ll y$ in (12) and using (5). At nonunits
all these terms vanish. Therefore on the good sites all
the positive quantities in (27), including the scaled
variation and supremum, agree with $y^2 D_\infty(y)$ to
relative error $O_A((1+J)^{-A})$.

## 5. Testing the later state

For the positive observations in (27) use the common
function $\widehat M$ and the Haar variable $F=M$. For
$R_+(y)^2$ use $G_J^2$ and $F=R^2$ by (18) and (22).
This last comparison works also for $(cy\lambda_y)^2$,
since on the good sites
$$
  0\le cy\lambda_y-R_+(y)=yD_\infty(y)
       \ll y\lambda_y^2\ll X^{-1+2\rho}
$$
by (12), the variation bound and (25). Squaring preserves
a rapid relative error and an additive power saving, by
$2uv\le t u^2+v^2/t$ with $t=(1+J)^{-A}$.
Thus in every case the same nonnegative function $F_X$ of
at most $2J+N$ trits approximates the ordinary observation
$Z$ and $F$ on their respective spaces to error
$$
       O_A((1+J)^{-A} F_X+X^{-\delta})
 \tag{28}
$$
outside exceptional fractions $O(X^{-\delta})$.

Use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with exponent $4$ and time at least $(\log_2 D)/20$ for
a progression with $D$ indices. Choose $\epsilon$ sufficiently
small for its modulus range, then $b$ as above. We may sample
all the odds of the octave or restrict to an interval there
of length at least $X^{1-\eta}$ and an initial word of length
$l\le\eta\log_2 X$ beginning with one. This means a progression
of step $2^l$ by the parity bijection, with step two if no
word is prescribed. Choose $\eta>0$ small after all the
preceding exponents. Then $D\gg X^{1-2\eta}$, and the
exceptional fractions remain $O(X^{-\delta'})$ since they
increase by at most $O(X^{2\eta})$. The step times
$Q=3^{2J+N}$ lies within the small power of $D$ required
in L13897 and the time $t=\lfloor(\log_2 X)/10\rfloor$
meets the lower bound. Each trit class is a single index
class modulo $Q$.

Let $f$ be any real test of absolute value at most one
of $(T^t y,J_t(y))$. For a nonnegative function $g$ of
the indicated trits, L13897 applied **in each class** and
the relative frequency error $O(Q/D)$ give
$$
 \left|\mathbb E(fg)-\mathbb E f\,\mathbb E_m g\right|
      \ll ((\ln X)^{-4}+Q/D)\,\mathbb E_m g .
 \tag{29}
$$
The left expectation and $\mathbb E f$ use the actual
ordinary sample. Choose $a>0$ last, strictly below the
remaining exceptional exponents.

For $s\to\infty$, $s\le X^a$, the Haar version of (28)
with $A=4$ gives
$\mathbb E_m\min(F_X,s)=\mathbb E_m\min(F,s)+o(1)$.
Indeed the exceptional cost is $O(sX^{-\delta})$ and
on the rest the relative error multiplies at most a constant
times the clipped mean, $O(1+\ln s)$ by (20). For indicators
the error after multiplication by $s$ is also $o(1)$.
Use the exceptions and a strip between thresholds
$s(1\pm O((1+J)^{-4}))+O(X^{-\delta})$ in the Haar
variable. The strip has probability $o(1/s)$ by (20).

Apply (29) with $g=\min(F_X,s)$ or $g=[F_X>s]$.
For the first, (28) in the ordinary sample costs $o(1)$
by the same clipped estimate with $f=1$. For the second
the ordinary strip in $F_X$ costs $o(1/s)$ by (29) with
$f=1$ at both endpoints and the Haar estimate just
proved. This controls the errors also with signed $f$.
Combining with (20) proves both formulas of L15434.

On the full octave, membership in a fixed component is
determined by the endpoint at time $t$. So is a visit
to a fixed odd unit $w$ for large $X$, since earlier
values are at least $X/2^t>w$. Such an event has probability
bounded below by L14132 and equality of the full and
relative odd visitor densities. Divide the formulas by
the actual probability to get the conditional assertions.
