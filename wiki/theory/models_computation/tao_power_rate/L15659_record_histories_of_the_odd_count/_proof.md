---
name: theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_proof
desc: |
  Average over the positions of the cuts in a binary word.
  This preserves both record histories when removing one
  ternary digit. Stop the transfer before the critical
  time and locate the first tilted minimum of the remaining
  orbit. Reflection gives the joint law of two maxima.
tags: []
sources: []
created: 2026-12-26T23:14:28Z
updated: 2026-12-26T23:14:28Z
---

# theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_index|L15659]].
We first prove (1) with resets on a fixed grid. A trit means
one base three digit, numbered from the units digit at one.
All entropies are in bits. The norm of a signed measure on a
countable set is the sum of its absolute masses.

## 1. Records at fixed spacing

Read one as a step $+1$ and zero as a step $-1$. For a word of
length $n$ write $D_i$ for its walk from zero, $M_i,m_i$ for
its running maximum and minimum, including zero. Keep
$$
 \left(D_n,\ (M_i,m_i)_{0\le i\le n},\
              \left(\sum_{i=0}^{n-1}[D_i=h]\right)_{h\in\mathbb Z}\right).
$$
These data concatenate. On the second piece add the first
endpoint to each level, take maxima and minima with the first
final extrema, and add the translated occupation counts. No
departure at the joining date is counted twice.

Fix an integer $L\ge2$. Cut at all internal dates whose
distance from the **right** end is $j\bmod L$. Write
$F_j$ for the list of these data on the resulting pieces,
each reset to zero. If the right subword has length $s$,
use $F_j$ there and $F_{j-s}$ on the left subword, reducing
the index modulo $L$. At the join, concatenate the adjacent
pieces unless $s\equiv j\bmod L$, when the join itself is
a grid cut. Thus both lists and lengths determine the list
for the entire word. They need not determine its letters.

We adapt the reversed gaps in
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856, Sections 1–3]].
That estimate for a single maximum would not by itself
permit the additional observations. Take independent $g_i$
with probabilities $2^{-g}$ at $g=1,2,\ldots$. Write
$s_i=g_1+\cdots+g_i$ and
$$
 W_p=1\,0^{g_p-1}\cdots1\,0^{g_1-1},\qquad
 Y_p=\sum_{i=1}^p 3^{i-1}2^{-s_i}.
$$
In $W_p$ the ones have positions $s_i$ from the right,
starting at one. For $p\ge1$ the entropy satisfies
$$
 \mathcal H(s_p,F_j(W_p))
 \ll (1+p/L)\sqrt L\log_2(2L)+\log_2(2p)                       \tag{7}
$$
with an absolute constant for all $j,p,L$.

Indeed, reading from the right gives fresh fair bits until
the $p$th one. Whether a given block starts in this reading
order depends only on the bits before it. On reaching that
block the range of its possibly truncated walk is bounded
by the range of $L$ fresh fair steps. This has expectation
$O(\sqrt L)$, since reflection gives
$\Pr(\max_{i\le L}S_i\ge h)\le2\Pr(S_L\ge h)$ for integer
$h\ge1$, and $\mathbb E|S_L|\le\sqrt L$. Use the same bound
for $-S$. Reversing a word preserves the range, since its
new partial sums are the endpoint minus the old sums in
reverse order. Summing over possible starts, the expected
sum of all ranges is $O((1+p/L)\sqrt L)$ since the number
of blocks is at most $2+s_p/L$ and $\mathbb E s_p=2p$.

Given $s_p$, all block lengths are fixed. In each block
encode the endpoint and the two numbers of strict records
in fields of $O(\log_2(2L))$ bits each. The two lists of
strict record dates have total length equal to the range,
as each strict record changes its extremum by one. Record
these dates and one count per integer from the minimum
through the maximum, with the same field bound. The first
fields specify how many more to read, so this gives a
prefix code. Its mean length bounds the conditional entropy.
For an integer $U$ with finite first absolute moment,
comparison with probabilities proportional to $(1+|u|)^{-2}$
and Jensen's inequality give
$\mathcal H(U)\le C+2\log_2(1+\mathbb E|U|)$.
Using this for $s_p$ proves (7).

## 2. The next trit at every cut position

Reduce dyadic rationals modulo powers of three by inverting
two. For a law $q$ on the three digits let
$$
 I(q)=\left|\sum_{a=0}^2 q_a e^{2\pi i a/3}\right|^2
     =\tfrac32\sum_{a=0}^2(q_a-1/3)^2.
$$
Write $I_h^j(p)$ for the expectation of $I$ of the law
of digit $h$ of $Y_p$ conditional on
$$
                s_p,\quad F_j(W_p),\quad Y_p\bmod 3^{h-1}.
$$
Set $a_p^j=I_{p+1}^j(p)$, $A_p=\max_j a_p^j$ and
$\bar a_p=L^{-1}\sum_{j=0}^{L-1} a_p^j$. We claim that
for any $P>0$, for every sufficiently large fixed $L$
depending on $P$,
$$
                          A_p\ll_{P,L}p^{-P}.                    \tag{8}
$$

**An average over digits.** Let $B_i=2^{s_i}Y_i$,
$d=\lceil s_p/\theta\rceil$, $Q=\lfloor B_p/3^d\rfloor$,
where $\theta=\log_2 3$. The recursion
$$
 B_1=1,\qquad B_i=3^{i-1}+2^{g_i} B_{i-1}\quad(i\ge2)
$$
makes all $B_i$ odd integers. From $B_i-3^{i-1}$ take
the exponent of two to recover $g_i$, then divide to get
$B_{i-1}$. The total $s_p$ supplies $g_1$. Thus $s_p,Q$
and the first $d$ digits of $Y_p$ determine the entire gap
list, since they give $B_p$ modulo $3^d$ and its quotient.
Also $Q\le Y_p$ and $\mathbb E Y_p=p/3$ by
$\mathbb E 2^{-g_i}=1/3$, so $\mathcal H(Q)\ll\log_2(2p)$.

Write $U=(s_p,F_j(W_p))$. Each gap list has probability
$2^{-s_p}$. By recovery and $d\theta\le s_p+\theta$,
$$
 \begin{aligned}
 \mathbb E s_p
    &\le \mathcal H(U)+\mathcal H(Q)
                 +\mathcal H(Y_p\bmod3^d\mid U),\\
 \theta\mathbb E d-\mathcal H(Y_p\bmod3^d\mid U)
    &\le\theta+\mathcal H(U)+\mathcal H(Q).
 \end{aligned}
$$
At fixed $U$ the length $d$ is fixed. Apply the entropy
chain rule from the first digit upwards. The deficit of a
single digit is at least $I(q)/3$, by Taylor's inequality
for $x\log_2 x$ with second derivative at least one on
$(0,1]$, extending to zero by continuity. For the random
conditional digit law $q_{h,p}^j$ defining $I_h^j(p)$ this
gives
$$
 \sum_{h\ge1}\mathbb E\big(\mathbf 1_{\{h\le d\}} I(q_{h,p}^j)\big)
 \le 3\left(\theta+\mathcal H(U)+\mathcal H(Q)\right).
$$
At $p=10v$ for any integer $v\ge1$, the mean and variance
of $s_p$ are both $20v$. Since
$12\theta<20$, Chebyshev gives $\Pr(d<12v)\ll1/v$.
Dropping the restriction over the following $v$ digits
costs $O(1)$ since $I\le1$. By (7), for every fixed $j$,
$$
 \sum_{11v<h\le12v} I_h^j(10v)
   \ll (1+v/L)\sqrt L\log_2(2L)+\log_2(2v).                    \tag{9}
$$

**An average over cuts.** For $1\le m<p$ use primes for
the independent list after the first $m$ gaps. Then
$$
 W_p=W'_{p-m}W_m,\qquad
 Y_p=Y_m+3^m 2^{-s_m}Y'_{p-m}.
$$
Reveal the right word $W_m$ completely. For the left word
reveal its length, its list at index $j-s_m$, and its first
$p-m$ trits of $Y'_{p-m}$. These data determine the original
conditioning for $a_p^j$ by Section 1. Given these data,
the digit at $p+1$ is a translate of digit $p-m+1$
on the left multiplied by a unit modulo three. Neither
operation changes $I$. Forgetting added observations can
only lower its expectation by convexity. Hence
$$
                 a_p^j\le\mathbb E\, a_{p-m}^{j-s_m}.
$$
Both $A_p$ and $\bar a_p$ are nonincreasing. For fixed $L$
and all sufficiently large $v$, each residue of $s_v$
modulo $L$ has probability at most $2/L$. Each gap law
modulo $L$ contains a uniform component of mass $L2^{-L}$,
and the probability of never selecting that component in
$v$ independent draws is $(1-L2^{-L})^v$. Consequently
$$
                         A_{13v}\le 2\bar a_{12v}.               \tag{10}
$$

Now give only $s_m,F_j(W_m),Y_m\bmod3^p$ on the right,
using the same left observations as before. The right
total fixes the left index. On each fiber of the combined
observations the two words are independent. Indeed after
fixing the right observations the left list is observed
with a deterministic index, so the fiber is a product.
The lower trits of both sums and $s_m$ fix the carry into
digit $p+1$. That digit is a translate of the right digit
plus the left digit times a unit. For independent digits
the exponential formula gives $I$ of the sum as the
product of the two values of $I$. Given the right observations,
the expected left factor is at most $A_{p-m}$. Forgetting
the extra conditioning gives
$$
                   a_p^j\le I_{p+1}^j(m)\,A_{p-m}.
$$
Set $m=10v$ and average over $11v\le p<12v$ and over
$j$. Use $A_{p-m}\le A_v$ and $\bar a_{12v}\le\bar a_p$.
Equations (9) and (10) yield, for all sufficiently large
$v$ depending on $L$,
$$
 \begin{aligned}
 A_{13v}
 &\le 2\bar a_{12v}
 \le \frac{2 A_v}{vL}\sum_{j=0}^{L-1}
                    \sum_{11v<h\le12v} I_h^j(10v)\\
 &\le C\frac{\log_2(2L)}{\sqrt L}\,A_v
 \end{aligned}
$$
with an absolute $C$. In particular no factor $L$ is lost
taking a maximum over the possible positions of the cuts.
Choose $L$ large enough that this coefficient is at most
$13^{-P}$. Iterating at powers of thirteen and using
monotonicity proves (8). The threshold for $L$ depends on
the requested power.

## 3. Comparing one input trit

Write $E_w f=2^{-w}\sum_{1\le x\le2^w}f(x)$. Let $Z_k^j$
consist of $F_j$ on the first $k$ departure bits of $x$
and the actual site $T^k x$. For each $P>2$, with $L$ as
in (8), all $1\le k\le w$, all $j$ and all $c\bmod3$,
$$
 \left\| E_w\big((3[x\equiv c\bmod3]-1)\delta_{Z_k^j(x)}\big)
                   \right\|_1
        \ll_{P,L} k^{1-P/2}+2^{k-w}.                            \tag{11}
$$
Here $\delta$ denotes unit mass. We detail the passage
from random gaps to uniform starts.

Each $k$-bit word gives one input class modulo $2^k$.
Indeed, adding $2^k$ to an input preserves these bits and
adds $3^p$ to $T^k x$ for a word with $p$ ones, by induction
through the steps. Thus the two lifts of each class have
opposite next bits, proving the assertion from $k=0$.
With $s_i$ the positions of its ones from the right, direct
composition gives
$$
        y=T^k x=\lambda_p x+Y_p,\qquad \lambda_p=3^p2^{-k},
$$
using $Y_0=0$. On this word with $x\equiv c\bmod3$ the
endpoints are precisely the integers
$$
 Y_p<y\le Y_p+\lambda_p2^w,\qquad
         y\equiv Y_p+\lambda_p c\pmod {3^{p+1}}.
$$
Indeed a displacement of $3\cdot2^k$ in the input gives
a displacement of $3^{p+1}$ in the endpoint, and the
interval imposes exactly the bounds on $x$.

Because $s_i\ge i$, $0\le Y_p\le(3/2)^p-1<3^p$.
Replace the interval by $(0,\lambda_p2^w]$ with the same
residue. At most two endpoints change per word. Thus the
class measure with factor three differs by $O(2^{k-w})$
from the average over fair words of the measure putting
mass $3\cdot2^{k-w}$ on each such endpoint with its word's
list. The norm per word is at most $1+3\cdot2^{k-w}$.
Only digit $p+1$ of the residue can depend on $c$.

For a fixed $p\ge1$, the subprobability of fair words with
$p$ ones is the independent gap law times
$[s_p\le k]2^{s_p-k}$, since a gap list has mass $2^{-s_p}$
and specifies the word by prepending $k-s_p$ zeros to
$W_p$. This weight is at most one and determined by $s_p$.
The list for the whole word is recovered by Section 1,
since the right end has not moved. Given the conditioning
in $a_p^j$, replace digit $p+1$ of $Y_p$ by an independent
uniform trit. For $u$ uniform on three digits,
$\|q-u\|_1\le\sqrt{2I(q)}$ by Cauchy–Schwarz. Hence the
cost after applying the weight and the endpoint measure
is $O_{P,L}(p^{-P/2})$ by (8) and the norm bound. The
result no longer depends on $c$. For fair words,
$\Pr(p<k/4)\le2^{k/4}(3/4)^k$, using $\mathbb E 2^{-p}$.
Discard this part and sum the errors over $k/4\le p\le k$.
Averaging the original three class measures gives the full
measure. This proves (11).

## 4. The fair prefix and the true continuation

Let $N=B/\gamma$, $R=B^{1/2+\epsilon}$,
$n_*=\lfloor N-R\rfloor$, $K=\lfloor B^{1/8}\rfloor$ and
$t_0=n_*-K$. For a fair walk $S$ from zero put
$$
               w_i=B-\gamma i+\tfrac{\theta}2 S_i.              \tag{12}
$$
Fix $A>0$, take $P>16(A+3)$, and take $L$ as in (8).
For the list through $n_*$ at any grid position, **together
with the site at $n_*$**, the following two laws differ by
$O_{\epsilon,A,L}(B^{-A})$ in first norm.

* Use the actual input uniform through $2^B$.
* Use fair steps through $t_0$. If any $w_i<\gamma R/2$
  through $t_0$, give arbitrary data. Otherwise draw $y$
  uniformly through $2^{w_{t_0}}$ given the steps. Append
  $K$ true steps from $y$, using $T^K y$ as final site.

Here and below a uniform sample through a real bound uses
the positive integers up to its floor. To see the transfer,
for functions bounded by one split $E_w$ according to the
first departure. The even branch gives
$\tfrac12 E_{w-1}f_-(u)$ with $u=Tx$. For odd departures
$u=3h+2$ from $x=2h+1$, so their contribution is
$$
 \tfrac12 E_{w+\theta-1}\big(3[u\equiv2\bmod3]f_+(u)\big)
                            +O(2^{-w}).
$$
The half unit added at the upper endpoint accounts for
the error. Normalizing $E_w$ costs $O(2^{-w})$ for large
$w$, as does normalizing either new interval.

At each stage condition on the fair prefix. The two
functions $f_\pm$ test the eventual list and site with
the indicated bit appended. There are still at least $K$
steps after this bit. The list of their first $K$ steps
with the grid induced by the final dates, and the site at
their end, determine the rest of the test. This follows
by concatenation with the known prefix and deterministic
continuation from the site. The induced index is fixed
by the remaining length. Thus (11) with $k=K$ removes
the trit condition. This gives precisely the two fair
extensions in (12).

Stop transferring on any prefix crossing the lower width
cutoff. The total weight stopped is its fair probability,
since every retained normalized branch now has weight
one half. Up to $t_0$, $B-\gamma i\ge\gamma R$. By the
fair maximal tail bound, the probability of a crossing
is $O(\exp(-c B^{2\epsilon}))$ for some $c>0$. For example,
reflect at the first negative crossing of $-c'R$ and use
the exponential moment bound $\cosh t\le e^{t^2/2}$ on
the terminal sum. The cost of arbitrary replacement on
these prefixes is at most twice their probability. On all
other prefixes the per-step comparison is uniform at
widths at least $\gamma R/2-1$. The sum of the costs
over $O(B)$ transfers is
$$
   O_{P,L}\big(B K^{1-P/2}+B2^{K-\gamma R/2}\big)
                              =O_{A,L}(B^{-A}).
$$
The comparison applies to every test bounded by one,
hence in first norm.

Forgetting the final site, the last $K$ bits in the second
law are within $O(2^{K-w_{t_0}})$ of fresh fair bits in
first norm on retained prefixes, by the parity bijection.
This proves the fixed-grid comparison. Concatenating all
pieces gives (1), with the implied constant there obtained
by fixing one admissible $L$. For an arbitrary admissible
fixed $L$ couple the lists to agree except with probability
at most half their first norm difference, by matching the
common mass and sampling the two words conditionally.
On agreement the two walks coincide at all cuts and at
the ends. At other dates their difference is at most $2L$.

For the upper records alone the dates of the strict
increases of the fair maximum are sums of independent
copies of the first passage time to one, stopped by the
observation horizon. Indeed each such passage is finite
almost surely by reflection, and after each passage the
unused bits are independent fair bits. Symmetry gives the
same law for the lower records alone. The joint comparison
uses the two histories of **one** walk.

## 5. The remaining tilted minimum

Use the identity, valid on every positive orbit,
$$
 \begin{aligned}
 \log_2 T^i x&=\log_2 x-\gamma i+\tfrac{\theta}2 D_i(x)+\mathcal R_i(x),\\
 \mathcal R_i(x)&=\sum_{\substack{0\le u<i\\ T^u x\ {\rm odd}}}
           \log_2\left(1+\frac1{3T^u x}\right)\ge0 .
 \end{aligned}                                                   \tag{13}
$$
This follows by multiplying the step ratios.

For $y$ uniform through $2^w$, let $\ell$ be the first date
minimizing $2^{i/128}T^i y$ over $i\ge0$ and $z=T^\ell y$.
The minimum is attained since $T^i y\ge1$. Uniformly for
$w\asymp R$ with fixed comparison constants, we have
$$
 \ell=w/\gamma+o_{\Pr}(\sqrt N),\qquad
 M_\ell(y)+|D_\ell(y)|=o_{\Pr}(\sqrt N),\qquad
                 \mathcal L(z)=\pi+o_{\ell^1}(1).               \tag{14}
$$
The last assertion is
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a)]]
at tilt $1/128$. To prove the time estimates, take
$0<\eta<1/2$ so small that
$(1/2+\epsilon)(1/2+\eta)<1/2$. Write
$U=w^{1/2+\eta}$ and $k=\lfloor w/\gamma-U\rfloor$.
Apply (1), already proved, at width $w$ and exponent
$\eta$. The fair maximal inequality and both histories
give
$$
 \max_{i\le k}|D_i(y)|=O_{\Pr}(\sqrt w),\qquad
                    \log_2 y=w+O_{\Pr}(1).
$$
The second estimate is immediate from uniform sampling.
Thus with probability tending to one (13) gives
$\log_2 T^i y\ge\gamma U/2$ for every $i\le k$. On that
event $\mathcal R_k(y)\ll k2^{-\gamma U/2}=o(1)$.
Consequently $\log_2 T^k y=\gamma U+O_{\Pr}(\sqrt w)$.
The law of $z$ is tight by L13778(a), so with probability
tending to one $z<2^{\gamma U/2}$. On the intersection of these
events $\ell>k$. Comparison of the tilted values at
$\ell,k$ gives
$$
       0\le\ell-k\le128\log_2 T^k y.
$$
Thus $\ell=k+O_{\Pr}(U)$. Since the walk has unit steps
and $U=o(\sqrt N)$, these bounds prove (14). All estimates
apply throughout the stated range as its lower endpoint
tends to infinity and $U/\sqrt N$ tends to zero uniformly.

## 6. Component laws at the critical time

A component consists of the starts whose orbits meet a
given orbit, with possibly different meeting dates. There
are countably many. Each such set $C$ is invariant in the
sense $x\in C\iff Tx\in C$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a),(b)]]
its natural density $d_C$ equals $\pi(C)$. These densities
sum to one, and each existing component has positive
density. Indeed after an odd departure the new site is
prime to three, as are all later sites. An odd departure
always occurs. Taking the tilted minimum from the new
site gives an odd site, since halving decreases the
tilted value at an even site. Its own tilted minimum is
at date zero. Such a site has positive $\pi$-mass by
the support statement of L13778(a).

Every orbit either enters a cycle or has distinct sites
and tends to infinity. The latter case is called escape.
Its total density $e$ is the sum over escaping components,
again by L13778(b). On escape the corrections in (13)
are bounded by an absolute constant, since
$\log_2(1+1/(3x))\le1/(3x\ln2)$ and
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the sum of reciprocals by 200 on each unbounded
positive orbit. Only this elementary part of L14150 is
used. For growth on a single orbit the weaker bound
$\mathcal R_i(x)\ll\ln(2+i)$ from distinctness would also suffice.

On a cycle of period $l$ with $j$ odd departures and odd
fraction $r_C=j/l$,
$$
                      2^l=\prod_{u\ {\rm odd\ on\ cycle}}(3+1/u).
$$
In particular $r_C<1/\theta$. For the component of one,
$r_C=1/2$. On any other cycle every odd site is at least
three, so $r_C\ge1/\log_2(10/3)$. Thus for
$\delta_C=2r_C-1$ and $\beta_C=1-b\delta_C$, where
$b=\theta/(2\gamma)$,
$$
 \delta_C=0,\ \beta_C=1\quad(C=C_1),\qquad
 0<\delta_0:=2/\log_2(10/3)-1\le\delta_C<1/b,\quad
                   0<\beta_C<1\quad(C\ne C_1\ {\rm cyclic}).
$$

Choose one representative $o_C$ per component. The
rescaled walks $D_{s\sqrt N}(o_C)/\sqrt N$, using linear
interpolation, are 1-Lipschitz and vanish at zero.
Compactness on successive bounded intervals and a diagonal
choice give the simultaneous locally uniform subsequential
limits $q_C$ of (2). Every fixed start in $C$ gives the
same limit. Indeed if two orbits meet at dates $i,j$, then
their excesses at equal times beyond $\max(i,j)$ differ by
at most $i+j+|i-j|$ by the shared tail and unit increments.
A constant bound also holds before these dates and for
the running maxima. On cycles $q_C(s)=\delta_Cs$ by
periodicity. On escape, (13) and $\log_2 T^t o_C\ge0$
give $s/b\le q_C(s)\le s$.

In Section 4 write $M=\max_{i\le t_0} S_i$, $D=S_{t_0}$.
We have $t_0/N\to1$, so by reflection
$$
 (M,D)/\sqrt N\ \Longrightarrow\ (H,Z),\qquad
 f_{H,Z}(h,z)=2(2h-z)\varphi(2h-z)[h>\max(0,z)].              \tag{15}
$$
Indeed for integers $h\ge\max(0,u)$ the number of walks
of length $t$ ending at $u$ with maximum at most $h$ is
$$
       \binom{t}{(t+u)/2}-\binom{t}{(t+2h+2-u)/2},
$$
where inadmissible lower indices give zero. Reflect after
the first visit to $h+1$ to count the excluded walks.
Summing on endpoint intervals and using the binomial
central limit theorem gives the limiting density in $z$
with $H\le v$ for $v>0$,
$$
             [z<v]\big(\varphi(z)-\varphi(2v-z)\big).
$$
Differentiating in $v$ gives (15), with total mass one.
In particular $H>Z$ and $H>0$ almost surely.

Now $w=w_{t_0}=\gamma R+o_{\Pr}(R)$ by (12). The discarded
prefixes have vanishing probability. Given the prefix the
fresh input at width $w$ therefore satisfies (14), apart
from an event of probability tending to zero. In particular
$z$ is asymptotically independent of the scaled fair pair.
Indeed on $\gamma R/2\le w\le2\gamma R$ its conditional
law differs from $\pi$ in first norm by a uniform $o(1)$.
We also have
$$
                    t_0+\ell=N+bD+o_{\Pr}(\sqrt N).             \tag{16}
$$
This follows by substituting (12) into (14). The sign in
front of $bD$ is positive.

By (15), $\Pr(M-D>K)\to1$, so the maximum through $n_*$
in the transferred law equals $M$ with probability tending
to one. Also $\Pr(M-D>M_\ell(y))\to1$ by (14) and (15).
This rules out any strict record from $t_0$ through the
residual minimum outside an event of vanishing probability.
For $n(a)=\lfloor N+a\sqrt N\rfloor$, append the true path
through this date. This is legitimate in Section 4 since
the list gives the endpoint excess and both global histories
through $n_*$, and the site there determines the future.

Put $Q_C(s)=\max_{0\le u\le s}q_C(u)$. Along the chosen
subsequence the pair of maxima at $n_*,n(a)$ divided by
$\sqrt N$ has limiting law
$$
                 \left(H,\ \max\{H,Z+Q_C((a-bZ)_+)\}\right),   \tag{17}
$$
where $C$ has law $(d_C)$ independently of $(H,Z)$.
To justify the record comparison as well, restrict $z$
to any finite set of $\pi$-mass at least $1-\xi$.
At a fixed such site, the scaled maximum of the excess
from the site converges locally uniformly in scaled
duration to $Q_C$. By (16) the available duration divided
by $\sqrt N$ is $(a-bD/\sqrt N)_++o_{\Pr}(1)$, a tight
variable. If the date precedes the minimum, count the
post-minimum part as having zero duration. In either
case the candidate level, measured from the global origin,
is
$$
      D+D_\ell(y)+ M_{(n(a)-t_0-\ell)_+}(z).
$$
When the minimum is still ahead, this convention cannot
add a strict record outside the preceding negligible
event. By (14)–(16), on the finite set the scaled level
and old maximum converge jointly to
$Z+Q_C((a-bZ)_+)$ and $H$, with the specified mixing
weights restricted to that set. Equality has probability
zero by the conditional density of $H$ given $Z$ and $C$.
The omitted probability is at most $\xi+o(1)$. Letting
$\xi$ tend to zero proves (17) and convergence of the
strict late-record probability to the probability that
the candidate level exceeds $H$.

## 7. Distance between the laws of maximum histories

Take either $n=n(a)$ or $n=\lfloor N+R\rfloor$. Both exceed
$n_*$ for large $B$. The probability of a fair strict
record after $n_*$ through $n$ is $o(1)$. The gap from the
fair endpoint to its maximum at $n_*$ divided by $\sqrt N$
has limit $H-Z>0$ by the same reflection argument. The
new fair segment has length $O(R)=o(N)$ so its maximum
divided by $\sqrt N$ tends to zero in probability.

Freeze each maximum history at $n_*$, extending it
constantly through $n$. The distance in first norm from
the unfrozen law is twice the probability of a strict
late record. For each prefix precisely that mass leaves
nonconstant tails and is added to the constant tail.
The two frozen laws differ by $o(1)$ by (1). The triangle
inequality in both directions therefore gives
$$
          \Delta_B(n)/2=\Pr(M_n(x)>M_{n_*}(x))+o(1).
$$
The critical formula in (3) follows from Section 6. For
$n=\lfloor N+R\rfloor$, (16) leaves $R+o_{\Pr}(R)$ steps
after the minimum. On each fixed site in $C_1$ the later
excess is bounded above. On every other fixed site it is
at least a positive multiple of the duration for all
sufficiently large durations by cycle drift or (13).
This exceeds the old gap $O_{\Pr}(\sqrt N)$ with probability
tending to one. Truncating to finitely many sites as before
proves the second limit in (3).

For $a>0$ the contribution of $C_1$ is zero and that of
any other component is strictly positive. For the latter,
take $Z$ near zero and $H$ sufficiently small and positive,
with $H>\max(0,Z)$. The lower bounds on $Q_C$ give a
positive margin throughout a smaller open set of positive
probability. Every such component has positive mass. This
proves the first vanishing test by subsequence compactness.

For $a\le0$ each cycle has $Q_C(s)\le s/b$. An escaping
orbit with $\log_2 T^t x=o(t)$ has $q_C(s)=s/b$ on every
subsequence by (13). All these candidates are bounded by
$\max(Z,a/b)<H$ almost surely. Conversely, if an orbit
has positive upper exponential growth rate, it escapes,
and (13) gives integers $t_j\to\infty$ with
$D_{t_j}(x)\ge(1/b+\zeta)t_j$ for some $\zeta>0$.
Fix $s>0$ with $a/b+\zeta s>0$ and take
$\sqrt N=t_j/s$. Along a profile subsequence,
$Q_C(s)\ge(1/b+\zeta)s$. At $Z=(a-s)/b<0$ the candidate
level is positive, so by continuity it exceeds $H$ on
a set of positive probability in (15). Since $d_C>0$,
the distance does not tend to zero. This proves the
second vanishing test.

## 8. Recovering weights from two maxima

Let $a>0$, $r=a/b$ and $0<v<\lambda<r$. On $H\le v$
we have $Z\le v$ and $a-bZ>0$. The old maximum cannot
reach $\lambda$. Every escaping component satisfies
$$
                    Z+Q_C(a-bZ)\ge r .
$$
On a cycle,
$$
         Z+\delta_C(a-bZ)=r-\beta_C(r-Z).
$$
This reaches $\lambda$ precisely when
$Z\ge r-(r-\lambda)/\beta_C$. Equality has probability
zero since $\beta_C>0$. Also $\Pr(H=v)=0$. Thus (17)
and the reflected endpoint density in Section 6 give
the right side of (4). It is the same on every profile
subsequence, which proves the ordinary limit. As
$\lambda\uparrow r$, each cycle term vanishes. Dominated
convergence gives $A_v(r^-)=c_v e$.

For the endpoint with bounded offset use the transferred
law of Section 4. On escape, $y\le 2^w$ and the uniform
bound on the correction in (13) give, with $n=n(a)$,
$$
 \begin{aligned}
 D+D_{n-t_0}(y)
 &\ge \frac2\theta
       \left(\gamma n-B+\log_2 T^{n-t_0}y-O(1)\right)\\
 &= r\sqrt N+\frac2\theta\log_2 T^{n-t_0}y-O(1).                \tag{18}
 \end{aligned}
$$
Here (12) cancels the initial $D$. Under the early maximum
restriction $M_{n_*}\le v\sqrt N$ the available time after
the minimum is at least $\tfrac12(a-bv)\sqrt N$ except on
a set of probability tending to zero, by (16) and $D\le M$.
On each fixed escaping site $z$ at the tilted minimum,
the terminal site therefore tends to infinity. Restrict
$z$ to a finite set as in Section 6. It follows that
every bounded change to the threshold $r\sqrt N$ gives
limiting escape contribution $c_v e$. The same lower
bound suffices for the smaller threshold $r\sqrt N-N^{1/4}$.
On each fixed cycle the limiting second maximum on
$H\le v$ lies strictly below $r$, with gap at least
$\beta_C(r-v)$. This excludes every cyclic contribution
at both kinds of threshold, by first restricting to
finitely many sites. These
arguments also justify the use of the actual escaping
or cyclic label. The site retained at $n_*$ determines
its component.

For $y<v$,
$$
             G_v'(y)=\varphi(2v-y)-\varphi(y).
$$
For $y\ge v$ the derivative is zero. Thus $G_v$ is
continuously differentiable and the left and right
derivatives of $G_v'$ at $v$ are $2v\varphi(v)$ and
zero respectively. The argument $r-(r-\lambda)/\beta$
equals $v$ exactly at $\lambda_\beta=r-\beta(r-v)$,
and has derivative $1/\beta$. On a compact subinterval
of $(v,r)$ the first derivatives and both one-sided
second derivatives of these composed functions are
bounded uniformly over $0<\beta\le1$. As $\beta\downarrow0$
the argument tends to $-\infty$ at least as fast as
$-c/\beta$ for some $c>0$, so Gaussian decay absorbs the
powers of $1/\beta$. Their first derivatives are uniformly
Lipschitz there, also across the joining point by
continuity. Since the weights are summable, differentiation
and one-sided difference quotients of the first derivative
pass through the mixture by dominated convergence.
This proves (5), including at accumulation points of the
frequencies. The only remaining cyclic mass is $d_{C_1}$
by the strict lower drift on extra cycles.

Finally fix $0<\eta<\delta_0$ and take
$\lambda=v+\eta(a-bv)$. Then $v<\lambda<r$ because
$\delta_0<1/b$. At $Z=v$ the lower bound
$Z+\delta_0(a-bZ)$ exceeds $\lambda$ strictly. Choose a
fixed $u<v$ sufficiently close to $v$ so it still does
for $u<Z\le v$. All components outside $C_1$ contribute
at least
$$
              \int_u^v\!\big(\varphi(z)-\varphi(2v-z)\big)\,dz>0
$$
times their mass. Each contributes at most $c_v$ times
its mass, and $C_1$ contributes zero. This gives (6).
