---
name: theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/_proof
desc: |
  Reduce a search over all exponents to paths introduced
  at one crossing level. Bound their maximal displacement
  by counting surviving affine functions on dyadic intervals.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/_proof

***

Use the notation of the [claim](_index.md). We use the
fair pair estimate of L14135 and the fair family estimate
of L13804 (2) in the forms stated below. In bounds,
absolute positive constants can change from line to line.

## 1. Reading the bits

At date $s$ reveal $x\bmod 2^s$. The unread integer
$v_s=\lfloor x/2^s\rfloor$ has $n-s$ fair low bits given
that history. If a site has form $3^P v_s+c_s$ with
nonnegative integral exponent $P$ and integral constant
$c_s$, both known from the history, its parity $e$ is fair.
After one step the form has exponent $P+e$ on $v_{s+1}$,
since $v_s=2v_{s+1}+(v_s\bmod2)$. The new constant is
known after that one bit. In particular (1) depends only
on the first $t$ bits, since equal adjusted counts give
equal terminal slopes. Use $x=8\cdot 2^n+(x\bmod2^n)$
to keep even the auxiliary sites positive.

For any such form at date $s$ write $\Delta$ for the site
minus $3^P2^{-s}x$. Its update is
$$
      \Delta'=(3^e\Delta+e)/2,\qquad
      \mathbb E(\sqrt{|\Delta'|}\mid x\bmod2^s)
         \le\frac{1+\sqrt3}{2\sqrt2}\sqrt{|\Delta|}+1 .
$$
The coefficient is less than one. For a path introduced
with $|\Delta|\le9$, we obtain $\mathbb E\sqrt{|\Delta|}\ll1$
at every deterministic later date. In particular this
holds for the nonnegative corrections
$$
            w_s=T^s x-3^{J_s(x)}2^{-s}x.
$$

Each path has successive fair parities, though different
paths can use exactly the same parities. For a walk $D$
with independent fair signs starting at zero,
$$
       \Pr\left(\max_{i\le b}|D_i|\ge q\right)
             \le 2e^{-q^2/(2b)}\qquad(b\ge1,\ q\ge0).          \tag{5}
$$
Stop the mean-one martingale $e^{\lambda D_i}/(\cosh\lambda)^i$
at the first upper crossing or $b$. Use
$\cosh\lambda\le e^{\lambda^2/2}$, take $\lambda=q/b$,
and repeat with the opposite sign.

For a pair with exponents differing by $d\ge0$ write its
sites in order as $v,3^d v+I$. Their constants differ
after this same rescaling by the integer $I$, so
$$
        I=\Delta_2-3^d\Delta_1 .
$$
Given the history, the low $b$ bits of $v$ are uniform
whenever $b$ further bits are available. The site and
adjusted count test uses only those bits. Therefore
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the conditional probability that the forms are
still distinct after $b$ steps by
$$
       C(1+d+\sqrt H)/\sqrt b,\qquad
               H=\ln(2+|I|/(1+3^d)).                          \tag{6}
$$
Along deterministic sequences with $b\to\infty$,
$d/\sqrt b\to z$ finite and $H=o(b)$, that failure
probability tends to $\operatorname{erf}(z)$. For identical
forms use failure zero directly, consistent with the limit
at $z=0$.

## 2. A family introduced one date at a time

On any fixed interval of $m\ge1$ steps within the $n$ steps,
fix an integer $g$ of either sign. At each date $s$ in the
interval for which $P=(s+g)/2$ is a nonnegative integer,
introduce the ten paths starting at
$$
       Y_{s,l}=\lfloor 3^P2^{-s}x\rfloor+l,\qquad -1\le l\le8,
$$
with initial exponent $P$. These forms satisfy Section 1
and have initial error at most nine. At any date $i$ from
introduction through the end of the interval, write
$z_i=P_i-(i+g)/2$, where $P_i$ is the current exponent.
Let $U$ be the maximum of $|z_i|$ over all such paths and
dates, zero for an empty family. We claim, uniformly in
the location of the interval, its length, and $g$,
$$
                      \Pr(U\ge q)\le C e^{-c q^2/m}
                                \qquad(q\ge0).                 \tag{7}
$$

We adapt the argument of “Many paths from common bits”
in the section on geometric progressions in
`paper/parts/p02_two_starts/geometric_progressions.tex`.
We include the reduction and derive the tail estimate.
Write $R=\mathbb E U$. For each deterministic
piece of $b\ge m^{1/3}$ steps in the interval, consider
only the paths present at its start. At the end of this
piece their expected number of distinct affine forms is
$$
                         O(1+R/\sqrt b).                        \tag{8}
$$
For large $m$ split the piece into twelve pieces as equal
as possible. At the start of a piece of this subdivision
keep one path for each distinct form, in order by exponent.
The sum of adjacent exponent differences is at most $2U$.
The number of forms left at the next cut is at most one
plus the number of adjacent pairs failing to merge, since
equality persists.

At that starting cut, the chance that any of the original
$O(m)$ paths present has $\sqrt{|\Delta|}>m^6$ is $O(m^{-5})$
by Section 1. The contribution of such histories to the
expected next count is $O(m^{-4})$. Otherwise every
$H$ in (6) is $O(\ln(2m))$. Sum (6) conditionally and
then take expectations. If the expected current count is
$A$, the expected next count is at most
$$
           1+C R/\sqrt b+C\sqrt{\ln(2m)/b}\,A+O(m^{-4}).
$$
The multiplier of $A$ tends uniformly to zero, and its
twelfth power times $O(m)$ is $O((\ln(2m))^6/m)$.
Iteration proves (8), enlarging constants for bounded $m$.

Number the cuts locally from zero. For dyadic $b\ge m^{1/3}$
take all aligned intervals of length $b$ beginning at a
multiple $i$ of $b$ with $i\ge b$ and $i+b\le m$.
Let $U_b$ be the largest absolute change in $z$ on
these intervals, using paths present at $i-b$, or zero
if there are none. At $i$ the expected number of their
representatives satisfies (8). Conditional on the first
bits through that cut, each change is half a sum of $b$
fair signs. Its fourth moment is $(3b^2-2b)/16$ by
expansion. Sum these moments and separately apply (5)
over the representatives and at most $m/b$ intervals to get
$$
 \begin{aligned}
       \mathbb E U_b^4&\ll mb(1+R/\sqrt b),\\
       \Pr(U_b>v)&\ll (m/b)(1+R/\sqrt b)e^{-2v^2/b}.
 \end{aligned}                                                 \tag{9}
$$

For any particular path starting at local cut $s_0$,
cover its steps through any later cut, apart from its
first step, by maximal aligned dyadic intervals subject
to $i-b\ge s_0$. Each unit step qualifies. Maximal intervals
have disjoint interiors, and there are $O(1)$ per length.
The doubled parent starts before $s_0+2b$ or overshoots
the final cut. The lengths below $m^{1/3}$ contribute $O(m^{1/3})$ in total. Taking means,
$$
      R\ll m^{1/3}+\sum_b \big(mb(1+R/\sqrt b)\big)^{1/4}
          \ll \sqrt m(1+R/\sqrt m)^{1/4}.
$$
The last sum is geometric after factoring out
$(1+R/\sqrt m)^{1/4}$ and bounding the remaining
terms by $\sqrt m(b/m)^{1/8}$. Thus $R\ll\sqrt m$.

For $w\ge1$ take $v_b=w\sqrt m(b/m)^{1/4}$ in (9).
The sum of the $v_b$ is $O(w\sqrt m)$ and the sum of
the probabilities is bounded by
$$
            C\sum_b (m/b)^{3/2}e^{-2w^2\sqrt{m/b}}
                    \ll e^{-c w^2}.
$$
The same cover gives (7), increasing the prefactor for
small $q$.

## 3. One crossing for the whole search

Suppose (1) holds. Then $D_t(y)=2a+D_t(x)$. Fix an
integer $g$ with
$$
                2a-g\ge u,\qquad D_t(x)+g>0 .
$$
Let $s$ be the first date with $D_s(y)=2a-g$, taking
$s=0$ when the level is zero. We have $u\le s<t$.
Every suffix of the first $s$ steps has at most half
its departures odd, since the walk has just reached
the level from below. With $j=J_s(y)$ we have
$$
 \begin{aligned}
       a+j&=(s+g)/2,\\
       T^s y&=3^{a+j}2^{-s}x+3^j2^{-s}b+w.
 \end{aligned}
$$
The shift term is bounded in absolute value by $(3/4)^j$,
since $|b|\le2^{2a-g}$ and $s=2j+2a-g$. Each odd
departure contributes at most $(\sqrt3/2)^v$ to $w$,
where $v$ is the suffix length including that departure.
Thus $0\le w\le\sum_{v\ge1}(\sqrt3/2)^v<7$.

Consequently $T^s y$ is one of the ten $Y_{s,l}$ from
Section 2 with this $g$, independently of the size of $a$.
The current exponent at $t$ is $J_t(x)$ by (1), so this
path satisfies
$$
                    z_t=-(D_t(x)+g)/2.                         \tag{10}
$$

For the upper event of (2) take $g=h$. Outside probability
at most $2e^{-h^2/(8n)}$ we have $|D_t(x)|<h/2$ at every
cut by (5). Any success with $2a\ge u+h$ now gives
$|z_t|>h/4$. Apply (7) on the entire interval. This one
family controls every choice of $a,b,u,t$.

## 4. Filling the lower range

Fix an integer $d\ge0$. By Section 1, except on a set of
probability $O((n+1)2^{-d/2})$, we have $w_s\le2^d$ for
every $s\le n$. On this event
$$
                  m_t(u)\ge J_{(u-d)_+}(x)                     \tag{11}
$$
simultaneously. Indeed, if $u\ge d$, for each
$0\le a\le J_{u-d}(x)$ take the first $l\le u-d$ with
$J_l(x)=a$. The integer
$$
              b=2^l T^l x-3^a x=2^l w_l
$$
lies between zero and $2^u$. The shifted start makes
$l$ halvings to $T^l x$, so (1) holds at every $t\ge u$.
For $u<d$ use $a=0$.

For the lower event of (2) one needs $h\le u\le n$.
It suffices to consider $h\ge\sqrt n$, since otherwise
a constant prefactor suffices. Use $d=\lfloor h/2\rfloor$.
When (11) holds and $\max_{s\le n}|D_s(x)|<h/2$,
$$
                2m_t(u)\ge u-d-D_{u-d}(x)>u-h .
$$
Both exceptional probabilities are $O(e^{-c h^2/n})$,
since $h^2/n\le h$ and $h\ge\sqrt n$. This proves (2).

## 5. Probability for a chosen offset

Take $u=2a-h$ in (3). Choose the unique $0\le b<2^u$
making $3^a x+b$ divisible by $2^u$. It is determined
by the first $u$ bits. At $u$ this row has exponent $a$
and error $b/2^u$. The original row has exponent $J_u(x)$
and error $w_u$. There is an absolute constant $K$ such
that with probability bounded below by a positive constant
$$
        |J_u(x)-u/2|\le\sqrt u,\qquad w_u\le K.
$$
Use the binomial variance $u/4$ and the square root bound
from Section 1, with both inequalities automatic at zero.

Condition on such a history and take the smaller exponent
as the base. The pair of sites is $v,3^p v+I$ with
$p\le h/2+\sqrt u$ and $|I|\le(1+K)(1+3^p)$. There
remain $m=n-u$ fair bits. By
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]],
for a uniform base modulo $2^m$ the family of all
$3^j v+i$ with $0\le j\le q$ and $|i|\le2^q$ agrees
in site and adjusted count after $m$ steps with probability
at least $\exp(-C(1+q^2/m))$, for integers $1\le q\le c_0m$
and absolute $C,c_0>0$. One can use a sufficiently large
positive lift, by the argument in Section 1.
Choose $q$ to contain the pair, for instance
$$
              q=\left\lceil 2(h/2+\sqrt u)+
                        \log_2(2+2K)+1\right\rceil.
$$
Since $h,u\le2\delta n$, taking $\delta$ small ensures
$q\le c_0m$ throughout the range, using $n\ge1/\delta$.
Also $1+q^2/m\ll1+h^2/n$. Integrating over the good
histories proves (3).

For the stated limit allow every history. If $a=o(n)$
then $u=o(n)$, so
$$
       \frac{|a-J_u(x)|}{\sqrt{n-u}}\ \longrightarrow\ d/2
                 \quad\text{in probability},
       \qquad \frac{|I|}{1+3^{|a-J_u(x)|}}\le1+w_u .
$$
The right hand side is tight. Hence $H/m\to0$ in
probability in (6). The deterministic sequence limit
therefore gives conditional success tending in probability
to $\operatorname{erfc}(d/2)$. Indeed any subsequence
has a further subsequence with both parameters converging
almost surely, on which the deterministic limit applies
pointwise. The probabilities are bounded, so their means
have the same limit.

## 6. All short intervals near the deadline

Use $d=\lceil8\log_2(2n)\rceil$ in (11). Put
$r=\lceil r_n+d\rceil=o(n)$. Each interval of length
at most $r$ lies inside one of $O(n/r)$ intervals
of length at most $2r$ starting at multiples of $r$
and clipped at $n$. By subtracting walk values relative
to the left endpoint and using (5), the chance of any
change larger than $\epsilon\sqrt n$ on an interval of
length at most $r$ is
$$
             O\big((n/r)e^{-c\epsilon^2 n/r}\big)=o(1)
$$
for fixed $\epsilon>0$. Taking $s=(u-d)_+$ in (11) gives
$2m_t(u)-u+D_t(x)\ge-d+D_t(x)-D_s(x)$ with probability
tending to one, and $t-s\le r$ in (4). This proves the
lower side.

For the other side work where
$\max_{t\le n}|D_t(x)|\le K\sqrt n$, omitting probability
at most $2e^{-K^2/2}$.
Suppose (1) holds for some $t-u\le r_n$ with
$2a-u+D_t(x)\ge\epsilon\sqrt n$. Take a deterministic
grid of integers between $-(K+1+\epsilon)\sqrt n$
and $(K+1+\epsilon)\sqrt n$ with spacing
$\lfloor\epsilon\sqrt n/4\rfloor$ for large $n$.
Among its $O_{K,\epsilon}(1)$ points choose $g$ with
$$
          \epsilon\sqrt n/2\le g+D_t(x)\le\epsilon\sqrt n .
$$
Then $2a-g\ge u$. The crossing in Section 3 introduces a
path between $u$ and $t$ with $|z_t|\ge\epsilon\sqrt n/4$
by (10). Apply (7) for each grid point on each interval
of the cover. The chance of any such displacement is
$O_{K,\epsilon}((n/r)e^{-c\epsilon^2 n/r})=o(1)$.
Let $K$ tend to infinity. This proves the upper side
for $M_t(u)$, and $m_t(u)\le M_t(u)$ completes (4).
The joint normal limit follows from the central limit
theorem for the fair walk $-D_n(x)$.
