---
name: theory/g0_cycles/L15888_total_period_below_half_odd_density/_proof
desc: |
  Sum a signed deficit over all periodic sites. A zero of the
  reflected odd count splits a window into two parts with summable
  weights. Inside each excursion the overlap counts control the
  remaining signed sum. A sieve gives exact denominators.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15888_total_period_below_half_odd_density/_proof

***

For [[theory/g0_cycles/L15888_total_period_below_half_odd_density/_index|L15888]]
we first count sites without any restriction on the length of a lap.
The lower examples use the word construction of L15325(a) and the
fixed-weight Fourier bound in the proof of L14507.

## 1. Small sites and separation

Write $\theta=\log_2 3$, $\xi=1/\theta$, and $h=H_2(a)$. Extend the
sites $x_i$ and their parity bits $w_i$ periodically to all integers.
Since the odd denominator cannot increase under either branch and the
orbit closes, it stays constant. At least one bit is one. The affine
return equation has the form $(2^n-3^k)x_i=N_i$ with $N_i$ a positive
integer. Thus $p=k/n<\xi$ and the reduced denominator is prime to six.

Two different sites with the same next $t$ bits differ by at least
$2^t/B^d$ under either denominator convention. Indeed
$2^t T^t(x)=3^j x+N$ has the same $j,N$ at both starts. Subtract and
clear denominators by $B$ for $d=1$, or by the product of the two
denominators for $d=2$. The cleared difference of the starts is an
integer divisible by $2^t$. This works even for $t$ longer than a
lap. Distinct cycles are disjoint and each least lap visits each of
its sites once.

Fix $1/2<\beta<\xi$, $g>\theta$, to be specified below, with
$$
 R=2^{-g\beta}(1-a+a2^g)<1.                                    \tag{1}
$$
At $(\beta,g)=(\xi,\theta)$ this is $(1+2a)/2<1$, leaving room to
impose further strict inequalities. Define
$$
 E_i=\max_{j\ge0}\sum_{r=i-j}^{i-1}(w_r-\beta),\qquad
 E_{i+1}=\max(0,E_i+w_i-\beta).
$$
The maximum exists since $p\le a<\beta$. In the recurrence the sum
of the corrections for truncation at zero is $n(\beta-p)$. Each
correction is at most $\beta$ and occurs at an arrival to zero.
Hence at least $(1-a/\beta)n$ sites have $E_i=0$.

Iteration from the infinite past gives
$$
 x_i\le Y2^{\theta E_i},\qquad
 Y=\frac12\sum_{j\ge0}2^{(\theta\beta-1)j}.                     \tag{2}
$$
Indeed a term added $j+1$ steps back is at most $1/2$ times
$3^{\beta j+E_i}/2^j$. The initial term tends to zero by the same
estimate and periodicity. At a zero the height is at most $Y$.
Taking $t=0$ in the separation bound shows that there are finitely
many such sites and that the sum of periods is $O_a(1+B^d)$.
In particular it suffices to prove the desired bound for large $B$.

## 2. Windows meeting a zero

Take $t=\lceil d\log_2 B\rceil+1$. The cost of a bit $w$ is
$$
 c(w)=-w\log_2 a-(1-w)\log_2(1-a)=h+A(w-a),
 \qquad A=\log_2((1-a)/a)>0.
$$
Use $c$ additively on words and put
$$
 f_i=c(w_i)+g(E_i-E_{i+1}),\qquad
 F_i=\sum_{r=i}^{i+t-1}f_r,\qquad D_i=th+1-F_i.
$$
The mean of $f_i$ on a lap is $h+A(p-a)\le h$, so
$$
 n\le\sum_{i=0}^{n-1}D_i .                                     \tag{3}
$$
We use the positive part only for windows whose **closed** interval
of boundaries $[i,i+t]$ contains a zero of $E$.

Split such a word $uv$ at the last zero, with lengths $j,r$ and
$j+r=t$. Past the split no truncation occurs. Thus
$$
 F_i=c(u)+g E_i+M(v),\qquad
 M(v)=c(v)-g(|v|_1-\beta r),
$$
where $|v|_1$ counts ones. At fixed $z=\lfloor E_i\rfloor$ and
fixed word the number of sites is $O_a(2^{\theta z})$ by (2)
and separation. For every real $s$,
$$
 \sum_{|u|=j}(s-c(u))_+\ll_a\frac{2^s}{\sqrt{1+j}}.             \tag{4}
$$
Under independent Bernoulli bits of mean $a$ each word has mass
$2^{-c(u)}$. A unit interval of costs allows at most $1+1/A$
integer weights with the half-open convention. The largest weight
mass is $O_a((1+j)^{-1/2})$ by Stirling's formula at the binomial
mode $\lfloor(j+1)a\rfloor$, also valid for $j=0$. On the interval
$m\le s-c(u)<m+1$ each positive deficit costs at most $m+1$
and each word has mass at least $2^{m-s}$. Sum over $m\ge0$.

Apply (4) with $s=th+1-gz-M(v)$. Since
$\sum_{|v|=r}2^{-M(v)}=R^r$, the contribution over **all** cycles
from these windows is at most a constant times
$$
 2^{th}\sum_{z\ge0}2^{-(g-\theta)z}
       \sum_{r=0}^t\frac{R^r}{\sqrt{1+t-r}}
 \ll_a\frac{2^{th}}{\sqrt{1+t}} .                              \tag{5}
$$
For the last sum split at $t/2$ and use (1).

## 3. Windows strictly between zeros

Keep the signs in (3) on these windows. Lift consecutive zeros
to $0,m$ on the integer line, allowing the excursion to cross
the chosen end of the lap. There are $N=m-t-1$ interior windows
when $m>t+1$ and none otherwise. For $N>0$ their union consists
of bits $1,\ldots,m-2$, of total weight
$\beta(N+t-1)+O(1)$. Indeed only the last step of the excursion
can truncate, by at most $\beta$, and we remove two bits.

Let $P$ be the mean density of the $N$ windows. On each of their
steps $f_i=c(w_i)-g(w_i-\beta)$. The mean cost per bit over the
windows, with multiplicities, is
$$
 h+A(\beta-a)+(A-g)(P-\beta).                                  \tag{6}
$$
If this exceeds $h$ by a fixed amount, the total signed deficit
is nonpositive for sufficiently large $t$.

**Case $1-\xi<a<1/2$.** Choose $\beta$ near enough to $\xi$ that
$H_2(\beta)<h$, while maintaining (1). For $N\ge Kt$ with $K$
large we have $P=\beta+O(t/N)$. In fact each bit of the union
has multiplicity $t$ except at the two ends of length at most
$t-1$ each. The weight estimate gives the assertion. Taking $K$
large in terms of $a$ gives the strict margin in (6).

For $0<N<Kt$ the deficit is at most $O_a(t^2)$ per excursion
by boundedness of the costs. At the initial zero the site is at
most $Y$, and the first $t$ bits have more than $\beta t$ ones
since $E_t>0$ and there is no truncation. There are at most
$2^{tH_2(\beta)}$ such words, each having Bernoulli-$\beta$
mass at least $2^{-tH_2(\beta)}$. Separation gives $O_a(1)$
possible initial sites per word. Every excursion has a different
initial site. Thus their cost is $O_a(t^2 2^{tH_2(\beta)})$,
absorbed by (5).

**Case $0<a\le1-\xi$.** Put $u=1-\beta$, $s=\min(N,t)$, and
$M=\max(N,t)$. There are $Z=u(N+t)+O(1)$ zero bits in the union.
Bit $i$, numbered from one, occurs $\min(i,N,t,N+t-i)$ times.
The sum of the $Z$ smallest multiplicities is at least
$$
 G(Z)=
 \begin{cases}
 Z^2/4 & Z\le2s,\\
 s(Z-s) & Z\ge2s .
 \end{cases}
$$
Indeed every multiplicity below $s$ occurs twice, so the ordered
list has entry $\min(\lceil i/2\rceil,s)$ at rank $i$. Sum the
lower bounds $\min(i/2,s)$. At $Z_0=u(N+t)$ the first branch is
at least $u^2Nt$. On the second branch $u(s+M)\ge2s$ gives
$s\le uM/(2-u)\le uM$, hence
$s(u(s+M)-s)\ge u^2Nt$. Both branches together have slope at
most $s$. Dividing the resulting lower bound $u^2Nt-O(s)$ by
$Nt$ gives
$$
 0\le P\le\beta+\beta(1-\beta)+O(1/t).                          \tag{7}
$$

At $(\beta,g)=(\xi,\theta)$ the surplus in (6) at $P=0$
is $1-Aa>0$ since $Aa<h<1$. At $P=\xi+\xi(1-\xi)$ it is
$$
 A\big(\xi-a+\xi(1-\xi)\big)-(1-\xi).
$$
This is smallest at $a=1-\xi$, where it equals
$\log_2(\xi/(1-\xi))(3\xi-1-\xi^2)-(1-\xi)$.
We have $\xi>29/46$ by $3^{29}<2^{46}$, and
$\log_2(29/17)>3/4$ by $29^4>8\cdot17^4$. Thus the surplus is
greater than
$$
 \frac34\left(3\frac{29}{46}-1-\left(\frac{29}{46}\right)^2\right)
       -\frac{17}{46}=\frac7{8464}>0.
$$
By continuity choose $\beta<\xi$ and $g>\theta$ close enough
for both endpoint margins and (1). Affinity in $P$ and (7)
now give the required strict margin for large $t$.

This proves the period bound in both cases since $2^{th}\asymp
B^{dh}$ and $1+t\asymp L$.

## 4. Rows attaining the bounds

We give the lower argument also for rounding up, for use in
counting cycles above half density. Fix $0<\alpha<\xi$ and take
$k_m=\lfloor\alpha m\rfloor$ throughout or
$k_m=\lceil\alpha m\rceil$ throughout. We may restrict $m$ to
multiples of any fixed positive integer $l$. Put
$B_m=2^m-3^{k_m}\sim2^m$, positive and prime to six for large $m$.

For a word $w$ of length $m$ and weight $k_m$ let
$N(w)=\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j}$, starting at $i=0$.
By [[theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/_index|L15325(a)]]
the integers $N(w)$ are all distinct and the shortcut with offset
$B_m$ acts on them by rotation. Dividing by the odd $B_m$ gives
the rational map, even after reduction. We obtain
$\binom m{k_m}$ distinct periodic sites of odd fraction $k_m/m$
and denominator dividing $B_m$. A shorter lap has this same
fraction and contributes its least period in sites. Thus there
are at least $\binom m{k_m}/m$ cycles. Stirling's formula gives
$$
 \binom m{k_m}\asymp_\alpha \frac{2^{m H_2(\alpha)}}{\sqrt m}
 \asymp_\alpha\frac{B_m^{H_2(\alpha)}}{\sqrt{1+\log_2 B_m}}.   \tag{8}
$$

We show that a fixed positive fraction of these sites have exact
denominator $B_m$ for a set of $m$ of positive lower density
among the allowed lengths. First, for a fixed constant $C$
depending on $l$ we can keep a positive lower proportion with
$$
 S_m=\sum_{q\mid B_m,\ q\ {\rm prime}}\frac1q\le C.             \tag{9}
$$
For $m'>m$, a prime in both sums divides the nonzero integer
$2^{m'-m}-3^{k_{m'}-k_m}$ of absolute value at most $3^{m'-m}$.
Indeed $0\le k_{m'}-k_m\le m'-m$ and the prime is coprime to
six for the large lengths under consideration. Thus occurrences
of $q$ are separated by at least $\log_3 q$. Over these lengths
through $X$, summing first over primes and dividing by $X$ gives
an upper bound
$$
 \sum_{q\le3^X,\ q\ {\rm prime}}\frac1q
       \left(\frac1X+\frac1{\log_3 q}\right)\ll1 .
$$
The first term uses the harmonic sum. For $j\ge1$ each prime
in $(2^j,2^{j+1}]$ divides $\binom{2^{j+1}}{2^j}<2^{2^{j+1}}$,
so there are $O(2^j/j)$ of them. This gives a convergent sum
of $O(1/j^2)$ for the second term. Markov's inequality proves
(9) on the progression.

For such $m$ choose the word uniformly at the fixed weight.
To have exact denominator we must avoid $q\mid N(w)$ for all
primes in (9). Here are the sieve details. Choose $\lambda<1$
bounding $\max(k_m/m,1-k_m/m)$ for all large $m$. Choose $A_0$
large enough that $m^2\lambda^{\lfloor\log_3(m^{A_0})\rfloor}$
tends to zero, and put $Y_0=m^{A_0}$.

For primes $q>Y_0$, expose the suffix after the first
$r=\lfloor\log_3 Y_0\rfloor$ bits in the independent Bernoulli
model of mean $k_m/m$. Given the suffix, the event $q\mid N(w)$
prescribes the prefix numerator modulo $q$ because
$N(uv)=3^{|v|_1}N(u)+2^{|u|}N(v)$. This numerator lies between
zero and $3^r-2^r<q$, by comparison with the all-one prefix.
The total weight fixes the prefix weight. At fixed weight the
numerator determines the prefix by reading its parity, removing
the first contribution, and dividing by two recursively.
The joint event therefore has probability at most $\lambda^r$.
Conditioning on the total weight costs at most $m+1$ since
$k_m$ is a binomial mode. There are $O(m)$ primes in (9), so
the union for $q>Y_0$ has probability $o(1)$.

For the other primes use inclusion-exclusion through a fixed odd
order $J$ for a lower bound. At every nonempty intersection the
product $Q$ of the primes is at most $Y_0^J$ and is prime to
six. By the first estimate of
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|Lemma 2 in the proof of L14507]]
and Fourier inversion,
$$
 \Pr(Q\mid N(w))=\frac1Q+
 O_\alpha\left((m+1)\exp\left(-\frac{c_\alpha m}{\ln(2Q)}\right)\right)
$$
for some $c_\alpha>0$. Indeed the weight fraction stays in a
compact subinterval of $(0,1)$ and inversion averages the
nontrivial coefficients together with the constant one. This
estimate uses no hypothesis on zeros of $L$-functions. The sum
of the errors over $O_J((1+m)^J)$ terms is $o(1)$.

In the independent model with probabilities $1/q$ the full
avoidance product is at least $\exp(-2C)$ by (9). Its lower
truncation is within $C^{J+1}/(J+1)!$ by the next even
truncation. Choose $J$ so this loss is below $\exp(-2C)/2$.
After both $o(1)$ errors a positive fraction remains, as claimed.

A shorter least period would divide $m$ and be at most $m/2$.
Its return equation would give a denominator at most $2^{m/2}$,
impossible for $B_m\sim2^m$. Thus these sites have least period
$m$. Taking $\alpha=a$ and rounding down proves the stated
lower bounds.
