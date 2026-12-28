---
name: theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_proof
desc: |
  Keep a prefix under strict reciprocal weighting and
  compare a later block with independent gaps. The
  resulting prediction errors give both singularity and
  convergence of the change of measure.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_proof

We prove
[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_index|L16039]].
Use the notation of the card and $\theta=\log_2 3$,
$W_j=3^j2^{-H_j}$. We use the ordinary-map strict
arrival estimates of L16020 and the one-trit lower bound,
first-gap identity, and offset packing of L16038. Norms
on mass functions below are sums of absolute values.

## 1. Erasing the high trits at fixed gap total

Use independent gaps of probabilities $2^{-g}$. The
identity $Y_q=2^{-g_1}(1+3Y'_{q-1})$ with independent
tail offset shows that (1) is exactly the conditional
first-gap distribution given the residue modulo $3^d$
before any loop deletion. Every unit has unit children.
Of two gaps of the required parity two apart, the second
child is four times the first plus one, so at least one
is a unit. The root also has the child five. This proves
positivity of $R_d$ on units and the claimed support.
By (10) in the
[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_proof|proof of L16038]],
$\delta_j=H(g_1\mid Y_j\bmod3^j)-\ln(4/3)$ decreases
weakly. The lower bound (2) of L16038 thus gives positivity
at every depth and $0\le\beta\le I$.

We need an upper estimate for **extra** trits of a finite
offset. Write $J_h(q)$ for the expected value of
$3\sum_{b=0}^2(p_b-1/3)^2$, where $p_b$ are the conditional
probabilities of trit $h$ of $Y_q$ counting from one at
the low end, given $H_q$ and the lower trits. For
$l<\min(h,q)$, $l\ge1$, we have
$$
 J_{h+1}(q+1)\le J_h(q),\qquad
 J_h(q)\le\tfrac12 J_h(l) J_{h-l}(q-l).                       \tag{2}
$$
For the first inequality reveal the first gap. For the
second split $Y_q=Y_l+W_lY'_{q-l}$. Reveal the two totals
and the lower $h-1$ and $h-l-1$ trits of the two offsets
respectively. These determine the originally given data.
Up to a known shift and unit multiplication, the new trit
is a sum of two conditionally independent trits. The
quadratic expression is twice the squared modulus of the
first Fourier coefficient on three points. Multiplication
of the coefficients and independence of the two sets of
revealed data give the product bound. Forgetting data
can only decrease this quadratic expectation.

For integers $v\ge1$,
$$
                   \sum_{11v<h\le12v}J_h(10v)\ll\ln(2v).
$$
Indeed put $q=10v$, $u=H_q$, $l=\lceil u/\theta\rceil$,
$L=\lfloor2^uY_q/3^l\rfloor$. Given $u,L$ and $Y_q\bmod3^l$
one recovers $2^uY_q$ and hence the gaps by the integer
recovery in Section 1 of the proof of L16038. Since
$L\le Y_q$ and
$$
 \mathbb E\sqrt{Y_q}\le\sum_{j\ge1}
       3^{(j-1)/2}(2\sqrt2-1)^{-j}<\infty ,
$$
comparison with probabilities proportional to $e^{-\sqrt L}$
bounds the entropy of $L$ uniformly. Similarly $e^{-u/q}$
gives $H(u)=O(\ln(2q))$. The word entropy in nats is
$\mathbb E u\ln2$, within a constant of $\mathbb E l\ln3$.
Thus the expected entropy deficit of the first $l$ trits
given $u$ is $O(\ln(2q))$. Apply the chain rule for each
$u$ and $\ln3-H(p)\ge\tfrac12\sum_b(p_b-1/3)^2$ by
convexity. The probability of $l<12v$ is exponentially
small in $v$ by a negative exponential moment, since
$12\theta<20$. This proves the sum bound.

For fixed $r\ge1$, $F_h=J_h(h-r)$ decreases weakly for
$h>r$. By (2) with $l=10v$ and averaging over the indicated
interval, $F_{12v}\ll(\ln(2v)/v)F_v$ for $v>r$.
Use $v=\lfloor h/12\rfloor$ at each step. For $r=1$
iterate down to bounded $h$. The sum of $\ln v$ over
these steps is $(\ln h)^2/(2\ln12)+O(\ln h)$ and the
other log costs are $O(\ln h\ln\ln(3h))$. For any
$c<1/(4\ln12)$ this gives
$\sqrt{J_{q+1}(q)}\ll_c e^{-c\ln^2(2+q)}$.
For any fixed $B>0$, using a fixed number of steps
greater than $2B+4$ instead gives
$\sqrt{J_{q+r}(q)}\ll_B q^{-B-2}$ for
$1\le r\le c_Bq$ with $c_B>0$ sufficiently small.

In particular, for any integer residue $a\bmod3^D$,
with $m_3$ ternary Haar probability, put
$$
 e(q,D,a)=\int\sum_u\left|
 3^{q+D}\Pr(Y_q+W_q a=v\bmod3^{q+D},H_q=u)
 -3^q\Pr(Y_q=v\bmod3^q,H_q=u)\right|\,dm_3(v).
$$
At a fixed total the translation permutes the lifts of
each lower class. Replacing the extra digits from highest
to lowest by uniform ones costs at most
$\sum_{r=1}^D\sqrt{J_{q+r}(q)}$ by Cauchy–Schwarz.
Consequently $e(q,D)=\sup_a e(q,D,a)$ satisfies
$$
 e(q,1)\ll_c e^{-c\ln^2(2+q)},\qquad
 e(q,D)\ll_B q^{-B}\quad(1\le D\le c_B q).                    \tag{3}
$$

## 2. A block of gaps with an initial segment retained

Start an inverse path at any positive odd $z$. For the
moment allow all integral steps. Its first $i$ gaps are
legal precisely if $z=Y_i\bmod3^i$, since
$x_j=(z-Y_j)/W_j$ and the lower congruences follow by
reduction. Each integral step from a positive odd site
gives a positive odd site. Also
$$
           z/x_i=W_i\prod_{j=1}^i(1+1/(3x_j)).                \tag{4}
$$
Put $\sigma=1/16$, $\alpha=\theta/(1-\sigma)<17/10$.
Require $x_j>z2^{\sigma H_j}$ for all $1\le j\le i$,
and give each such list mass $z/x_i$, defining $A_i^z$.
This is the strict arrival of L16020. Between odd sites
the tilted forward value decreases at each halving, so
the odd tests suffice. On these paths $H_j>\alpha j$,
$W_j<2^{-\sigma H_j}$, and the product in (4) is bounded
by an absolute constant.

Here are the inputs from
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020 (4)–(5)]].
The mass of $A_i^z$ tends uniformly to $r(z)$, comparable
to one on units and zero elsewhere. There is a fixed
$0<\eta<1$ such that for every nonnegative function $F$
of period $3^l$ with $l\le\eta i$,
$$
                   A_i^z(F(x_i))\ll\int F\,dm_3.               \tag{5}
$$
Take $B=1$ and $\eta\theta$ at most the class exponent of L16020,
then sum over classes. We suppress $z$ in the notation.

Write $\pi_j$ for projection on the first $j$ gaps and
$\mu_D$ for the fair law of $D$ independent gaps. Choose
$0<\xi<\eta/10$. For integers $s,q,D\ge1$ with
$q+D\le\xi s/20$, let $m=s+q$. Then the joint measure
under $A_{m+D}$ of the first $s$ and last $D$ gaps
differs from $\pi_s A_m\otimes\mu_D$ by at most
$$
                  O(e(q,D))+O(e^{-c_0 s})                     \tag{6}
$$
in sum norm for an absolute $c_0>0$.

First discard prefixes with $H_s-\alpha s\le\xi s/10$.
Their last $l=\lfloor\xi s\rfloor$ gaps have total at
most $\alpha l+\xi s/10< (19/10)l$ for large $s$.
From date $s-l$ sum all legal multipliers through $m+D$
subject to this low total and ignore further strict tests.
The resulting function has period $3^{l+q+D}$ with
$l+q+D\le\eta(s-l)$. Its mean is the fair probability of
the low total, exponentially small in $s$, because each
list of $j$ gaps requires one class modulo $3^j$ and
has multiplier $3^j$ times its probability. Apply (4)
and (5) at date $s-l$. The same argument through $m$
bounds the discarded mass on the other side.

For a retained prefix every legal continuation through
$m+D$ is strict for large $s$. In fact
$H_{s+j}-\alpha(s+j)\ge\xi s/10-(\alpha-1)j\gg s$.
Thus $W_{s+j}2^{\sigma H_{s+j}}$ and $Y_{s+j}-Y_s$
are exponentially small, whereas $1-Y_s/z$ is bounded
below by (4). Masses may therefore be replaced by
$z/x_s$ times the continuation multiplier with exponentially
small relative error. The total error is exponentially
small by (5) or the uniform row bound.

Fix the appended $D$ gaps, with offset $a\bmod3^D$.
Legality requires $x_m=a\bmod3^D$. Given the prefix,
the weighted sum over the $q$ intervening gaps is the
first density inside $e(q,D,a)$ at $v=x_s$, summed over
$u$ and multiplied by the fair probability of the appended
list. Without this constraint the second density appears
instead. The sum of absolute differences before summing
over $u$ has period $3^{q+D}$. Apply (5) at date $s$
and sum over appended lists to obtain (6).

## 3. The infinite measure

For each fixed $i$ compare consecutive projected measures
$\pi_i A_m,\pi_i A_{m+1}$ for $m>i$. Use (6) with $D=1$
and $q=\min(m-i,\lfloor\xi m/100\rfloor)$, projecting
further to $i$ and discarding the last gap. This is
admissible for large $m$ and $q\gg m-i$ then. Summation
using (3), with an arbitrarily small reduction of the
exponent to absorb the tail sum, gives a consistent limit
$A_\infty^z$ on paths, with
$$
 \|\pi_i A_{i+d}^z-\pi_i A_\infty^z\|_1
       \ll_c e^{-c\ln^2(2+d)}
       \qquad(d\ge1,\quad 0<c<1/(4\ln12)).                    \tag{7}
$$
The finitely many small dates cost a bounded amount.
Consistency holds by contraction of projection on the
countable prefix sets, and the consistent finite measures
extend to infinite sequences. The mass is $r(z)$.

For $1\le d\le\xi i/20$, the discard and continuation
argument of Section 2 with $d$ additional gaps gives
$$
 \sum_{\text{strict }C_i}
 \left|A_\infty^z(C_i)-\frac{z}{x_i}R_d(x_i)\right|
             \ll_c e^{-c\ln^2(2+d)} .                         \tag{8}
$$
Indeed the unconditioned sum of legal multipliers for
$d$ gaps is $R_d(x_i)$. On the discarded prefixes its
total contribution is exponentially small by the same
test from date $i-l$ allowing all legal continuations.

Also for any fixed $B>0$ there exists $\epsilon_B>0$ such
that under $A_\infty^z/r(z)$ for units $z$, the block of
the next $D=\lfloor\epsilon_B i\rfloor$ gaps after $i$
differs in sum norm from $\mu_D$ by $O_B(i^{-B})$.
Apply (6) with $m=i$, $q=\lfloor\xi i/100\rfloor$ and
$2D$ appended gaps, taking $\epsilon_B$ small enough for
(3) and (6). Keep just the first $D$ appended gaps and
apply (7) at $i+D$ with $d=D$. The total mass of $A_i$
differs from $r(z)$ by $O_B(i^{-B})$ by (7) at zero.
This comparison concerns the block alone. It gives no
uniform assertion conditional on all earlier gaps.

Now use the first minimum of $2^{t/16}T^t x$ for the
ordinary shortcut $T$. By L16020 (1) and (3) each odd
start visiting one cuts by its first visit, at an odd
head $z$ whose own first minimum is at time zero.
Attach the fixed inverse path from one to $z$ of length
$t_z$ in odd steps. The finite row at one of depth $n$
is the sum over these heads with $t_z\le n$ of the
attached measures $A_{n-t_z}^z/z$. Indeed the strict
inequalities say precisely that the first minimum is
at this cut. The head reciprocals are summable by
L16020. Since the row masses are uniformly bounded,
dominated convergence on every fixed prefix length gives
$$
                 \nu=\sum_z\nu_z,\qquad
                 \nu_z=\text{attached } A_\infty^z/z,
                 \qquad b=\sum_z r(z)/z>0 .                   \tag{9}
$$
The sums range over heads visiting one. Nonunits have
zero limiting mass. The components are disjoint up to
null sets since $x_i2^{-H_i/16}$ has its unique minimum
at the specified head. The strict part lies above it and
the attached part does too, by the head property and the
impossibility of a tie between distinct dates at odd sites
(a rational power of two equal to a ratio of odd integers
must equal one). In particular $\sum_i 1/x_i<\infty$
$P$-almost surely by growth beyond the head.

At every unit endpoint $u$ the cylinder ending there has
mass at least $r(u)/u\gg1/u$. Indeed attach strict finite
extensions at $u$ and pass to the limit. They cannot
return to one, even at the root. They are included in
the finite rows defining $\nu$.

## 4. Estimation under the sampling law

For any schedule in (1) put $L_i=\nu(C_i)/Q_d(C_i)$.
These ratios form a nonnegative martingale under $Q_d$
by summing over children. There is a uniform domination
$$
                             Z_i\ll L_i\qquad (i\ge1).          \tag{10}
$$
In fact $R_{d_i}(x_i)/x_i$ sums continuation multipliers
divided by $x_i$, each at most the reciprocal of its
endpoint $u$ by (4). A nonunit last site can be changed
to the unit $4u+1$ by increasing the last gap by two.
This is injective and costs a factor at most five. Apply
the unit cylinder bound and sum over the descendants.
Here $x_i>1$, so the unrestricted continuation cannot
traverse the deleted loop.

We record the expectation separately. Let $B_j$ be the
reciprocal mass at odd depth $j$. Summing over positive
unit cylinders and using $R_d=0$ on nonunits gives
$$
        \mathbb E_{Q_d}Z_i=\sum_{y\text{ at depth }i}
                         R_{d_i}(y)/y=(1+o(1))B_{i+d_i}.        \tag{11}
$$
For the last equality, (4) shows each reciprocal weight
on the right is multiplied in the middle sum by the
product of $3u/(3u+1)$ over the added odd sites.
Their minimum tends to infinity uniformly since their
depths exceed $i$. Reciprocal tails over distinct sites
of any one pre-visit path tend uniformly to zero.
To see this, in the band $2^j\le u<2^{j+1}$ exempt the
final $j$ shortcut sites. For the rest the $j$-step images
are distinct. Those with $J\le3j/5$ odd departures
have $T^ju\le 3^J(u+2^j)/2^j\le 3\cdot3^{3j/5}$
by expanding the affine steps. Those with larger $J$
are exponentially few relative to $2^j$ by the binomial
tail, since the first $j$ parities run over all words
on this band (changing the next input bit flips the
next parity). Divide by $2^j$ and sum the geometric tail.
Thus the products tend uniformly to one, proving (11)
and the expectation limit by (9).

For the two longer schedules of the statement take
$r_i=d_i$ or $r_i=d_{i-1}-1$. On each nonzero component
of (9), (8) at $i-t_z$ gives
$$
               \sum_i\left|
       \frac{R_{r_i}(x_i)}{x_i\nu_z(C_i)}-1\right|<\infty
                       \qquad \nu_z\text{-almost surely}.     \tag{12}
$$
Only sufficiently late terms are used. Integrate the sum
termwise, using (8) divided by $z$. Both schedules are
$o(i)$ and one may take $c=2/25$, with $36c>2$.
The conditional probability $\nu_z(C_i)/\nu(C_i)$ tends
to one on its component by bounded martingale convergence,
since the head is determined by the path. Consequently
$$
                R_{d_i}(x_i)/(x_i\nu(C_i))\to1
                            \quad P\text{-almost surely}.     \tag{13}
$$
At every $i\ge2$ the sampling rule gives
$$
       \frac{Z_i}{Z_{i-1}}
        =\left(1+\frac1{3x_i}\right)
                    \frac{R_{d_i}(x_i)}{R_{d_{i-1}-1}(x_i)}.   \tag{14}
$$
By (12) the logarithms of the density ratios are absolutely
summable, and the first factors have summable logarithms
by (9). Thus $Z_i$ has a finite positive limit under $P$.

Whenever (13) and this last assertion hold, $L_i$ also
has a finite positive limit under $P$. It is uniformly
integrable under $Q_d$ because
$\int_{\{L_i>M\}}L_i\,dQ_d=\nu(L_i>M)
 \le\nu(\sup_j L_j>M)\to0$.
Martingale convergence and integration on cylinders then
give $P\ll Q_d$ and $L_i\to d\nu/dQ_d$ almost surely and
in first mean under $Q_d$. On the set of positive limit
(13) transfers to $Q_d$, while on its complement (10)
suffices. This proves the same convergence for $Z_i$,
using (10) also for uniform integrability.

## 5. The cost of one short forecast

Use $s_i$ of the card, or a constant depth $s_i=r\ge2$.
At late dates put
$$
              F_i=\ln\frac{R_{s_i}(x_i)}{R_{s_{i-1}-1}(x_i)}.
$$
The next $s_i$ gaps determine the relevant residue of
$x_i$ by legality. In the independent fair model its
density is $R_{s_i}$, so
$$
 m_i=\mathbb E F_i=D_{s_i}-D_{s_{i-1}-1}\ge\delta_{s_i},
 \qquad \mathbb E F_i^2\ll m_i .                              \tag{15}
$$
Indeed $s_i-s_{i-1}+1$ is eventually one or two. The
ratio $t$ of the two densities is at most nine by projection,
and $t\ln^2t\ll t\ln t-t+1$ on $[0,9]$ by continuity
and the second-order expansion at one. Integrate against
the shallower density.

For dyadic $N$ divide $N\le i<2N$ into a bounded number
of intervals of lengths comparable to $N$ short enough
that each, extended by $\max s_i$ more gaps, fits the
block comparison of Section 3 with $B=3$. This works
eventually on each fixed component with its fixed delay
$t_z$. Thus events of these gaps transfer from the fair
law with error $O(N^{-3})$ per interval, under each
normalized component. Summable exceptional probabilities
on dyadic scales give almost sure assertions there and
then under the countable mixture $P$.

In an interval let $M=\sum m_i$. Under fair gaps split
the dates modulo $w=1+\max s_i=O(\ln N)$ within that
interval. Each class uses disjoint gap windows. By the
second-moment maximal inequality for independent centered
sums on each class and Cauchy–Schwarz over classes,
$$
       \mathbb E\max_j\left|\sum_{i\le j}(F_i-m_i)\right|^2
                         \ll w M ,                            \tag{16}
$$
with partial sums in the interval. For fixed $r$ use
$w=r+1$, $m_i=\delta_r$. The probability of a maximal
error above $\epsilon N$ is summable on dyadic scales for
each fixed $\epsilon>0$. Transfer, sum over earlier scales,
and take $\epsilon$ down to zero. By (14) and (9),
$\ln Z_i/i\to\delta_r$ under $P$.

## 6. Logarithmic budgets

First let $a\beta>1$. For some $\beta'>1/a$ one has
$\delta_j\le e^{-\beta' j}$ eventually. In (16) we have
$M\ll N^{-\eta}$ with $\eta=a\beta'-1>0$. A maximal
error exceeding $N^{-\eta/4}$ has summable probability
over dyadic $N$. Transfer as above. Both the means and
the bounds for all partial errors sum over scales, so
$\sum F_i$ converges $P$-almost surely. By (14), $Z_i$
for $d=s$ has a finite positive limit there.

For (13) use the longer schedule
$d_i=\lceil\exp(6\sqrt{\ln(i+2)})\rceil$. Under fair gaps
the residue density at depth $d_i$ is $R_{d_i}$ and
$$
 \mathbb E\min\left\{1,
      (1-\sqrt{R_{s_i}(x_i)/R_{d_i}(x_i)})^2\right\}
 \le D_{d_i}-D_{s_i}\ll i^{-a\beta'} .
$$
This follows by integrating $-\ln t\ge2(1-\sqrt t)$
and using equal masses. Transfer the bounded test using
Section 3 at each $i$ with $B=3$ since $d_i=o(i)$.
Summability gives convergence of the ratio to one under
$P$. Equation (13) for the long schedule therefore gives
(13) for $s$. Section 4 finishes sufficiency.

Now let $a\beta<1$. Choose $\beta<\beta'<1/a$ and
infinitely many $j$ with $\delta_j\ge e^{-\beta'j}$.
Take dyadic $N\asymp e^{j/a}$ with $s_{2N}\le j$, for
example the largest power of two at most $e^{j/a}/4$
for large $j$. Pass to increasing $N$. In the whole
block $N<i\le2N$, (15) gives
$\sum m_i\ge N\delta_j\gg N^{1-a\beta'}$.
The same partitions and estimates apply with both
endpoints shifted by one. On each interval at any
dyadic scale $L$, the probability of falling below
$M/2-\ln^4 L$ is
$$
           \ll M\ln L/(M/2+\ln^4 L)^2\ll(\ln L)^{-3}
$$
by (16). Transfer and sum the deductions through $2N$,
which cost $O(\ln^5 N)$ almost surely. Hence by (14)
the estimator for the schedule $s$ satisfies
$$
                      \ln Z_{2N}\gg N^{1-a\beta'}
                               \quad P\text{-almost surely}    \tag{17}
$$
along the chosen subsequence.

Consider any allowed path law $Q'$ with late probability
tables $q'_i$. Complete any unspecified rows on null
classes by probability rows. At date $i$ form
$$
            A_i=\frac{q'_i(g_{i+1}\mid x_i\bmod3^{s_i})}
                       {q_{s_i}(g_{i+1}\mid x_i)}.
$$
Under independent fair gaps this uses only the next $s_i$
gaps, and has expectation at most one by the conditional
law in Section 1. The denominator is positive on the
observed support. In each of the same date classes
modulo $w$, the product has expectation at most one by
independence. All class products on a dyadic block are
at most $L^3$ except with probability $O((\ln L)L^{-3})$.
After transfer, multiplying through date $2N-1$ yields
$Q'(C_{2N})/Q_s(C_{2N})\le\exp(O(\ln^3 N))$
$P$-almost surely. Zero numerators are harmless. The
finitely many earlier decisions contribute at most a
finite path-dependent factor since $Q_s$ has full support.

Finally $x_i\nu(C_i)\gg1$ by Section 3 and
$R_{s_i}(x_i)\le3^{s_i}$. Thus
$$
 \frac{Q'(C_{2N})}{\nu(C_{2N})}
       \ll \exp(O(\ln^3 N))\,\frac{3^{s_{2N}}}{Z_{2N}}\to0
$$
under $P$ by (17). Choose a further subsequence on which
the probability under $P$ of the ratio exceeding $2^{-j}$
is at most $2^{-j}$ at term $j$. The complementary events
hold eventually under $P$ and have $Q'$-probability at
most $b2^{-j}$ each by summing over cylinders. This proves
mutual singularity.

For $Q'=Q_s$ the nonnegative martingale $L_i$ has a limit
under $Q_s$. By Fatou its limit times $Q_s$ is dominated
by $\nu$ on cylinders, hence on all path events by the
monotone class theorem. Singularity forces this limit to
vanish. By (10) so does $Z_i$, despite (11).
