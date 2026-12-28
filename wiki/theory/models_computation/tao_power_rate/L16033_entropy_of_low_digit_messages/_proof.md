---
name: theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_proof
desc: |
  A small affine distance limits the number of possible
  sites even after fixing the count gap. Apply this
  to two draws given a message. Equality forces count
  recovery and, for entropy, two limiting information
  levels.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_proof

***

For [[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_index|L16033]]
we use the fair affine metric to measure the cost of
a second low word drawn given the first message.
Use the notation of the statement and binary logs.

## 1. Records and the loss

At cut $\ell$ write $r=v+2^\ell w$ with $v$ the low
$\ell$ bits and $s=n-\ell$. Put $j=J_\ell(v)$,
$y=T^\ell v$. We use
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof|L16011, Section 1]]
in the following form, uniform over the cuts.
$$
 \begin{aligned}
 T^\ell r&=3^j w+y,\quad 0\le y<3^j,\quad
 y=3^j2^{-\ell}v+B_\ell,\\
 H(y\mid j)&=a\ell+o(n),\quad
 H(y\bmod 2^s\mid j)=\min(a\ell,s)+o(n).
 \end{aligned}                                               \tag{3}
$$
Here $j$ is binomial with parameters $\ell,1/2$ and
$B_\ell\ge0$ has mean $\ell/4$. At $\ell=n$ denote the
record by $Z=(J,Y)$. On the event
$$
 \mathcal T=\{|J-n/2|\le n^{2/3},\ B_n\le n^3\}
$$
of probability $1-o(1)$ there are at most $2^{an+o(n)}$
records, and the mass of each record intersected with
$\mathcal T$ is at most $2^{-an+o(n)}$ by the interval
bound in the same section. In particular $H(Z)=an+o(n)$.

Condition on $M,C$ and draw $r,r'$ independently from
this conditional law. Draw a common $m$ independently.
Each low word is marginally uniform. Let $Z,Z'$ be
the two records, and set $d=|J-J'|$. Order by increasing
count, breaking ties by row index. Define
$$
 I=Y_{\rm high}-3^dY_{\rm low},\qquad
 L(d,I)=\lim_{t\to\infty}\mathbb E
      |d+J_t(3^d x+I)-J_t(x)|
$$
on fresh fair low bits of $x$, with lifts large enough
at each finite horizon. We use
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1, (3)]]
for $d\ge0$, $I$ integral. It gives
$$
 0\le L(d,I)-d\ll 1+\sqrt{\log(2+|I|/(1+3^d))}.              \tag{4}
$$
Thus $L\le d+O(\sqrt n)$. Since the two marginal counts
are binomial, $\mathbb E d^4=O(n^2)$ by centering each
at $n/2$ and expanding the fourth moment of independent
centered bits. In particular $\mathbb E L^2=O(n)$.

For a fixed encoder, the least normalized loss is
$$
      \sqrt{\pi\gamma/n}\,\mathbb E L(d,I)+o(1).              \tag{5}
$$
Indeed the unnormalized minimum is the mean conditional
variance given $M,C,m$, hence half the expected squared
difference of the two marks. Discard $m<2^{N-n-\lfloor
\sqrt N\rfloor}$, of exponentially small probability in
$\sqrt N$. Partition the rest into octaves with integer
lower exponents $U\sim N$. The marks equal those at
$3^Jm+Y$ and $3^{J'}m+Y'$ since each path before date
$n$ stays above $m$ and hence above every defect.
Discard also $d>(nN)^{1/4}$, costing $O(n/N)$ by the
fourth moment. Both discarded probabilities are
$o(\sqrt{n/N})$. Their contribution to the mean distance
is $o(\sqrt n)$ by Cauchy–Schwarz.

On the remaining records the higher exponent is
$\le n=o(U)$, the difference $d=o(\sqrt U)$, and both
intercepts are in the strict ranges of (3). Sum the two
directions in
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|L15549, pairs, Section 1, first estimate]].
For these fixed rows the mean squared difference on the
octave is
$$
 (4V\sqrt{\gamma/\pi}+o(1))L(d,I)/\sqrt N .
$$
This also holds for identical maps, with both sides zero.
The error is uniform since the estimate holds along every
sequence in range. Average and divide half this expression
by $(2V/\pi)\sqrt{n/N}$ to get (5).

## 2. How many sites can be close

Let $G(h,t)=\mathbb E|h+\sqrt{t/2}\,D|$ for a standard
normal $D$ and $h,t\ge0$. It is continuous, strictly
increasing in $t$ by adding independent Gaussian noise,
and strictly increasing in $h\ge0$ by symmetry and
positivity of the normal density when $t>0$, directly
when $t=0$. Also $G(0,t)=\sqrt{t/\pi}$.

For fixed $t,\epsilon,H>0$ there is $\eta>0$ such that
for all sufficiently large $n$, uniformly over integers
$0\le d\le H\sqrt n$,
$$
 \#\{I\in\mathbb Z:L(d,I)/\sqrt n
                 <G(d/\sqrt n,t/\gamma)-\epsilon\}
       \le 2^{(t-\eta)n}.                                    \tag{6}
$$
Otherwise take a sequence with log counts divided by
$n$ at least $t-o(1)$ and $d/\sqrt n\to h$. By (4)
we may assume $G(h,t/\gamma)-\epsilon\ge h$.
Choose $z$ strictly between $G(h,t/\gamma)-\epsilon$
and $G(h,t/\gamma)$. Use
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406, Balls]]
at radius $z\sqrt n$, with no real restriction and
denominator bound one. The upper exponent per $n$
is $\gamma z^2 s(h/z)$ where $G(h/z,s(h/z))=1$.
Since $G(h,z^2s(h/z))=z<G(h,t/\gamma)$, this exponent
is strictly below $t$, a contradiction.

Here is the probability form we need. For an arbitrary
random record $(J,Y)$ with $0\le J\le n$ integral and
$Y$ integral, let $A$ be data including a second record
$(J',Y')$. Use the same ordering and write
$$
 K=-\log\Pr(Z\mid A)
$$
for the negative log of the conditional mass evaluated at
the sampled first record. Assume $K/n,d/\sqrt n$ tight.
Then the positive part of
$$
        G(d/\sqrt n,K/(\gamma n))-L(d,I)/\sqrt n               \tag{7}
$$
tends to zero in probability. Indeed truncate to bounded
ranges with arbitrarily small probability loss. Round
$K/n$ down on a fixed mesh so fine that $G$ changes
by less than $\epsilon$ there. At mesh value zero use
$L\ge d$. At each positive mesh value $t$, conditional
on $A$, each contributing record has mass at most
$2^{-tn}$. For each fixed $J$ the map $Y\mapsto I$ is
injective. Thus (6) gives probability at most
$(n+1)2^{-\eta n}$ for a loss in (7) greater than
$2\epsilon$ at that mesh value. Sum over the finite mesh
and then remove the truncation.

## 3. Two budgets and equality

Take $A=(M,C,Z')$ in Section 2. Independence of the
two draws given $M,C$ makes $K$ the negative log
conditional mass given $M,C$ alone. We have
$$
             \mathbb E(K/n-a)_+=o(1).                         \tag{8}
$$
In fact any set of $D_0$ records has conditional mass
at most $D_0 2^{-k}$ on $K>k$. Use the typical range
in Section 1 to see that $\Pr(K/n>a+\epsilon)\to0$
for every $\epsilon>0$. The whole range has size at most
$(n+1)3^n$, so integrating the same tail bound above
$3n$ proves (8).

Define $F(t,h)=\sqrt{\pi\gamma}\,G(h,t/\gamma)$. It
satisfies
$$
 \sqrt t=F(t,0)\le F(t,h)\le\sqrt t+\sqrt{\pi\gamma}\,h.
$$
The positive part in (7) tends to zero in mean since
its second moment is bounded by (8) and the count
moments. By (5) every normalized loss is at least
$$
                 \mathbb E F(K/n,d/\sqrt n)-o(1).             \tag{9}
$$

For the alphabet budget, $\Pr(K/n<a-R-\epsilon)=o(1)$.
Given the coins, each message permits fewer than
$2^{(a-R-\epsilon)n}$ records below this threshold.
Take the union over at most $2^{Rn+o(n)}$ messages.
Intersect with $\mathcal T$ and use the prior mass
bound in Section 1, valid since the coins are independent
of the input. Restoring the atypical mass proves the
assertion. Hence $\mathbb E\sqrt{K/n}\ge\sqrt{a-R}-o(1)$.

Under the entropy budget,
$$
 \mathbb E K=H(Z\mid M,C)\ge H(Z)-H(M\mid C)
                      \ge(a-R)n-o(n).
$$
For $t\in[0,a]$ we have $\sqrt t\ge t/\sqrt a$,
with equality only at the two endpoints. For $t>a$
the deficit is at most $(t-a)/\sqrt a$. Thus (8) gives
$\mathbb E\sqrt{K/n}\ge(a-R)/\sqrt a-o(1)$.

Equality in either loss bound forces the mean of
$F(K/n,d/\sqrt n)-\sqrt{K/n}$ to tend to zero.
On every compact region with $h$ bounded away from
zero, $F(t,h)-\sqrt t$ is bounded below by a positive
constant. Tightness now gives $d/\sqrt n\to0$ in
probability, hence in second mean by the fourth moment.
Since $\mathbb E d^2=2\mathbb E\operatorname{Var}(J\mid M,C)$,
this proves (1) of the statement.

## 4. Alphabet construction

Send $J$ and the top $k=\lfloor Rn\rfloor$ bits of
$r$. The alphabet fits since the count costs only
$\log(n+1)$ bits. For the two draws $d=0$ and on their
common typical event
$$
 |I|\le 3^J 2^{-k}+2n^3\le 2^{(a-R)n+o(n)}.
$$
The upper estimate of L15406, Balls, at radius $\sqrt n$
and box parameter $(a-R+\epsilon)/\gamma$ gives
$$
 L/\sqrt n\le G(0,(a-R+\epsilon)/\gamma)+o(1)
$$
there for each fixed $\epsilon>0$. The excluded set
costs $o(\sqrt n)$ in mean distance by Section 1.
Using (5) and letting $\epsilon$ decrease to zero
proves attainment even at $R=a$.

Read $r$ once using the trimmed count reader of
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof|L16011, Section 3]].
Also keep each top bit as it arrives. Send a reserved
failure symbol if the count reader fails. The probability
of this is $o(1)$, and the conditional draws on that
symbol cost $o(\sqrt n)$ in the unconditional mean
distance, again by the second moment. This treatment
works even if $N$ grows arbitrarily fast. The log state
count at cut $\ell$ is at most
$$
 \min(a\ell,s)+(k-s)_++o(n)\le\max(b,R)n+o(n),
$$
using $s=n-\ell$ and the peak of the first term when
$s\ge k$.

Conversely, any attaining reader can estimate $J$
by its conditional mean from the message and coins.
By (1) of the statement and L16011 its peak must be
at least $bn-o(n)$. A peak below $(R-\epsilon)n$
along a subsequence with $0<\epsilon<R$ would allow
at most $2^{(R-\epsilon)n}$ messages for each fixed
coin value. The alphabet argument then gives a strictly
higher limiting inferior loss along that subsequence.
This proves the peak formula. The same reasoning on
a subsequence realizing a limiting inferior excludes
that inferior equaling the optimum at peak $Rn+o(n)$
when $R<b$.

## 5. Entropy construction and the cost before the end

With probability $\alpha=R/a$ set by a shared coin,
send $Z$ and store $(j,y)$ at each cut. Otherwise
send only $J$ and store $(j,y\bmod 2^s)$. These
states update by applying $T$ to $y+3^j d_0$ on
arrival of bit $d_0$, increasing $j$ by that site's
parity. The reduced update uses the modulus $2^{s-1}$
after the step, as in L16011. By (3) and the logarithmic
cost of $j$, this reader has the entropy profile (2)
up to $o(n)$, including the message cost at the end.
On the first branch $L=0$ and on the second the
alphabet construction at $R=0$ gives loss $\sqrt a+o(1)$.
Averaging by (5) gives the required loss.

For the converse, equality for entropy forces
$\mathbb E K/n\to a-R$ and concentration of $K/n$
on $\{0,a\}$ by the strict chord inequality in
Section 3 and (8). Thus the flag $E=\mathbf1_{\{K<an/2\}}$
has $\Pr(E=1)\to\alpha$, and
$$
 \Pr(E=1)H(Z\mid M,C,E=1)\le\mathbb E(KE)=o(n).
$$
Indeed restricting a posterior to that event increases
its mass at each retained record. A term of zero weight
is taken as zero.

By (1) and
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof|L16011, Section 2, (3) and (4)]],
applying the reader to estimate the count gives
$$
 H(y\bmod 2^s\mid S_\ell,j,C)=o(n)
$$
uniformly. To bound $H(y\mid S_\ell,j,C)$ we can give
$w$ for free since it is independent of the variables
here. Reveal the residue above and the flag $E$. Given
$S_\ell,C,w$ the message is determined. On $E=1$
give $Z$ at weighted cost $o(n)$ by conditioning
further in the flag estimate. This recovers $y$.
Indeed $j,w$ and the residue determine the last
$s$ parities from $3^j w+y$. For fixed parities the
map to the final site $Y$ is affine with positive
slope, hence injective.

On $E=0$ give the quotient of $y$ by $2^s$. At fixed
$j$ this costs at most $1+(\theta j-s)_+$ bits in
entropy by (3). Its weighted cost is at most
$(1-\alpha)(a\ell-s)_++o(n)$ since
$\mathbb E|j-\ell/2|\le\sqrt n/2$ before the split.
Including the one bit for the flag gives
$$
 H(y\mid S_\ell,j,C)\le (1-\alpha)(a\ell-s)_++o(n).
$$
Subtract from $H(y\mid j)=H(y\mid j,C)$ in (3) and
use $H(S_\ell\mid C)\ge I(y;S_\ell\mid j,C)$.
This is (2) at every cut, uniformly.
