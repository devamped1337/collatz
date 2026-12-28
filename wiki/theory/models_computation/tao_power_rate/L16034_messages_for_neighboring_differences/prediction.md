---
name: theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/prediction
desc: |
  Convert posterior prediction to a Gaussian integral
  over two oriented intervals. Optimize one bit even
  for unequal class sizes. Stopping the four counts
  gives a bound without prescribed digits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/prediction

***

For (2) to (4) of [[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_index|L16034]],
use the survival law, affine comparisons, and notation
in Sections 1 and 2 of the [proof of (1)](_proof.md).
All low words in this argument have the law given $A$
unless stated otherwise.

## 1. The scale of a difference

Use $F=f$ in the mark experiment. Put
$$
 b_u=\begin{cases}
 1/(5u)&\text{for the finite threshold},\\
 4V\sqrt{\gamma/\pi}/\sqrt B&\text{for the mark}.
 \end{cases}
$$
For two low words and any choice of a row from each,
write $e,e'$ for the prefix counts. Order the records
by increasing count, let $d=|e-e'|$, and let $q$ be
the second site minus $3^d$ times the first. For a row
with count $e$ call $(e-u/2)/\sqrt u$ its coordinate.
We first restrict to nonwrap words whose coordinates
are bounded by a fixed $K$ in absolute value and whose
prefix offsets are at most $u^4$. Each such record has
site at most $2^{au+O_K(\sqrt u)}$, so
$|q|\le 2^{au+O_K(\sqrt u)}$ as well.

For these rows, the mean over the common decoder data
$D$ of the squared difference of $F$ at the two original
starts equals
$$
                  b_u\big(L(d,q)+o_K(\sqrt u)\big).            \tag{12}
$$
For marks this follows from (7) with $w=B-u$, since
$d=O_K(\sqrt u)$, the rows avoid defects until the cut,
and $L=O_K(\sqrt u)$ here. For the finite test the
exact value is $b_u\mathbb E|G_{4u}|$ by summing over
$h$. Indeed the next $4u$ bits of $m$ are fair.

To replace this mean by $L$, restart (5) at time
$l=4u$. If the two counts since the cut are $k_1,k_2$
and their offsets are $E_1,E_2$, the signed gap is
$g=d+k_2-k_1$. The new intercept before ordering is
$$
         3^{k_2}2^{-l}q+E_2-3^gE_1.
$$
Its absolute value divided by $1+3^g$ is unchanged
by reordering. Except on probability $o(1)$ the
offsets are at most $u^4$ and $k_2=l/2+O(u^{2/3})$.
The first term is then $o(1)$ since $4\gamma>a$
by $3^5<2^8$. Thus the normalized intercept is
$O(u^4)$ there, and its log size is always $O(u)$
by the offset update. By (5) the expected excess of
the restarted distance above $|g|$ is $o(\sqrt u)$.
The initial distance is its average before subtracting
$|g|$, proving (12).

Within a single neighboring pair, on the same good
words,
$$
 |q|\le 3^{\max(j_0,j_1)}2^{-u}
             +(1+3^{|j_1-j_0|})u^4 .
$$
Hence $L(d,q)=d+o(\sqrt u)$ there. On arbitrary
words, including wraps,
$$
          \mathbb E_D Y^2\ll b_u(\sqrt u+|j_1-j_0|).            \tag{13}
$$
This follows from the fair survival bound in Section 1
of the proof for marks, and from the second moment of
the next $4u$ gap increments for the finite test. The
constant can depend on the fixed mark. Thus by (8),
the conditional second moment bound there, and
Cauchy–Schwarz, we have
$$
        \mathbb E_*Y^2=(\sqrt\pi/2+o(1))\,b_u\sqrt u.            \tag{14}
$$
Indeed the rescaled gap converges in mean absolute
magnitude to $\mathbb E D_0=\sqrt\pi/2$. Wraps and
large offsets cost $o(1)$ probability after conditioning
by (6). First let $u$ grow, then $K$ grow.

Draw $v,w$ independently given the data $P,M,C$ under
survival, with a common fresh $D$ afterwards. If no
digits are given, $P$ is constant. The numerator of
$c$ is $\mathbb E_*Y_vY_w$, using the same $D$ in
both contrasts. Here and below a subscript identifies
the low word. Both draws have the original surviving
marginal. In this numerator exceptional words may
also be dropped by (13), since $2|Y_vY_w|\le Y_v^2+Y_w^2$.
This bound handles events involving both words by the
second moments of both rescaled gaps and independence
of $D$.

## 2. Rows from different draws

Set $\lambda=a-r$, $\rho=\lambda/\gamma$, and write
$\ell_\rho(t)=\mathbb E|t+\sqrt{\rho/2}\,Z|$ for a
standard normal $Z$. For a row from each draw, with
coordinates $z_i,z'_j$, we claim that on the good
words of Section 1,
$$
     L(d,q)/\sqrt u=\ell_\rho(z_i-z'_j)+o_{\Pr}(1).             \tag{15}
$$
That is, the probability of a violation there by any
fixed amount tends to zero. The left and right sides
are bounded there for fixed $K$.

The shared digits give $|v-w|<2^{u-\lfloor ru\rfloor}$.
Subtracting the two affine expressions yields
$$
 |q|\le 3^{\max(e,e')}2^{-u}(2^{u-\lfloor ru\rfloor}+1)
                      +(1+3^d)u^4\le 2^{\lambda u+o(u)}.
$$
Use the box bound of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406, Balls]]
at radius $\sqrt u$ and parameter $\rho+\epsilon$.
This gives the upper estimate by taking a convergent
subsequence of $d/\sqrt u$ and sending $\epsilon$ to
zero. For $\rho=0$ the degree bound gives the reverse.

For $\lambda>0$ the conditional atom bound
$$
       \Pr_*(v\mid P,M,C)\le 2^{-u+\lfloor ru\rfloor+o(u)}    \tag{16}
$$
holds at the sampled word with probability $1-o(1)$.
Indeed before receipt of $M$ we have mass
$1/(2^up_u)$ per surviving word before specifying $P$.
The sampled prefix has probability at least
$2^{-\lfloor ru\rfloor-\sqrt u}$ except on probability
at most $2^{-\sqrt u}$ by summing over prefixes.
The binary log ratio of the posterior word probability
after the message to that before the message has
expectation $I_*(v;M\mid P,C)=o(u)$. Its probability
of falling below $-t$ is at most $2^{-t}$ by summing
posterior masses against the prior ones. Its negative
part therefore has bounded mean, and Markov's
inequality applied to the positive part proves (16)
with a deterministic sublinear tolerance.

Fix $P,M,C,w$ and the possible first count $e$. The
map from its site to $q$ is injective with ties ordered
by the fixed row indices. By
[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_proof|L16033, Section 2, (6)]]
with $n=u$ and $t=\lambda$, there are at most
$2^{(\lambda-\eta)u}$ sites violating the lower
bound in (15) by any fixed positive amount, for
some $\eta>0$ depending on that amount and $K$.
Each such site permits at most $2^{\gamma u+o(u)}$
good words by the affine interval bound of Section 4
of the proof. Sum over at most $u+1$ counts and use
(16), unchanged by specifying $w$ because of posterior
independence. The exponent per $u$ is at most
$\lambda-\eta+\gamma-1+r+o(1)=-\eta+o(1)$.
This proves (15).

## 3. A kernel on intervals

For $\rho>0$ define
$$
 K_\rho(z,z')=
 \int_{z_0}^{z_1}\int_{z'_0}^{z'_1}
        \frac{\exp(-(s-t)^2/\rho)}{\sqrt{\pi\rho}}\,dt\,ds
$$
with oriented integrals. For $\rho=0$ use the length
of intersection times the two orientation signs.
The identity
$$
 2K_\rho(z,z')=\ell_\rho(z_1-z'_0)+\ell_\rho(z_0-z'_1)
              -\ell_\rho(z_1-z'_1)-\ell_\rho(z_0-z'_0)
$$
follows by integrating the second derivative of
$\ell_\rho$ or by continuity at zero. The same
four-term combination of squared differences of
$F$ is twice $Y_vY_w$. Apply (12), (14), and (15),
then remove the restriction to good words as in
Section 1, using $|K_\rho|\le|z_1-z_0|$. We obtain
$$
                c=\frac{\mathbb E_*K_\rho(z,z')}{\sqrt\pi/2}
                      +o(1).                                    \tag{17}
$$

This kernel is the inner product of the signed
interval indicators convolved with the centered
normal density of variance $\rho/4$, with no
convolution at zero. Thus by Cauchy–Schwarz and
equal marginals the numerator on the right is at
most $\mathbb E_* K_\rho(z,z)$, attained by sending
both counts. The diagonal is
$\ell_\rho(z_1-z_0)-\ell_\rho(0)$. By (8) and
the moment bound its expectation tends to
$$
 \int_0^\infty e^{-t^2}\operatorname{erf}(t/\sqrt\rho)\,dt
           =\frac1{\sqrt\pi}\arctan(1/\sqrt\rho).
$$
Indeed $\ell_\rho'(t)=\operatorname{erf}(t/\sqrt\rho)$
for $t>0$, and differentiating the integral in
$1/\sqrt\rho$ gives the identity from its value
at zero. Take the continuous limit when $\rho=0$.
This proves (2). At $r=0$ with no message the
independent orientation signs give zero in (17)
by (8). Quantizing both coordinates on a grid
with step $1/k$ on $[-k,k]$ and clipping outside
gives expected absolute error $O(1/k)$ in each
by the second moments. Take $k\to\infty$ slowly
enough for the $O(k^4)$ messages to fit any
diverging budget and have log size $o(u)$. Both
draws have the same quantized endpoints. The
four-term identity and the Lipschitz bound for
$\ell_\rho$ give the diagonal limit.

## 4. Optimizing a single bit

Take $r=0$, $\rho=a/\gamma$. It suffices to fix
the coins since a shared randomized rule averages
the numerators for fixed coins with the same
denominator. Consider any sequence of bits and
take a convergent subsequence of their joint laws
with $z$ by (8). In the limit let $g_\pm(c,d)$
be the conditional probabilities of output one
given $C_0=c,D_0=d$ and orientation $\pm1$.
Put $p_1=\Pr_*(M=1)$ in the limit, swapping
names to make $p_1\le1/2$. If $p_1=0$, the small
class contributes zero in the limit by the moment
bound and the other gives the no-message limit.
Otherwise the two conditional product laws converge
separately since the bit is discrete. The kernel
is continuous with absolute value bounded by the
first interval's length, so the corresponding
means converge.

Write $K^+$ for the kernel of the two increasing
intervals with endpoints $(c\pm d)/2$ and
$(c'\pm d')/2$, using independent copies of
$(C_0,D_0)$. With $\Delta=g_+-g_-$, the limiting
mean kernel in (17) is
$$
         \frac{\mathbb E K^+\Delta\Delta'}{4p_1(1-p_1)}.
$$
Indeed the signed weight in class one before
normalizing is $\Delta/2$, and in class zero
it is $-\Delta/2$. The expected indicator of
one increasing interval at $t$ equals
$\mathbb E\exp(-(2t-C_0)^2)=e^{-2t^2}/\sqrt2$.
Completing squares against the Gaussian kernel gives
$$
 \begin{aligned}
 M_0&=\mathbb E K^+=\frac{\sqrt\pi}{4\sqrt{1+\rho}},\\
 G(c,d)&=\frac{\mathbb E(K^+\mid c,d)}{M_0}
       =\frac1{M_0\sqrt{2+4\rho}}
       \int_{(c-d)/2}^{(c+d)/2}e^{-2t^2/(1+2\rho)}\,dt .
 \end{aligned}
$$
For the sign bit $\Delta=1$ and $p_1=1/2$ since
the limiting length is positive almost surely.
Thus (17) gives $\sqrt\gamma/2$.

To prove optimality put $w=|\Delta|$ and $b=\mathbb E w$.
Since $b\le 2p_1$, it suffices to prove
$$
           \mathbb E K^+ w w'\le M_0 b(2-b).                    \tag{18}
$$
We have $19/5<\rho<4$ by $3^{12}>2^{19}$
and $3^5<2^8$. For $b\le1/2$ use
$K^+\le dd'/\sqrt{\pi\rho}$ and
$(\mathbb E D_0 w)^2\le\mathbb E D_0^2\,\mathbb E w^2\le b$.
After division by $M_0$ the resulting bound is
$(4/\pi)\sqrt{1+1/\rho}\,b<3b/2$ for $b>0$, sufficient
by $\pi>3$. At $b=0$ both sides vanish.

For $b\ge1/2$ put $\delta=1-b$. Dropping $w'$ from
the upper estimate reduces (18) to
$\mathbb E G(1-w)\ge\delta^2$. Jensen's inequality
inside the integral for $G$ gives
$$
 G(c,d)\ge \sqrt{7/5}\ d\,\exp(-c^2/17-d^2/51).
$$
Indeed the interval mean of $t^2$ is $c^2/4+d^2/12$,
$2+4\rho>17$, and $16(1+\rho)/(\pi(2+4\rho))>7/5$
by $\pi<22/7$. For $0<s\le19/20$ split at $D_0=1$.
On the lower part the event $D_0 e^{-D_0^2/51}<s$
requires $D_0<se^{1/51}$. Above one it requires
$D_0^2>51\ln(1/s)$. Hence
$$
 \Pr(D_0 e^{-D_0^2/51}<s)
 \le e^{2/51}s^2+s^{51}\le(113/100)s^2
$$
by $e^{2/51}\le51/49$ and
$51/49+(19/20)^{49}<113/100$. The last bound on
the probability is trivial for larger $s$.
Independence and $\mathbb E e^{2C_0^2/17}=\sqrt{17/15}$
give $\Pr(G<t)\le(113/140)\sqrt{17/15}\,t^2\le8t^2/9$
for $t>0$. Integrating
$\mathbb E((1-w)\mathbf1_{\{G\ge t\}})\ge(\delta-8t^2/9)_+$
gives $\mathbb E G(1-w)\ge\delta^{3/2}/\sqrt2\ge\delta^2$.
This proves (18) even for unbalanced messages.

## 5. Arbitrary alphabets

Take fixed $0\le r<a$, $\lambda=a-r$. We prove (3)
by giving the decoder the two counts and the flag
of event (9) with $\delta=4$, $K=5$. Use that event
throughout this section. Its relative probability in
the surviving law has a fixed positive limit by (8).
The conditional risk on this event times its probability
is a lower bound on the original risk. Take independent
posterior copies given the message, coins, flag, and
counts. Label their rows $1,2,3,4$ as in Section 3
of the proof. Use a fair suffix through $4u$.

For the aligned rows $1,3$ we claim
$$
                  Q_{13}(4u)\ge\lambda u/8
                  \quad\text{with probability }1-o(1).         \tag{19}
$$
The analogue of (16) with exponent $-u+ru+o(u)$
holds for the first word given all posterior data,
the second word, and the fair suffix. In fact there
are only $2^{ru+o(u)}$ message and count classes
for fixed coins, so classes of probability below
$2^{-ru-o(u)}$ are negligible with a suitable
sublinear slack. The prior mass per word is
$2^{-u+o(u)}$ by (6), (8), and (9). The other draw
and suffix are conditionally independent of the first.

The initial aligned gap is zero. The expected number
of moves from zero through $4u$ is at most $2\sqrt u$
by the absolute gap drift and the gap second moment.
Except on probability $o(1)$ there are at most
$u^{2/3}$ such moves, and so at most that many
stretches of consecutive active dates. Indeed the
first date of each stretch is a departure from zero.
Fix all posterior data, the second word, and suffix.
If there are fewer than $\lambda u/2$ active dates,
the first row's parities can be specified by their
values there, and the endpoints of the stretches.
Off the stretches they agree with row three.
This gives at most $2^{\lambda u/2+o(u)}$ parity
words since specifying all endpoints costs
$O(u^{2/3}\log u)$. Each parity word fixes a site
modulo $2^{4u}$, so fixes $t_1$ since the count is
known and $t_1<3^u$. As in (15) each such site
permits at most $2^{\gamma u+o(u)}$ first words.
Combining with the posterior mass bound gives
probability at most $2^{-\lambda u/2+o(u)}$ on the retained
event. Thus there are at least $\lambda u/2$ active
dates with high probability and (5) gives (19).

Stop at time $\tau$ on accumulating
$m_0=\lfloor\lambda u/8\rfloor$ moves of the aligned
pairs $13,24$ together, at a tie of the counts of
either pair $12,34$, or at $4u$, whichever comes
first. Each within-pair gap starts at magnitude at
least $4\sqrt u$. The maximal second moment bound for
its change gives probability at most $1/4$ of a tie by
$4u$. By (19), the aligned move threshold is reached
with probability at least $1/2-o(1)$. In (10) the
two within-pair clocks are active up to the stop,
whereas each cross clock has at most $\tau$ active
dates. By (5), uniform through this time with errors
bounded by $O(u)$ and thus also $o(u)$ in mean,
$$
                  \mathbb E K_\tau^2\ge m_0/2-o(u).
$$
The martingale changes only on dates of an aligned
move, with increments bounded by two. There are at
most $m_0$ such dates, since the last date can add
two moves but still counts as one date. Each date
is selected before its fresh bit. Pad with zero
increments and expand fourth powers at these dates.
Conditional odd moments of each increment vanish,
and the second moment of the partial sum after $i$
dates is at most $4i$. Thus the successive increases
of the fourth moment are at most $96i+16$ and
$\mathbb E K_\tau^4=O(m_0^2)$. Interpolation gives
$\mathbb E|K_\tau|\gg\sqrt{m_0}$ with an absolute
constant for each fixed $r$ and all large $u$.

For four real heights $h_i$ and $c=(1,-1,-1,1)$
one has
$$
 -\sum_{i<j}c_ic_j|h_i-h_j|
   =\int_{\mathbb R}\left(\sum_i c_i\mathbf1_{\{h_i>t\}}\right)^2dt
   \ge \left|\sum_i c_i h_i\right|.
$$
The integrand is the square of an integer and the
identity follows by expanding squared differences of
the indicators. Apply this to the total counts at
$4u$ in the finite experiment or at a horizon tending
to infinity on fair bits for marks. The expectation
on the right is at least $\mathbb E|K_\tau|$ by
optional sampling. For the finite test, multiplying
the left expectation by $b_u$ gives the mean squared
difference of the two contrasts exactly. For marks,
(7) gives that equality up to $o(b_u\sqrt u)$ since
every degree difference is at most $5\sqrt u$ and
every $L(d,q)=O(\sqrt u)$ by (5). These comparisons
use $\sum_i c_i=0$ to expand the square in pairwise
distances. Half the resulting mean squared difference
is the conditional risk. Multiply by the event's
relative probability and divide by (14). This gives
(3) with an absolute positive constant.

## 6. The signed average

For the sign-weighted mean over **all** words, the
contrast vanishes off $A$ for large $B$. Take two
independent surviving words with common $m$. Using
(12) and (15) for the null message, multiply their
contrast product by both signs. The limiting kernel
is now $K^+$, since the signs orient both intervals
increasingly. The moment bounds in Section 1 justify
the same averaging and ties disappear by (8). Thus
$$
 \mathbb E_m S(m)^2=p_u^2 b_u\sqrt u
       \left(\frac{\sqrt\pi}{4\sqrt{1+a/\gamma}}+o(1)\right).
$$
Substitution of (6) and $b_u$ proves (4).

For the visiting mark, consider the finite test of
the length gain in the statement. On the good set
in Section 5 of the proof a visiting row has already
arrived and gains six in three steps. A missing row
has growth factor at most $100/33$, with
$(100/33)^3<32$, hence gains at most five. In the
early merger case both contrasts vanish whether
or not either row has arrived. Thus the discrepancy
between the two contrasts has second moment
$o(B^{-1/2})$. It also vanishes off $A$. By
Cauchy–Schwarz in $v$ the change to the signed
average has second moment at most
$p_u\,o(B^{-1/2})=o((uB)^{-1/2})$. The triangle
inequality for the square mean proves the same
limit.
