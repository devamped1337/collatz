---
name: theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof
desc: |
  Delete a suffix for large divisors. For smaller ones, sum the Fourier
  bounds over starting residues. Expand the prefix restrictions and
  control repeated interior failures in pairs. Invert over divisors
  with the full moment weight.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof

***

We prove [[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418]]
with a free-block version of
[Hong's amplification argument](https://doi.org/10.5281/zenodo.25438736).
The congruence in the block has an arbitrary target, and the
modulus need not divide the block's own return difference.

## Counts and deletion

Write $k_v$ for the weight of $v$. Then
$$
 C(uv)=3^{k_v}C(u)+2^{|u|}C(v).
$$
The composition on $w$ sends $y$ to $(3^r y+C(w))/2^K$.
Its fixed point $-C(w)/D$ has the first indicated parity by
reduction modulo two. One step gives the fixed point of the rotated
composition. This proves the itinerary. The denominator divides $D$,
which is prime to six, so neither branch changes it. Thus $G$ is
rotation invariant. At fixed length and weight $C$ determines the
word by parity, subtraction of the first contribution, and halving.

Write $p=r/K$, and $H(p)=-p\log p-(1-p)\log(1-p)$, so
$KH(p)=rS(x)$. By the mode of the binomial law at parameter $p$,
$$
 \frac{e^{rS(x)}}{K+1}\le\binom Kr\le e^{rS(x)}.
$$
Every word has a surviving rotation, by starting at a minimum of
$\theta J_i-i$ including time zero. The full height is positive
and no two heights are equal. Thus at least $\binom Kr/K$ words
survive. Proper powers number at most $K e^{rS(x)/2}$ by summing
over repetition counts. They are exponentially rare even after
survival. The primitive law exists since $1^r0^{K-r}$ qualifies.

For $d\mid D$ rotate instead at a minimum of $J_i-p\,i$.
Every suffix of the rotation has density at most $p$. Delete the last
$$
 l=\max\left(0,\left\lfloor\frac{\log d-\log(K+1)}{pg}
                    \right\rfloor\right)
$$
letters $v$. We have $l\le K$ since $d<3^r$. In $C(v)$ a term
at zero-based position $i$ is at most
$2^i3^{p(l-i-1)}\le 3^{pl}$, since $pg>\log 2$. Thus $C(v)<d$,
including when $l=0$. Given the retained prefix, $d\mid G$
specifies $C(v)$ modulo $d$ by concatenation, hence determines
$v$. Each possible prefix has density at least $p>1/2$ and
therefore Bernoulli-$p$ mass at least $e^{-(K-l)H(p)}$.
Allowing $K$ rotations proves (2), since $H(p)/(pg)=S(x)/g$.
In either surviving law it follows that
$$
 \Pr(d\mid G)\ll K^{O(1)}d^{-S(x)/g}.                              \tag{3}
$$

## A free block

Take a uniform block of $n$ bits with $k$ ones, $k/n$ in a fixed
compact subinterval of $(0,1)$. For every $d>1$ prime to six and
every residue $b$ we show
$$
 \begin{aligned}
 \left|\Pr(C\equiv b\bmod d)-1/d\right|
   &\ll d^{-1}\exp(-cn/\log d)
       &&(\log d\le c_0 n/\log^2 n),\\
 \Pr(C\equiv b\bmod d)&\ll_\sigma n d^{-1+\sigma}
       &&(\log d\le c_\sigma n)
 \end{aligned}                                                     \tag{4}
$$
for large $n$ and each fixed $\sigma>0$.

First use independent bits of mean $k/n$. Pair from the left
and expose any leftover last bit. Given the pair totals, the
mixed pairs have independent fair orientations. Flipping pair
$j$ changes $C$ by $\pm 4^j3^s$, where $s$ counts ones to its
right. In a nonzero Fourier mode $m\bmod d$ the orientation average
therefore gives the absolute factor
$|\cos(\pi y/d)|$ at a mixed pair, with $y=m4^j3^s\bmod d$.
Read the pair totals $X$ from right to left. The incoming $y$
is known before drawing $X$. Use centered representatives.
The factor $Z$ equals $|\cos(\pi y/d)|$ if $X=1$, and one
otherwise. The next residue satisfies
$$
 4y'\equiv 3^X y\pmod d.
$$
Each move at fixed $X$ permutes the nonzero residues. With unit
mass initially at each, transferring with factor $Z$ and averaging
keeps the mass at each residue at most one. Write $F_t$ for the
total mass after $t$ moves. The multiplier on the initial $m$ is
a unit regardless of the leftover bit. The weight indicator is
fixed by the totals and leftover bit, so one can drop it **after**
averaging the orientations in the absolute bound. Fourier inversion
and the binomial mode bound now give
$$
 d\left|\Pr(C\equiv b\bmod d)-1/d\right|
 \le(n+1)F_{\lfloor n/2\rfloor}
$$
for the prescribed weight.

Call $|y|\ge d/13$ a hit. The conditional mean factor at a hit is
at most $\gamma<1$ uniformly in the given weight range. In any
$\ell=\lceil\log_4 d\rceil+1$ successive phases there is a hit.
Otherwise each internal transition holds over the integers,
so $4^{\ell-1}$ divides the first nonzero representative.

Fix the $\ell-1$ internal totals. With fewer than $J$ hits,
at most $2(J-1)$ of the corrections $e_i$ in
$$
 4y_{i+1}=3^{X_i}y_i+d e_i
$$
are nonzero. Each has $|e_i|<13/2$. The corrections determine the
start modulo $4^{\ell-1}$ by iteration, since its coefficient
is odd. This identifies it uniquely. Therefore at most
$$
 N_J=\sum_{i=0}^{2(J-1)}\binom{\ell-1}{i}12^i
$$
starts qualify, taking out-of-range coefficients as zero.
The incoming masses are at most one, and the future totals are
independent of the past. Average this count for the few-hit part.
For the rest divide $Z$ by $\gamma$ at hits. The product of
normalized factors has expectation at most one by successive
conditioning. Thus
$$
 F_{t+\ell}\le\gamma^J F_t+N_J,\qquad
 F_{t+\ell}\le\gamma F_t .
$$
The latter uses the compulsory hit.

Let $L=\log(C\ell)\ge1$ with $N_J\le e^{2JL}$. While
$u=\log F_t\ge C_1L$, take $J=\lfloor u/(4L)\rfloor$. The two
terms are at most $e^{u-cu/L}$ and $e^{u/2}$, so for large $C_1$
the new logarithm is at most $u(1-c'/L)$. Since $F_0=d-1$,
$O(L^2)$ blocks reach $\log F_t\le C_1L$. Another $O(L)$
blocks reach $F_t\le1$. For small enough $c_0$ this leaves
$\gg n/\log d$ blocks in the first range of (4), absorbing
$n+1$ by geometric decay.

For the second range take $0<\sigma<1$, since larger values
are immediate. For large $d$, put $J=\lfloor\delta\ell\rfloor$
with $\delta>0$ sufficiently small. The estimate
$\binom{\ell}{i}\le(e\ell/i)^i$ gives
$\log N_J=O(\delta\ell\log(1/\delta)+\log\ell)$,
so $N_J\le d^{\sigma/2}$, while $\gamma^J\le d^{-c_\delta}$.
A fixed number of blocks now gives $F_t\ll d^{\sigma/2}$.
They fit for small $c_\sigma$. Bounded $d$ are immediate.

## Keeping every prefix test

Fix $0<\delta<1$ and $0<a<(1-\delta)/2$. For $d\mid D$ with
$\log d\le K^\delta$ and any $|f|\le1$ we claim in both laws that
$$
 \left|\mathbb E f(B)({\bf1}_{d\mid G}-1/d)\right|
 \ll d^{-1}e^{-cK^a}.                                             \tag{5}
$$
Take $d>1$. Start with the uniform weight-$r$ law without survival.
Inside the prescribed interval place $J=2\lfloor K^a\rfloor$
consecutive blocks of $L=\lfloor\rho K/J\rfloor$ bits each.
Let $E$ require the prefix tests outside their open interiors,
including all endpoints. Let $F_i$ mean a failure in the interior
of block $i$. The survival indicator is
$$
 {\bf1}_E\prod_{i=1}^J(1-{\bf1}_{F_i}).
$$

For any proper subset of failures in this expansion, condition on
all bits outside an omitted block $v$. This fixes its weight,
every condition in the term, and $f(B)$. In the full word
$uvw$ the coefficient of $C(v)$ is $2^{|u|}3^{k_w}$, a unit
modulo $d$. Thus (4) applies to the required residue. A block
weight fraction outside a slightly enlarged compact subinterval
of $(0,1)$ costs $O(e^{-cL})$, by exponential binomial tails for
independent bits of mean $r/K$ and then conditioning at the total
mode. The sum of absolute errors for these terms is at most
$$
 O\left(2^J(d^{-1}e^{-c L/K^\delta}+e^{-cL})\right).
$$
Indeed $L\asymp K^{1-a}$ and $1-a-\delta>a$, so (4) applies and
even a further polynomial factor fits (5).

For the one remaining term let $A$ retain $E$ and the first
$J-2$ failures. Its use as an upper bound gives an error at most
$$
 \Pr(A,\ d\mid G)+\Pr(A)/d
 \le 2\Pr(A)/d+O(d^{-1}e^{-c L/K^\delta}+e^{-cL}),
$$
by freeing one of the last two blocks. It is essential to keep
the factor $1/d$ here.

Before conditioning on weight, the independent height increments
have mean $\mu\ge0$ and variance bounded above and away from zero.
Consider two blocks from any entering height $y\ge0$.
If $y+\mu L\le A_0\sqrt L$ with $A_0$ large and fixed, a negative
first endpoint has probability bounded below. Indeed Stirling's
formula gives probability $\gg_{A_0}L^{-1/2}$ at each binomial
count for which the centered height increment is between
$-(A_0+2)\sqrt L$ and $-(A_0+1)\sqrt L$, with $\gg\sqrt L$
such counts. Otherwise the centered partial sums up to $2L$
stay within $A_0\sqrt L/2$ with probability at least $3/4$.
For this maximal bound, stop at the first crossing in absolute
value. The terminal second moment is at least the expected
square there on crossing, by independence and zero mean of
remaining increments. Dividing $O(L)$ by $A_0^2 L/4$ suffices.
The entire second block then has positive height.

Consequently the required endpoints and both failures have
probability at most $1-c$ per pair. Retain only the entering
height condition, these endpoints, and these failures before
iterating over the first $J-2$ blocks. Conditioning at the total
mode costs at most $K+1$, giving $\Pr(A)\ll K e^{-c'J}$.
Division by survival probability costs at most $K$.
This proves (5). Removing proper powers changes bounded
expectations by $O(e^{-cK})$, absorbed in this divisor range.

## Inversion with the moment weight

The inner absolute sum in (1) equals the supremum of the tested
difference for $|f(B)|\le1$, by choosing its sign separately at each
exterior. The model satisfies $\Pr(d\mid H)=1/d$ for $d\mid D$.
Telescoping powers at each prime and using independent residues
gives the displayed product for $M_z(D)$ on the card.
Möbius inversion at each atom and the triangle inequality assign
to the discrepancy for $d$ the multiplier
$$
 A_z(d)=\sum_{m\mid d}m^z|\mu_{\rm ar}(d/m)|
       =\prod_{p^i\parallel d}(p^{iz}+p^{(i-1)z}),
$$
with $\mu_{\rm ar}$ the Möbius function. Each divisor can take
its own supremum in (5).

Write $s_0=S(\theta)/g<1$, since this is the binary entropy
in bits at $1/\theta>1/2$. At $p^b\parallel D$ the factor of
$\sum_{d\mid D} A_z(d)/d$ exceeds that of $M_z(D)$ by
$2\sum_{i=1}^b p^{(i-1)z-i}\ll1/p$ uniformly for $z\le s_0$.
Ordering the $O(K)$ distinct primes shows that the product
costs at most $K^{O(1)}M_z(D)$. This handles the range of (5).

Choose $s_0<u<\delta<1$ and $0<\sigma<u-s_0$.
For $K^\delta<\log d\le c_\sigma K$ bound the discrepancy
by the sum of probabilities, applying the second estimate
in (4) to the whole word before survival and primitive restriction.
These restrictions cost only polynomial factors. With $\omega(d)$
the number of distinct prime factors, this part costs at most
$$
 K^{O(1)}e^{-cK^\delta}\sum_{d\mid D}2^{\omega(d)}d^{u-1}
 \le K^{O(1)}\exp(-cK^\delta+O(K^u)).
$$
Each local sum is $1+O_u(p^{u-1})$, giving the last bound by
ordering primes. For $\log d>c_\sigma K$ use (3) and the margin
$\nu$. The cost is at most
$K^{O(1)}\tau(D)^2\exp(-\nu c_\sigma K)$.
Indeed $\tau(D)$ counts divisors and $\log\tau(D)=o(K)$,
since primes up to $\sqrt K$ cost $O(\sqrt K\log K)$ in the
logarithm and the remaining exponents sum to $O(K/\log K)$.
As $M_z(D)\ge1$, these bounds give (1).
