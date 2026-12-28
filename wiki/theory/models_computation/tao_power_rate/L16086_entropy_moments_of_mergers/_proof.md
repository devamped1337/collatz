---
name: theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_proof
desc: |
  Compare the two boundary intervals using a strict row
  on finitely many ternary digits. An exact cancellation
  retains the whole contribution of late mergers, including
  at entrances to cycles.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/_index|the moment formula of L16086]].
Write $\theta=\log_2 3$, $e_u(t)=\exp(-u\ln^2 t)$ for
$t\ge1$. We use the following elementary convention about
estimates. If a bound holds with $e_{u'}$ for every
$0<u'<b$, polynomial factors, fixed positive rescalings
of the argument and summation from $ct$ to infinity
for fixed $c>0$ leave a bound $O_u(e_u(t))$ for each
$0<u<b$. Indeed take $u'>u$ and sum on dyadic intervals.
Constants may depend on the chosen exponent.

## 1. The boundary after the minimum

Put $R(y)$ equal to the density of starts visiting $y$
strictly before the earliest minimum at tilt $1/128$.
By [[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof|L15317, proof (4), (6) and (7)]],
$$
 \begin{aligned}
 &\sum_{Tx=y}R(x)=R(y)+\pi(y),\\
 &d(y)=R(y)+m(y)\quad(y\text{ nonperiodic}),\qquad
 d(y)=m(y)\ge R(y)\quad(y\text{ periodic}),\\
 &\frac1Y\sum_{Y<y\le2Y}(YR(y))^p\ll1,\qquad
 \sum_{Y<y\le2Y}\min(m(y),Y^{-1+\xi})\ll Y^{-\delta}
 \end{aligned}                                                \tag{3}
$$
for some $p>1$, $\xi,\delta>0$. In particular
$Ym(y)\ll Y^{-c}$ outside $O(Y^{1-c})$ sites for
some $c>0$. The periodic sites themselves number
$O(Y^{1-c})$, and the support of $\pi$ through $Y$
also has size $O(Y^{1-c})$ by
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof Section 2]].
Positive $\pi(z)$ are comparable with $1/z$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
We decrease positive exponents as needed.

Every component has mass $d_C=\pi(C)$ by L13778 (b).
It contains a site of positive $\pi$ mass. Start after
an odd step, so all sites are units modulo three. Take
the first tilted minimum. Its site is odd since a halving
would decrease the tilted value, and is a minimum on its
own path, so it is in the support by L13778. Thus the
$d_C$ are positive and sum to one. Since
$m(z)\ge\pi(z)$, all sums in (2) on the right are finite
by the support count. Along the path of $z$, the masses
$m(T^i z)$ increase to $d_{C(z)}$ since every other
start in that component eventually joins the path.
Sum the successive drops of $L_n$ of these masses and
average over $z$ of law $\pi$. Each edge contributes
once per visiting start unless it repeats, in which
case its drop is zero. Nonnegativity justifies the
sum and proves (2). Positivity of all component masses
gives the asserted criterion for $H_n$.

Write $f_n(u)=u L_n(u)$ for all $u>0$, $f_n(0)=0$.
Use $s=d-m$ and $a_y=\sum_{Tx=y}s(x)-s(y)$. At a
nonperiodic site the parents' visitor sets partition
the visitor set up to the singleton $y$. All parents
are nonperiodic, so (3) gives $a_y=\pi(y)$ and
$\sum_{Tx=y}m(x)=m(y)-\pi(y)$. At a periodic site
$a_y$ is the sum of $R(x)$ over its off-cycle parents.
Thus $a_y\ge0$, and on each cycle the $a_y$ sum to
the $\pi$ mass of the cycle by (3), since the cycle
parents permute its sites. In both cases direct
subtraction gives
$$
 \begin{aligned}
 E_n(d,y)-E_n(m,y)
 &=\sum_{Tx=y}B_n(x)-B_n(y)-a_y L_n(m(y)),\\
 B_n(x)&=f_n(d(x))-f_n(m(x)).
 \end{aligned}                                                \tag{4}
$$
On a cycle this uses $d=m=d_C$ there. In particular
$\sum_y a_y L_n(m(y))=\sum_y\pi(y)L_n(m(y))$.

We record a tail estimate uniform for $n\le\lambda\ln\ln X$:
$$
                \sum_{y\ge X}a_y L_n(m(y))\ll X^{-c}.           \tag{5}
$$
In an octave of height $Y$ the nonperiodic part of the
$a_y$ has mass $O(Y^{-c})$ by the support and weight
bounds. The periodic part has the same form by Hölder
in (3), since there are only $O(Y^{1-c})$ relevant
parents, all of comparable size. At contributing
nonperiodic sites $m(y)\ge\pi(y)\gg1/y$. Every cycle
site is a unit and has $m(y)=d(y)\gg1/y$ by
[[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof|L16085, proof (3)]],
which includes even targets. Hence $L_n(m(y))\le
(\ln Y+O(1))^n=Y^{o(1)}$ uniformly for $Y\ge X$.
Summing gives (5).

For a function $B$ on sites set
$$
 \mathcal B_X(B)=\sum_{\substack{X\le x<2X\\x\ {\rm even}}} B(x)
       -\sum_{\substack{(2X-1)/3\le x<X\\x\ {\rm odd}}} B(x).
$$
Summing the parent difference in (4) below $X$ gives
exactly this boundary. Thus by (2), (4) and (5),
$$
 \sum_{y<X}E_n(d,y)
   =\mathcal B_X(B_n)-H_n-\sum_{y\ge X}E_n(m,y)+O(X^{-c}).
                                                               \tag{6}
$$
We can replace $B_n$ by $f_n(R)$ here with error $O(X^{-c})$.
Indeed (3) gives
$\sum_{Y<y\le2Y}\min(R(y),m(y))\ll Y^{-\eta}$
for some $\eta>0$. Use the clipped bound where
$R\le Y^{-1+\xi}$ and its $p$th moment on the rest.
Hence the sum of the $q$th powers still saves a power
for $q<1$ close to one by Hölder. On $[0,1]$,
$$
 |f_n(v)-f_n(w)|\le n! C_q^n |v-w|^q
$$
by bounding the derivative by $n! C_q^n u^{q-1}$
and integrating, enlarging $C_q$. For nonperiodic
sites subtract the larger part from $f_n(R+m)$
and use this bound twice on the smaller part.
At periodic sites $B_n=0$ and $R\le m$. This proves
the replacement since $n! C_q^n=X^{o(1)}$.

## 2. A rate for the whole strict row

We need more accuracy than the $1/\ln X$ in the
boundary comparison of L15317. We use tilt $1/16$
for this calculation only. For strict arrivals at $z$
of length $l$ let $D_l(h;z)$ be the count with $h$
odd departures times $3^h2^{-l}$. We show, uniformly
in positive $z$, that
$$
     \sum_h D_l(h;z)=B_z(\mathbb R)+O_u(e_u(l)),\qquad 0<u<b,
                                                               \tag{7}
$$
where $B_z$ is the limiting strict offset measure in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`strict_bands_measure`. In this section $B_z$ always
denotes that measure, distinct from the function in (4).

First, for $t$ steps on any interval of $2^t$ consecutive
positive starts, the joint law of the initial trit and
$(T^t x,J_t(x))$ differs in summed absolute mass by
$O_u(e_u(t))$ from the product of a uniform trit and
the latter pair. Here $J_t$ counts odd departures.
To prove this, let $Y_k=\sum_{i=1}^k3^{i-1}2^{-G_i}$
with the gaps on the card. Given $G_k$ and $Y_k\bmod3^k$,
the expected absolute mass error of the next trit
against uniform is $O_u(e_u(k))$ by
[[theory/g2_divergence/L14005_signed_crossing_rows/_proof|L14005, proof (5)]].
Indeed the sum of absolute errors is bounded by the
square root of three times the sum of their squares.
Take the square root of that estimate and convert its
binary logs to natural logs, choosing its $D$ arbitrarily
close to $2/(2-\theta)$ from above.

Every parity word occurs once in the interval by the
lifting induction of L16085, proof Section 1. At count
$k$ the one positions read from the end starting at
one are the successive gap totals. Their subprobability
is the gap law weighted by $2^{G_k-t}[G_k\le t]$,
at most one and fixed by the conditioning. We have
$$
            T^t x=3^k 2^{-t}x+Y_k,\qquad
            0\le Y_k\le(3/2)^k-1 .
$$
The upper bound puts the ones last. Ignore $k<t/3$
at exponential cost. In the real half-open interval
from $3^k2^{-t}x_0$ of length $3^k$, with $x_0$
the first start, choose the integer congruent to $Y_k$
modulo $3^k$. It is the endpoint except possibly for
starts in the last $2^{-t/3}$ fraction of the block,
up to rounding. With this representative $y$, the trit
$2^t(y-Y_k)/3^k\bmod3$ is a permutation of the extra
trit and gives $x\bmod3$ off the exception. This proves
the comparison after summing over $k$ with a slightly
larger exponent below $b$.

To apply it let $\alpha=(1-1/16)/\theta>1/2$,
$t=\lfloor l/256\rfloor$, $h\le\alpha l+1$ and
$w=3^h2^{-l}\le3\cdot2^{-l/16}$. Strict offsets
are in $[0,8]$. Restrict candidate starts to the
interval $z-wx\in[0,8]$. Temporarily test only the last
$l-t$ strict inequalities, the count and the endpoint.
These are functions of $(T^t x,J_t(x))$. Splitting the
interval into blocks of length $2^t$, with one possible
remainder, shows that restricting $x$ to $2\bmod3$
gives one third of the weighted mass up to
$O_u(e_u(l)+w2^t)$.

Restoring the tests costs exponentially little. At
the first failed inequality read backwards, of length
$r>l-t$, the last $r$ bits contain $\ge\alpha r-O(1)$
ones by `strict_bands_failure`. The final $l-2t$ bits
contain at most $\alpha(l-2t)$ ones by strictness.
Thus a suffix of length $r-l+2t>t$ in the first $2t$
bits has at least $\alpha(r-l+2t)-O(1)$ ones. The union
of those tests has exponentially small fraction on a
full parity period, and the leftover weighted block
costs $O(w2^{2t})$. The unrestricted estimate suffices
also for the failures in a residue class.

Now prepend a step to a strict row of length $l-1$.
A zero gives half the old weight, and a one is possible
on $2\bmod3$ and gives $3/2$ times that weight. Thus
before the new height test the total is the old total
up to $O_u(e_u(l))$ by the trit comparison just proved,
summing over counts. A first failure at length $l$
has the same exponential bound: the candidate offset is
in $[0,9]$ since a one increases the old offset by
$3^{h-1}2^{-l}$ at new count $h$, and $h\le\alpha l+1$.
Use this wider interval for that failure bound. Summing
the resulting differences to the known limit proves (7).

## 3. The comparison on the two intervals

For a forward binary word $w$ of length $l$ with $j$ ones
write $A_w=3^j2^{-l}$ and $D_w=15l/16-\theta j$.
The inverse $I_w(z)$ is obtained by reversing the word,
applying $x\mapsto2x$ or $x\mapsto(2x-1)/3$. It is
admissible on one trit class modulo $3^j$, with Haar
output conditional on that class, by successive inversion.
For positive integral inputs the congruences also ensure
positivity and the prescribed bits. In both sums below
keep only admissible words:
$$
 \begin{aligned}
 B^{[l]}(z)&=\sum_{|w|=l} A_w
      [D_v>0\text{ for every nonempty suffix }v\text{ of }w],\\
 K_h f(z)&=\sum_{|w|=h} A_w f(I_w(z))
      [D_v<0\text{ for every nonempty prefix }v\text{ of }w].
 \end{aligned}
$$
The empty word is allowed. At any two fixed lengths choose
an arbitrarily large integer in the prescribed ternary
class. Strict tests then agree with the homogeneous
suffix tests since $D_v\ne0$ for nonempty $v$ and the
affine offset is bounded at fixed length. By (7)
the two values of $B^{[l]}$ are within the sum of their
error bounds of one another, comparing at that same
integer. Thus $B^{[l]}$ converges uniformly to a bounded
$B$ with error $O_u(e_u(l))$. The operator norm of $K_h$
on Haar $L^1$ is $O(e^{-c h})$: admissibility costs
$3^{-j}$ and the remaining fair-word sum is bounded by
the last prefix test.

Cutting each word at the unique maximum of $D$ on
its prefixes including the empty prefix gives
$$
 \sum_{h=0}^l K_h B^{[l-h]}(z)=
     \sum_{\substack{|w|=l\\ w\ {\rm admissible\ at}\ z}} A_w .
$$
The right side is the density of the image of a Haar
input under a fair affine word. On any fixed number of
trits $j$ it tends to the density $\kappa\,\mathbb E[W
\mid z\bmod3^j]$, by reading the last $j$ ones backwards.
The event of fewer ones has vanishing probability.
The left side converges in first mean by the norm bound.
Hence $\sum_{h\ge0}K_h B=\kappa W$ almost everywhere,
using all finite trit classes. In particular
$$
 G_H=\kappa^{-1}\sum_{h<H}K_h B^{[H]},\qquad
 \|G_H-W\|_1\ll_u e_u(H),                                     \tag{8}
$$
and $G_H$ uses at most $2H$ trits.
We use $\mathbb E W=1/\kappa$ and $\mathbb E W^p<\infty$
for $1<p<2$ from
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof (14) to (17)]].

Take $H=\lfloor(\log_2 X)/100\rfloor$. For either boundary
in $\mathcal B_X$ let $y$ be uniform among its sites.
Outside $O(X^{1-c})$ sites they are nonperiodic, and
the cuts longer than or equal to $H$ cost $O(X^{-c})$
in the sum of visitor densities over the remaining sites.
Indeed use [[theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/_proof|L16085, proof (7)]]
on boundedly many covering octaves at $L=H-1$, and (2)
there, which holds also at even $y$ and nonunits. By
long cuts we mean long suffixes from the cut to the visit.

For each remaining $y$ the shorter suffixes and the length
$H$ strict row at their starting site use precisely the
tests in (8). Here is the uniform margin argument.
Inverting through $2H$ steps leaves sites $x$ with
$x+1\ge (2/3)^{2H}(y+1)$. At length $l\le H$ the
homogeneous tilted ratio is $3^j2^{-15l/16}$. If
close to one, its distance is $\gg 2^{-15l}$ by taking
sixteenth powers and using distinct integers. The
relative affine correction is at most $2^l/x$ by the
affine formula, much smaller than this margin. Thus
all tilt tests agree, including the weak tests on
the suffix leading to $y$. For that suffix $w$ we
have $y/I_w(y)=A_w(1+O(X^{-1/2}))$. By (7) and
the bounded offsets in the strict density formula (2)
of L16085, the strict density at $x=I_w(y)$ times
$\kappa x$ differs from $B^{[H]}(x)$ by
$O_u(e_u(H)+X^{-1/2})$. Consequently the **mean**
absolute error in replacing $y$ times the contribution
of short suffixes to $d(y)$ by $G_H(y)$ is $O_u(e_u(H))$.
Indeed the multiplier $\sum_{h<H}K_h1$ has bounded
mean here by the Haar norm bound and counting periods
of length $3^{2H}$ on either parity.

Couple $y$ to an independent pair $(v,z)$ with $v$
uniform on $[1,2]$ or $[2/3,1]$ respectively, $z$ Haar
ternary. Match each full block of length $2\cdot3^{2H}$
in $Xv$ to the site of the given parity and trit class
in the block. Block probabilities agree up to overall
normalization, with unpaired ends and rounding costing
$O(3^{2H}/X)$ probability. Use any coupling for the
unmatched mass. On matched blocks $G_H(y)=G_H(z)$
and $|y/X-v|\ll 3^{2H}/X$. Remove also sites of
large $ym(y)$ using (3). On the remainder use
$R=d-m$, the short and long comparisons and (8).
The removed part costs a negative power of $X$ by
Hölder applied directly to $XR(y)$ and $W(z)/v$,
using (3) and $1<p<2$ sufficiently small. This gives
$$
          \mathbb E|XR(y)-W(z)/v|\ll_u e_u(\ln X).
                                                               \tag{9}
$$
This use of the pre-minimum density at tilt $1/128$
does not identify it with a pre-minimum density at
tilt $1/16$.

## 4. Growing moment orders

Write $l=\ln\ln X$ and choose $a+\lambda<u<b$.
On $X^{-2}\le t\le X^2$ we have
$$
       |f_n'(t)|\le \exp(\lambda l^2+O_\lambda(l))
                  \qquad(1\le n\le\lambda l).
$$
Clamp the argument of $f_n$ to this interval. Below it
the discarded supremum is at most $2X^{-2}(2\ln X)^n$
for large $X$, by monotonicity. Above it use
$|f_n(t)|\le n!\epsilon^{-n} t^{1+\epsilon}$
for fixed $0<\epsilon<p-1$, and the same upper bound
at the clamped endpoint. Under either argument $R(y)$
or $W/(Xv)$ the expected error from both discarded ranges,
even multiplied by $X$, saves a power of $X$ by the
bounded scaled $p$th moments. Apply (9) to the clamped
test. After multiplication by $X$ the error is
$O_{a,\lambda}(e_a(\ln X))$. There are $X/2+O(1)$
even sites and $X/6+O(1)$ odd sites. The $O(1)$ errors
cost $X^{-1+o(1)}$ by the same derivative and moment
bounds. Therefore
$$
             \mathcal B_X(f_n(R))=P_n(X)+O_{a,\lambda}(e_a(\ln X)).
$$
Together with (6) and its replacement this proves (1).
For $n=1$ the coefficient of $\ln X$ in $P_1$ is
$\tfrac12(\ln2-\ln(3/2))\mathbb E W=1$, as claimed.
