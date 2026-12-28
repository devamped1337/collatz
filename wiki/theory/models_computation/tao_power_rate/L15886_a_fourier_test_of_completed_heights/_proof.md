---
name: theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_proof
desc: |
  Separate the two parities in the height count. A
  difference of geometric gap laws gives a derivative
  of a Gaussian, with the next term averaging to zero.
  Refine the starting class through the last counted bit
  before comparing primes and integers.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_index|L15886]].
We first derive the signed height estimate on all positive
integers using odd residue comparison and two bounds for
escaping starts. The prime assumptions enter only in §6.

## 1. Grouping by completed height

The finite shortcut height $2^n3^{-J_n(x)}T^n x$ starts at
$x$. On leaving an odd site $y$ it gains a factor
$1+1/(3y)$ and on leaving an even site it stays fixed.
There are infinitely many odd departures. A repeated
site gives a periodic tail and infinite $Q$. Otherwise
the sites tend to infinity and
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|the reciprocal sum in L14150]]
is below $200$, so $x\le Q(x)\le Cx$ with $C=\exp(200/3)$.
For every $n$,
$$
           Q(x)=2^n3^{-J_n(x)}Q(T^n x) .                       \tag{4}
$$

Set $\chi(x)=3[x\equiv2\bmod3]-1$ and for finite attained
heights $r$ put
$$
 a(r)=\frac1r\sum_{Q(x)=r}\chi(x),\qquad
 E(v)=e^{-v}\sum_{Q(x)\le e^v}\chi(x)
     =\sum_r a(r)e^{\ln r-v}[v\ge\ln r].
$$
For each $M>0$,
$$
             \sum_r |a(r)|(1+\ln r)^M<\infty.                 \tag{5}
$$
Indeed, on $2^p\le x<2^{p+1}$ group by $(T^p x,J_p(x))$.
On these groups $Q$ is constant by (4).
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with modulus three bounds the sum over groups of the
absolute sums of $\chi$ by $O_A(2^p(1+p)^{-A})$ for
each fixed $A>0$. This follows by subtracting the product
law, against which the mask has mean zero. Finite $r$ in
the block satisfy $2^p\le r<C2^{p+1}$. Divide by $r$,
take $A>M+2$, and sum the bounds before joining equal
heights from different blocks.

The same argument on odd $z$ in a block uses step two,
writing $z=2n-1$, and any mean-zero mask modulo three.
In particular it proves convergence of $B(k)$ uniformly in
$k$ and bounds the variation of the resulting signed atoms
at $\log_2 Q(z)$ modulo one. Group the coefficients within
each block before taking variation. For integral $k$,
$$
 \sum_r a(r)e(-k\log_2 r)=2B(k).                              \tag{6}
$$
In fact $x=2^m z$ with odd $z$ gives $Q(x)=2^m Q(z)$ and
$\sum_{m\ge0}2^{-m}\chi(2^m z)=2((z\bmod3)-1)$ by summing
the two alternating residues. This regrouping is justified
by the odd block bounds for $\chi(2^m z)$, uniform in $m$,
times $2^{-m}$. An odd block of index $p$ contributes to
the all-integer block of index $p+m$.

The function $E$ vanishes on $v<0$, has bounded variation,
and is $O_M((1+v)^{-M})$ for $v\ge0$ by (5), splitting at
$\ln r=v/2$. Thus
$$
 E_i^*(w)=\sum_{h\in\mathbb Z}(w-Lh)^i E(w-Lh)
                    \qquad(i=0,1)
$$
converges uniformly on compact intervals, with factor one
for $i=0$. Both functions are bounded, $L$-periodic, and
Riemann integrable on a period. In particular, by integrating
each exponential from $\ln r$ to infinity and using (6),
$$
 \int_0^1 E_0^*(w+Lt)e(-kt)\,dt
      =\frac{2B(k)e(k w/L)}{L(1+i t_k)} .                     \tag{7}
$$

## 2. Renewal by the dates of odd steps

Write
$$
 H(v)=e^{-v}\#\{x\ge1:Q(x)\le e^v\},\qquad
 D(v)=H(v)-H(v-L)=e^{-v}\sum_{Q(x)\le e^v}(-1)^{x+1}.
$$
The last equality uses doubling. Odd starts correspond
bijectively to $y\equiv2\bmod3$ by $x=(2y-1)/3$,
with $Q(x)=2Q(y)/3$. Thus
$$
       H(v)=\tfrac12H(v-L)+\tfrac12(H+E)(v+\ln3-L).
$$
Expand the even term repeatedly. This averages $H+E$ at
$v+\ln3-Lg$ with $\Pr(g=h)=2^{-h}$ for $h\ge1$.
Iterate on $H$, using independent copies of $g$. Their
$j$-fold sum has law $p_j(h)=2^{-h}\binom{h-1}{j-1}$ for
$h\ge j$, zero otherwise. Hence
$$
 \begin{aligned}
 H(v)&=\sum_{j\ge1}\sum_{h\in\mathbb Z}p_j(h)E(v+j\ln3-Lh),\\
 D(v)&=\sum_{j\ge1}\sum_{h\in\mathbb Z}
             (p_j(h)-p_j(h-1))E(v+j\ln3-Lh).
 \end{aligned}                                                 \tag{8}
$$
Indeed $0\le H\le1$ and $H,E$ vanish at negative arguments.
For $j>C_1(1+|v|)$ with sufficiently large $C_1$, a
nonzero term needs a gap average below two by a fixed
amount since $\theta<2$. This has probability exponentially
small in $j$ by $\mathbb E\exp(tg)=e^t/(2-e^t)$ near zero.
This removes the remainder and gives absolute convergence.

## 3. The expansion on one octave

Take a real $U$ tending to infinity, $v=U+\beta$,
$0\le\beta\le L$. Use
$$
 \begin{gathered}
 J=U/d,\quad A=-d/L,\quad z=(j-J)/\sqrt J,\quad
 G(j)=\frac{\exp(-A^2z^2/4)}{\sqrt{4\pi J}},\\
 y=v+j\ln3-Lh,\quad w=(\beta-y)/L,\quad
 r=h-2j=A z\sqrt J+w.
 \end{gathered}
$$
In (8) restrict to $|z|\le\ln U$ and $0\le y\le U^{1/12}$
with error smaller than every inverse power of $U$.
First discard $j>C_2U$ as above and large $y$ by the
decay of $E$. Outside the remaining central range
$|h-2j|\gg\sqrt U\ln U$. Apply
$\mathbb E\exp(t(g-2))\le\exp(C_3t^2)$ at
$t=\pm c_1(\ln U)/\sqrt U$ for sufficiently small $c_1>0$,
also allowing a unit shift of $h$.

On the indicated window Stirling's formula gives
$$
 \begin{aligned}
 p_j(h)&=\frac jh 2^{-h}\binom hj\\
   &=\frac{e^{-r^2/(4j)}}{\sqrt{4\pi j}}
       \left(1-\frac{3r}{4j}+\frac{r^3}{8j^2}
          +O\left(\frac{1+|r/\sqrt j|^8}{j}\right)\right)\\
   &=G(j)\left(1+\frac{P(z,w)}{\sqrt J}
          +O\left(\frac{(1+|z|+y)^{12}}{J}\right)\right),\\
 P(z,w)&=-\frac z2+\frac{A^2z^3}4-\frac{Azw}2
                   -\frac{3Az}4+\frac{A^3z^3}8 .
 \end{aligned}
$$
Indeed the binomial probability has leading factor
$\sqrt{2/(\pi h)}\exp(-r^2/(2h))$ with relative error
$O((1+|r/\sqrt j|^4)/j)$ by expansion about $j/h=1/2$.
Expand first at $h=2j$ and then at $j=J$ using the
formula for $r$. The exponent corrections are uniformly
$o(1)$ on the window. Since the exact difference divided
by $p_j(h)$ is $-(r+1)/(h-1)$ there,
$$
 \begin{aligned}
 p_j(h)-p_j(h-1)
   &=G(j)\left(-\frac{Az}{2\sqrt J}+\frac{W(z,w)}J
             +O\left(\frac{(1+|z|+y)^{16}}{J^{3/2}}\right)\right),\\
 W(z,w)&=-\frac{w+1}2+\frac{A(2+A)z^2}4-\frac{Az}2 P(z,w).
 \end{aligned}                                                 \tag{9}
$$
The summed errors after multiplication by $E(y)$ are
$O(J^{-1})$ for $H$ and $O(J^{-3/2})$ for $D$.
Indeed the absolute period sums with any fixed polynomial
weight in $y$ are bounded, as are the Gaussian moments.
The same bounds with higher powers and the Gaussian tail
allow all displayed main terms to extend over $j,h\in
\mathbb Z$ at negligible cost.

For each polynomial $p$ and bounded Riemann integrable
$L$-periodic $F$, uniformly in $v$,
$$
 \sum_{j\in\mathbb Z}G(j)p(z)F(v+j\ln3)
   =\frac{L}{d}\mathbb E[p(Z)]\int_0^1 F(Lt)\,dt+o(1),
 \qquad Z\sim N(0,2/A^2).
$$
The zero frequency follows by Riemann sums. At each
nonzero frequency the geometric partial sums are bounded
since $\theta$ is irrational. Summation by parts uses
the $O(J^{-1/2})$ total variation of the sampled weights.
This also works with $|p|$. Approximate continuous tests
by trigonometric polynomials, then bound the error for
Riemann integrable tests using continuous upper and lower
approximations of arbitrarily small integral difference.

Consequently (7) and the leading term for $H$ give
$H(v)\to2B(0)/d$. If the invariant set of escaping starts
is nonempty it has positive natural density by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
Its members through $e^v/C$ are counted in $H(v)$, so
$B(0)>0$ in that case.

In (9) the constant and linear coefficients of $w$ in
$W$ each have Gaussian mean zero. Substitute $2/A^2$
and $12/A^4$ for $z^2$ and $z^4$. Since $w=(\beta-y)/L$,
the averaging just proved, applied to $E_0^*$ and $E_1^*$,
makes this whole term $o(1/J)$ uniformly in $\beta$.
Thus, uniformly on $0\le t\le1$,
$$
 \begin{aligned}
 D(U+Lt)&=D_U^*(t)+o(1/U),\\
 D_U^*(t)&=-\frac{A}{2\sqrt J}\sum_{j\in\mathbb Z}
                 G(j)zE_0^*(U+Lt+j\ln3).
 \end{aligned}                                                 \tag{10}
$$
This is a periodic approximation even at ties. All sums
retain the weak inequalities in $E$.

## 4. The signed coefficient

For real $\alpha$, periodizing the Gaussian gives
$$
 \sum_j G(j)e(j\alpha)=\frac Ld\sum_{m\in\mathbb Z}
        \exp\left(-\frac{4\pi^2J}{A^2}(\alpha-m)^2\right)
        e((\alpha-m)J).
$$
Indeed periodize $G(x)e(x\alpha)$ with period one and
evaluate its absolutely convergent Fourier series at zero.
Its coefficients are the Gaussian integrals on the right.
Apply $((2\pi i)^{-1}\partial_\alpha-J)/\sqrt J$.
This inserts $z$ on the left and multiplies each term
on the right by $4\pi i\sqrt J(\alpha-m)/A^2$.
All derivative series converge locally uniformly.
Using (7) at $\alpha=k\theta$ in this calculation gives
$$
 \begin{aligned}
 \int_0^1 D_U^*(t)e(-kt)\,dt
   &=\frac{4\pi i L}{d^2}\frac{B(k)}{1+i t_k}
       \sum_{m\in\mathbb Z}\rho_m
       \exp\left(-\frac{4\pi^2L^2U}{d^3}\rho_m^2\right)
       e(kU/L+\rho_m J),\\
 \rho_m&=k\theta-m .
 \end{aligned}                                                 \tag{11}
$$
Retaining only the nearest integer costs $O(e^{-c_2 U})$
uniformly in integral $k$ by $|B(k)|\ll1$ and the Gaussian
tail from distance $1/2$.

## 5. Removing the prescribed class

Write $f_u(r)=(e^u/r)^{1+i t_k}$ on $e^u<r\le2e^u$
and zero elsewhere, including infinity. For the integer
sample we claim
$$
 \mathbb E Z_k=\frac{\sqrt s}{2e^u}
       \sum_{x\le2e^u}(-1)^{x+1}f_u(Q(x))+o(1).               \tag{12}
$$

A length $m$ departure word corresponds to one class
modulo $2^m$. Indeed on such a class with count $i$,
$T^m x=3^i2^{-m}x+c$ with $0\le c\le3^m$ by iteration.
The two lifts differ by $3^i$ at date $m$, giving
opposite next bits and proving the correspondence by
induction. The first $h$ bits are fixed by $a$. For
each of the $2^s$ following words there is exactly one
refinement modulo $W$, since $3^\ell$ is odd. Weighing
these words uniformly costs exponentially little in $V$,
even for a factor $\sqrt s$, by rounding at the endpoints
since $W=2^{h+s}3^\ell$.

For a following word with $i$ ones, compare the image
after $h+s$ steps to that after $s$ steps on the same
word from unrestricted integers through $2e^u$. Each
image ranges over a progression in an interval of length
$$
                 D=2e^u 3^i2^{-s}.
$$
The respective steps are $3^{j+\ell+i}$ and $3^i$, with
left endpoints in $[0,3^{h+s}]$. In both cases (4) gives
the same remaining test
$f_u(2^s3^{-i}Q(y))$ on the image $y$, since
$e^u=3^j2^{-h}e^V$. Translating the ambient interval
back to $(0,D]$ while keeping the class changes a bounded
average by $O((3^{h+s}+3^{j+\ell+i})/D)$, exponentially
small for small $\sigma$.

Apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step one, saving exponent two, and time at least
$\tfrac14\log_2\lfloor D\rfloor$. Choose $\sigma<10^{-6}$
small enough after its exponent $\delta$ is fixed that
$3^{2s+\ell}\le\lfloor D\rfloor^\delta$ eventually, using
$\ln D\ge V/2$ and $\ell=o(V)$. By (4) the delayed pair
determines the remaining test. Both averages therefore
differ by $O(V^{-2})$ from the unrestricted average on
$(0,D]$, which depends on the word only through $i$.

In the unrestricted experiment through $2e^u$ the $s$-bit
words also have uniform weights up to exponentially small
total error. Conditional on $i$ ones among fair words,
the mean first sign $(-1)^{x+1}$ is $(2i-s)/s$. Multiplying
by $\sqrt s$ gives exactly the count factor in the original
sample. The accumulated comparison error is $O(\sqrt s V^{-2})$
plus an exponentially small term. Replacing the size of
the unrestricted interval by $2e^u$ now gives (12).

## 6. Prime transfer

On each retained octave $(X,2X]$ of the statement use (3).
For $\ell=0$ we first justify it. Here $h+s\le2\sigma V
\le10^{-5}\log_2 X$ by the choice of $\sigma$.
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402 (1)]]
with one class modulo $2^{h+s}$, one unshifted row, and
the late pair alone gives the required conditional law.
This uses both hypotheses of that comparison. Its (D)
on $(X,2X]$ gives the prime count on removing proper
prime powers of total weight $O(\sqrt X\ln^2 X)$ and
using $\ln p=\ln X+O(1)$. This error is negligible
relative to $X/\varphi(W)$.

On the octave the $2^s$ refinements over $a$ have relative
weights $(1+o(1))2^{-s}$ for primes and for integers by
(3) and rounding. The count factor is constant in each.
Its fair second moment is one, since $i$ has law
$\operatorname{Bin}(s,1/2)$. Thus its fair absolute first
moment is at most one. The remaining test $f_V(Q(x))$ is
bounded by one and determined by the late pair by (4).
Both the relative weight errors and the conditional test
errors therefore cost $o(1)$ in total. This argument also
bounds the absolute mean on every retained octave uniformly.

The omitted starts lie below $2\exp(V/2)$. Relative to
the prime or integer count already on the top octave,
even their number times $\sqrt s$ is exponentially small,
since the original modulus is at most $2^s3^\ell$.
For any fixed number of top octaves the prime counts in
the original class are asymptotic to their lengths divided
by $\varphi(2^h3^\ell)V$. This follows by summing (3)
and using $\ln X=V+O(1)$ there. The remaining retained
octaves have a geometric tail relative to the top count
since $\ln X\ge V/2$. Integer counts have the same
normalized length weights up to vanishing total error.
Using the uniform absolute means gives (12) also on primes.

## 7. Recovering the test

The signed cumulative count through $e^v$ is $e^v D(v)$
including its jump. Since $Q(x)\ge x$, integration by
parts over $(u,u+L]$ gives exactly
$$
 \begin{aligned}
 e^{-u}\sum_{x\le2e^u}(-1)^{x+1}f_u(Q(x))
   &=D(u+L)-D(u)\\
   &\quad +(1+i t_k)L\int_0^1D(u+Lt)e(-kt)\,dt .
 \end{aligned}
$$
The endpoint difference is $o(1/u)$ by (10). Inserting
(10) and (11) at $U=u$ into (12) costs
$\sqrt s(1+|k|)o(1/u)=o(1)$ since $u\asymp V$ and
$k=O(\sqrt V)$. The factor $1+i t_k$ cancels, proving
(1) with the nearest integer term.

On escape $B(0)>0$. There is an integer $R$ independent
of $n\ge1$ such that some $1\le b\le R$ satisfies
$|B(bn)|\ge B(0)/2$. Keep finitely many grouped atoms
of §1 with variation of the tail below $B(0)/8$. For
their phases $\alpha_1,\ldots,\alpha_m$, place the points
$r n(\alpha_1,\ldots,\alpha_m)$ modulo one for
$0\le r\le M^m$ into the $M^m$ equal cubes of side $1/M$.
Two lie together, and the difference $b$ of their indices
makes all corresponding characters within $2\pi/M$ of one.
Fix $M$ large enough that this costs at most $B(0)/4$
on the retained variation and take $R=M^m$.

Apply this with $n=q_-$. The error of the preceding
convergent in numerator units lies between $1/(q+q_-)$
and $1/q$ by the continued fraction formula. For bounded
$b$ and large $q$ there is no wrap, so
$1/(2q)<|\xi|\le R/q$. Thus $\sqrt s|\xi|$ and the
Gaussian factor in (1) are bounded below by positive
constants uniformly in the classes. The same $b$ works
throughout, and (1) has uniform error over the finite
list of multiples. This proves (2).

Finally, for the map $U$ of the statement,
$U(2^r z)=2^r T(z)$ on odd $z$. Hence $Q_m$
accumulates exactly the first $m$ odd correction factors
from §1 times the start, so $Q_m\uparrow Q$. At a lower
endpoint tie the test remains zero and at an upper tie
it converges from within the interval. All samples are
finite at fixed $q$, proving the iterated limit assertion.
