---
name: theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_proof
desc: |
  Exclude competing prefixes near the floor of a centered
  walk, lower its endpoint by about log base two of the
  depth, and bound the resulting density by cutting at a
  maximum. Test the rare event on overlapping dates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_proof

We prove [[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_index|L16038]]
directly. A list will determine both a real offset and a
ternary class. We control all competing lists for the class,
including lists with different gap totals.

## 1. Two gap laws

Let $H_i$ be the sum of the first $i$ gaps, $X_i=H_i-\theta i$,
$W_i=2^{-X_i}$, and $Y_i=\sum_{j=1}^i W_j/3$. The empty list
has $W_0=1$ and $Y_0=0$. On concatenation the weights multiply
and the new offset is $Y_i+W_iY'$, with $Y'$ the offset of
the appended part. Congruences of offsets use inverses of
two. At each fixed total $H_i$, distinct lists have distinct
integers $2^{H_i}Y_i$. For $i>1$, subtract $3^{i-1}$ and
take the valuation at two to recover the last gap, then
divide out that power of two and repeat. The total fixes
the first gap. Thus in a specified class modulo $3^i$ the
real offsets have spacing at least $W_i$ at that total.

Write $\Pr$ for the fair law of gap probabilities $2^{-g}$.
Use also independent geometric gaps with success probability
$p=1/\theta$ under $\Pr_*$. With $h_*=-\ln p-(\theta-1)\ln(1-p)$,
the two probabilities of a list of length $i$ are
$$
       3^{-i}2^{-X_i},\qquad e^{-h_*i}2^{-a X_i}.
$$
Here $a=-\log_2(1-p)>1$, and $I=\ln3-h_*>0$ since
$h_*/\theta$ is binary entropy in nats at $p>1/2$.
Under the fair law $R_i(v)$ is the sum of $W_i$ over lists
in class $v$. For any length $l$ the part with $H_l>10m$,
$m\ge l$, is at most $6^l(3/4)^{10m}$, since
$\mathbb E(4/3)^g=2$.

## 2. A centered walk above a floor

Under $\Pr_*$, $X$ is centered. Put $u_j=(1+j)^{-3/2}$.
For $x,y\ge0$ the probability $G_j(x,y)$ of going from
$x$ to exactly $y$ in $j$ steps without visiting negative
heights satisfies
$$
                     G_j(x,y)\ll(1+x)(1+y)u_j .                \tag{5}
$$
For either sign of the increments, survival for $j\ge1$
steps from $x$ has probability $O((1+x)/\sqrt j)$. To see
this for $x<\sqrt j$, stop at a negative height or a height at least $\sqrt j$.
The stopping time has finite mean by considering blocks
of consecutive downward steps. On each side the overshoot
has bounded first and second moments conditional on that
exit, by bounded jumps on one side and the geometric tail
on the other. Stopping the position martingale gives upper
exit probability $O((1+x)/\sqrt j)$. Stopping its square
minus elapsed variance gives expected time
$O((1+x)\sqrt j)$ by the same bounds. These identities
follow first at bounded times and then by passage to the
limit, since the position before exit is bounded. Markov's
inequality proves the survival estimate.

Require survival in the first third and backward survival
from $y$ in the last third. The middle third must then give
one specified total. For $m$ gaps the probability of a
total $t\ge m$ is
$\binom{t-1}{m-1}p^m(1-p)^{t-m}$. Successive ratios put its
maximum at $m/p+O(1)$, and Stirling's formula gives
$O(m^{-1/2})$ there and $\gg_C m^{-1/2}$ throughout
$|t-m/p|\le C\sqrt m$ for large $m$. Independence gives
(5), increasing the constant for short lengths. We use
$\sum_{i=0}^j u_i u_{j-i}\ll u_j$, by splitting at $j/2$.

## 3. Controlling every competitor to a bridge

At length $n$ take the lists with $X_i\ge0$ throughout
and $H_n=\lceil\theta n\rceil$. Their $\Pr_*$ mass is
$\gg u_n$. Of the $n$ rotations counted with multiplicity
at least one starts at a minimum of the running sums and
works. Use the central estimate above and rotation invariance.
Also $\mathbb E_*[Y_n\mathbf1_{\rm bridge}]\ll u_n$.
Indeed, at time $i$ and height $x\ge0$, (5) on both sides
costs $O((1+x)^2u_i u_{n-i})$. Sum against $2^{-x}/3$
over unit-spaced $x$, then convolve. Hence we may keep
$Y_n\le B$ for a fixed large $B$ and retain mass $\gg u_n$.

For each specified $v\bmod3^i$, the mass of these bridges
with $Y_i=v\bmod3^i$ is
$$
                          \ll_B e^{-h_* i}u_{n-i}.              \tag{6}
$$
At height $x=X_i$, spacing permits at most $1+B2^x$
prefixes. Each costs $e^{-h_* i}2^{-ax}$ times a continuation
probability $O((1+x)u_{n-i})$ by (5). Sum using $a>1$.

A competitor is any list in the same final class. Its
prefixes agree in the corresponding lower classes. First
discard bridges sharing a prefix class with any list at
its first crossing $X_i<-d$, for a large fixed integer
$d$. The total $\Pr_*$ mass of crossing prefixes at date
$i$ is $O((1+d)u_i)$ by (5) at $i-1$ with heights shifted
up by $d$, since a downward jump has size less than one.
Each prefix costs at least $e^{-h_* i}2^{ad}$. By (6) and
convolution the discarded mass is $O_B((1+d)2^{-ad}u_n)$.

Next consider competing prefixes that stay above this
floor. For $m\ge1$ integral count visits at positive
dates to $0\le d+X_j\le m$. The mass of prefixes ending
there at $i$ with at least $N$ visits is bounded by
$$
      \ll_d (1+m)^3 u_i\exp\{-cN/(1+m)^3\}                     \tag{7}
$$
for $N$ at least a large constant times $(1+m)^3$.
In fact prescribe $t$ intermediate visits before $i$.
Between successive visits at distance $j$, summing (5)
over the strip costs at most $C(1+m)^3u_j$, with a factor
$1+d$ allowed for the first segment. Summing over spacings
by convolution costs at most
$(1+d)(C'(1+m)^3)^{t+1}u_i$. Each qualifying path was
counted at least $\binom{N-1}t\ge((N-1)/t)^t$ times.
Take $t=\lfloor (N-1)/(2C'(1+m)^3)\rfloor$ to obtain (7).

Use $N=\lceil L(1+m)^4\rceil$ for a large fixed $L$.
Each offending prefix has probability at least
$e^{-h_* i}2^{-am}$. Excluding its class by (6), and
summing (7) over dates and strips, costs at most
$$
        C_{B,d}u_n\sum_{m\ge1}(1+m)^3 2^{am}e^{-c L(1+m)} .
$$
Choose first $d$, then $L$, so that the two exclusions
together remove less than half the retained lower bound.
On every remaining class, every competing list has
$W_i\le2^d$ and $Y_n\le B'$ for an absolute $B'$. Indeed
in $m-1\le d+X_j\le m$ at most $\lceil L(1+m)^4\rceil$
terms occur, each with $W_j\le2^{d+1-m}$. This argument
uses every prefix length, so a late return to the strip
is covered.

## 4. Lowering the endpoint

Set $A=\lfloor\log_2 k\rfloor$, $r=A^2$, and $n=k-r$,
for $k$ large. Append to the surviving bridges $r$ gaps
of total $\lceil\theta r\rceil-A$, with all partial centered
sums in this last piece at least its final sum. This costs
$\gg r^{-3/2}$ under $\Pr_*$. The displacement is
$-\sqrt r+O(1)$, and the rotation argument applies to the
reversed increments starting at a maximum, all reversed
partial sums then being nonpositive.

The resulting lists have mass $\gg k^{-3/2}r^{-3/2}$
under $\Pr_*$. They satisfy
$$
 H_k=u_0=\lceil\theta n\rceil+\lceil\theta r\rceil-A,\qquad
 X_i\ge-A,\qquad W_k\ge k/8 .
$$
Furthermore $Y_i\le B'+rk$ for every prefix. For $i>n$
the mass on any specified prefix class is at most
$C(1+r)e^{-h_* i}2^{aA}$. Indeed sum
$(1+(B'+rk)2^x)e^{-h_* i}2^{-ax}$ over the possible
$x\ge-A$, and use $k<2^{A+1}$.

Let $d'=\lceil20\log_2 A\rceil$. A competitor first going
below $-A-d'$ at $i>n$ belongs to a set of at most
$$
         C(1+A+d')k^{-3/2} e^{h_* i}2^{-a(A+d')}
$$
prefixes by (5) as in Section 3. Earlier crossings are
already excluded. Discarding all these classes costs
$O(r(1+r)(1+A+d')k^{-3/2}2^{-ad'})=o(k^{-3/2}r^{-3/2})$.
Every competitor now satisfies $W_i\le 2^{A+d'}$ throughout.

There is a polynomial $P(A)\ge 2$ tending to infinity such
that the remaining set $\mathcal G$ of lists satisfies
$$
    \Pr(\mathcal G)\ge e^{-Ik} k^{-a-1/2}/P(A),\qquad
    R_k(Y_k)\le kP(A)\quad\text{on }\mathcal G .               \tag{8}
$$
For the first assertion multiply the tilted mass by
$e^{-Ik}2^{(a-1)X_k}$, using $-A\le X_k<2-A$.

For the second fix a retained class. Totals above $10k$
cost exponentially little. If $W_j\le1$ for $n<j\le k$,
the competitor has $Y_k\le B'+r/3$, so spacing bounds
its group's summed weight by $1+B'+r/3$ per total.
Otherwise take the last maximum $W_i>1$ on $n<i\le k$.
There are $r$ possible dates and $O(A)$ possible totals
$H_i$ at each since $1<W_i\le 2^{A+d'}$. At fixed date
and total, $Y_i\le B'+rW_i/3$ and its class is fixed.
Spacing permits $O(1+r)$ prefixes. For each prefix the
suffix of length $l=k-i$ has a prescribed class modulo
$3^l$ by concatenation. All its relative weights are at
most one, and its relative offset is at most $r/3$. Its
summed relative weight is $O((1+r)^2)$ by spacing for
totals through $10r$ and the tail bound of Section 1
above $10r$. This includes the empty suffix. Multiply by
$W_i\le 2^{A+d'}$ and sum over the indicated choices.
Enlarging the polynomial gives (8).

## 5. A test on more trits

Append further independent fair gaps, stopping the first
time their relative multiplier reaches $M P(A)$, with
$M$ a large fixed constant. Require this by
$J=\lceil C_M\ln P(A)\rceil$. The fair success probability
of this extension is $\gg_M 1/P(A)$. Under the alternative
gap law $3\cdot4^{-g}$ the log multiplier has positive mean
$\ln3-(4/3)\ln2$. Thus for sufficiently large $C_M$ the
crossing probability is at least $1/2$ for large $k$. On
each stopped list the likelihood ratio to fair gaps is
its multiplier, at most $3M P(A)/2$.

Call the occurrence of $\mathcal G$ followed by this
crossing a success. Let $q$ be its fair probability and
$E$ the union of the corresponding offset classes, each
taken at the stopped length $k+l$. The stopped lists are
disjoint as gap events. Their classes may overlap. Still,
by (8) and $W_{k+l}\ge MkP(A)/8$ on each such list,
$$
 \int_E R_{k+J}\ge q\ge c_M e^{-Ik}k^{-a-1/2}/P(A)^2,\qquad
 \int_E R_k\le \sum_{\rm success} kP(A)3^{-k-l}\le 8q/M.       \tag{9}
$$
Here and below integrals over ternary classes use Haar
probability. Take $M\ge 32$. The norm difference is at
least $3q/4$. By projection the relative entropy is
$D_{k+J}-D_k$. On coarsening to $E$ and its complement
it is at least $(\ln4-1)q$, using the nonnegative
integrand $s\ln(s/t)-s+t$ on the two masses.

Both one-step increments decrease weakly. Indeed $R_j$
is obtained from $R_{j-1}$ by the same transfer at
every step, namely the law of $v\mapsto(3v+1)/2^g$
for a fair gap. This contracts the sum norm. For entropy
write $V_j=Y_j\bmod3^j$. Given $g_1$, $V_j$ is an
injective function of the independent tail offset modulo
$3^{j-1}$. The entropy chain rule gives
$$
            D_j-D_{j-1}=H(g_1\mid V_j)-\ln(4/3).               \tag{10}
$$
Conditioning on one more trit decreases the right side.
Divide the two bounds from (9) by $J$ to get the two
one-trit assertions of (2), allowing powers of $\ln k$.

## 6. Overlapping dates

We give a common test for two transfers. Start with a
probability density $f$. Suppose the forward operation has
density transfer $P_0$, with $P_0 f\ge \lambda f$ for
$0<\lambda\le1$. At each step keep fraction
$\lambda f/(P_0 f)$ at the arrival point, zero if the
denominator vanishes. The live density at date $t$ is
$\lambda^t f$. Continue the underlying process after death.

In both applications the ternary coordinate updates by
$v\mapsto(3v+1)/2^g$, and after $b$ initial steps the
gaps are independent with probabilities
$$
             p_\beta(g)=(2^\beta-1)2^{-\beta g},
             \qquad 1-k^{-2}\le\beta\le1 .
$$
Suppose the ternary marginal of $f$ is constant at depth
$k$ and $\lambda^{-(b+k)}\le3$. Since
$\lambda^{b+k} f\le P_0^{b+k} f$, projecting to $k$ trits
bounds that marginal by three times the density $R_k^\beta$
formed with these gap probabilities. Indeed the last $k$
gaps read backwards determine the low $k$ trits. At totals
through $10k$ their probability ratio to fair gaps lies
between $1/2$ and $2$ for large $k$, by the formula for
$p_\beta$. The higher totals cost exponentially little
even times $3^k$, by the moment at $4/3$ tending to $2$.
Thus on $E$ the initial marginal is at most $9kP(A)$.

At date $t\ge b+k+J$ test the last $k+J$ gaps **in reverse
order**, using the stopped success event of Section 5.
Its probability $q_\beta$ lies between $q/2$ and $2q$,
since the stopped lists have length at most $k+J$ and
total at most $\theta(k+J)$. Success forces the arrival
point into its stopped class. Summing class volumes as
in (9) bounds the probability of success while alive by
$72q/M\le q_\beta/4$, choosing $M\ge 576$.

If success recurs $j$ dates later, $1\le j\le k$, the new
$j$ gaps have total at most $u_0-\theta(k-j)+A\le\theta j+2$.
The retained part is the first $k-j$ gaps of the older
reading and both $k$-gap totals are $u_0$. The new gaps
are independent of the older event. Their mean is at least
two, so a fixed small negative exponential moment gives
conditional probability at most $C_1 e^{-c_1 j}$ uniformly.
Test from $b+k+J$ through $b+2k+J$ at constant spacing
$w$ with $\sum_{t\ge1} C_1 e^{-c_1tw}\le1/4$. With $N$
tests, two-term inclusion-exclusion gives probability at
least $3Nq_\beta/4$ of some success. The probability of any
live success is at most $Nq_\beta/4$. Hence
$$
          (b+2k+J)(1-\lambda)\ge 1-\lambda^{b+2k+J}
                               \gg kq .                       \tag{11}
$$

## 7. The three-lift rows

For feasible $\beta$ in (1) extend $c$ to the ternary
integers by $f=c$ on $E_k$, $f(y)=2^{-\beta}c(2y)$ on
$1\bmod3$, and zero on multiples of three. Then
$$
 f(y)\le 2^{-\beta}f(2y)
   +\mathbf1_{y\equiv2\bmod3}(3/2)^\beta f((2y-1)/3).
$$
On $2,5,8\bmod9$ the divided argument is respectively
$1,0,2\bmod3$, so substituting the extension dominates
the minimum in (1) on every lift. For $\beta>0$ iteration
on the first term gives
$$
 f(y)\le\sum_{g\ge1,\ 2^gy\equiv1\bmod3}
       (3\cdot2^{-g})^\beta f((2^gy-1)/3).
$$
Normalize $f$ to mean one. The right side is $sP_0 f$
with $s=3^{\beta-1}/(2^\beta-1)$ for the forward transfer
of Section 6, since each branch compresses ternary volume
by three. Hence $s\ge1$. For $1-k^{-2}\le\beta\le1$,
$\lambda=1/s$ has $\lambda^{-k}\le3$ for large $k$ and
$1-\lambda\ll1-\beta$. Apply (11) with $b=0$. This
excludes $\beta=1$. Any $\beta>1$ would give feasibility
at one by raising (1) to the subadditive power $1/\beta$.
Smaller $\beta<1-k^{-2}$ already have sufficient deficit.
This proves (2) on taking the supremum.

## 8. Additional residue and phase data

Use product probability on odd binary integers (normalized
Haar), ternary integers, residues modulo $Q$, and the phase
circle of length $P$, uniform in each factor. The forward
gap is $g=v_2(3x+1)$ from the binary coordinate, finite
almost surely. Send every arithmetic coordinate to
$(3x+1)/2^g$ and add $\theta-g$ to the phase. The transfer
$\mathcal L$ sums over $2^gy\equiv1\bmod3$ with weights
$3\cdot2^{-g}$, inverse arguments $(2^gy-1)/3$, and the
opposite phase shift. The binary branch has mass $2^{-g}$
and maps uniformly onto odd binary integers. The coprime
modulus and phase actions preserve measure.

Every fixed residue combination and phase is approached
by arbitrarily large odd integers, since intervals of fixed
positive logarithmic width grow without bound in length.
Thus the table $f$ is nonnegative and has positive integral.
Taking limits in the integer inequality gives
$\mathcal L f\ge(1-\delta)f$. For each fixed gap one
can first fix the extra trit needed for the division,
and the tails are uniformly geometric since $h$ is bounded
at infinity. Normalize $f$ to mean one.

For any density with at most $b$ free binary digits, after
$b$ gaps all subsequent gaps are independent and fair.
In fact a gap list of total $H$ fixes a binary class modulo
$2^{H+1}$ mapping uniformly onto odd binary integers by
composition. When $H\ge b$ the initial density is constant
in the binary variable on that class, even given all other
initial coordinates. This gives Section 6 with $\beta=1$.
If $\delta<1/(2(b+k))$ then
$(1-\delta)^{-(b+k)}\le 2$, so (11) gives (4). Larger
$\delta$ satisfy (4) directly.

Finally put $m=b+k+1$, $\lambda=1-\delta$. Project
$\mathcal L^m f\ge\lambda^m f$ to $k+1$ trits and to
$k$ trits. The two left densities are $R_{k+1}$ and
$R_k$, the right densities coincide after lifting, and
both differences have mass $1-\lambda^m$. This proves
the norm bound in (3).

Write $p_j=\Pr(Y_j=-1\bmod3^j)$, $p_0=1$. Prepending
gap one gives $p_{j+1}\ge p_j/2$. Also $p_j\le(2/3)^j$,
as successive inverse steps require a prescribed gap
parity or are impossible. Set $u=\mathcal L f-\lambda f$.
It has mass $\delta$ and still uses at most $b$ free binary
digits. Evaluate
$$
       \mathcal L^m f=\lambda^m f+
                   \sum_{j=0}^{m-1}\lambda^{m-1-j}\mathcal L^j u
$$
on the class $-1\bmod3^{k+1}$. The first term gives at
most $p_k/3$ by projection, and the term from date $j$
at most $\delta p_{\max(0,j-b)}$ by the available fresh
trits. Hence
$2^{-k}/6\le p_{k+1}-p_k/3\le\delta(b+3)$.
This implies the remaining bound of (3).
