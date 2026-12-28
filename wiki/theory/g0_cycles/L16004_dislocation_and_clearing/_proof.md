---
name: theory/g0_cycles/L16004_dislocation_and_clearing/_proof
desc: |
  Solve the label equations at prescribed passing cuts.
  Balance two jumps by moving one bit in a repeated word,
  then use a sieve and cancellation for arbitrary ceiling
  dates. Compare exactly cleared laps by common segments.
tags: []
sources: []
created: 2026-12-27T06:34:37Z
updated: 2026-12-27T06:34:37Z
---

# theory/g0_cycles/L16004_dislocation_and_clearing/_proof

***

Use the [statement](_index.md) and write $\lg=\log_2$. A marked word
has a chosen first cut. A necklace identifies rotations. A primitive
word has least period equal to its length. Decimal bounds are rational.
We derive a necessary and sufficient test at any list of cuts.
The constructions use the effective estimate (16) proved below.
The smaller all-date bounds use the sharper exponent from
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|L15339, Section 8, equation (3)]].
Finite checks refer to the [evidence](evidence/_index.md).

## The rational return and the cut test

Let $w$ have period $S$ and $p>0$ ones per lap, allowing a shorter
period. Write $\lambda=\log_2 3$, $\lambda<s=S/p\le2$,
$\eta=S-\lambda p$, $\rho=\eta/p$, $T=3^p$, $D=2^S-T$, and
$\delta=D/T=2^\eta-1$. A ceiling date has $0<\eta<1$.
Put $j_0=0$ and $j_{i+1}=j_i+w_i$, so $j_{i+S}=j_i+p$.
For a block $B$ of $t$ bits starting at $i$ let $J_b=j_{i+b}-j_i$,
$J=J_t$, and
$$
 N(B)=\sum_{\substack{0\le b<t\\w_{i+b}=1}}2^b3^{J-1-J_b}.
$$
Composing $2x_{i+1}=3^{w_i}x_i+w_i$ gives
$2^t x_{i+t}=3^Jx_i+N(B)$. Thus the unique cyclic solution starts
at $x_0=N/D$ for $N=N(w)$. Its common reduced denominator is
$q=D/\gcd(N,D)$. Indeed every rotation has denominator dividing $D$,
prime to six, and the step preserves the denominator at every prime
of $D$. Rational congruences invert denominators prime to the modulus.
Reduction modulo two recovers $w_i$ from $x_i$. A positive integer
return requires $D>0$ and $S\le2p$, since odd steps at most double
and even steps halve.

Write $m=\min_{0\le i<S}(sj_i-i)$ and set
$$
 H_i=sj_i-i-m,\qquad Z=\sum_{0\le i<S,\ w_i=1}2^{-H_i},
 \qquad W_i=2^{H_i}Z/3.
$$
Every height minimum starts a one since a zero would lower the height.
In the full lap from $i$, use $b-\lambda J_b=H_i-H_{i+b}+\rho J_b$
in each term. This gives
$$
 x_i=W_i(\delta^{-1}+h_i),\qquad
 h_i=\frac1Z\sum_{\substack{0\le b<S\\w_{i+b}=1}}2^{-H_{i+b}}
          \frac{(1+\delta)^{J_b/p}-1}{\delta}.                 \tag{1}
$$
Replacing the fraction by $J_b/p$ defines $\mu_i$. Integrating
$v(1+x)^{v-1}$ on $[0,\delta]$ at $v=J_b/p$ gives
$0\le\mu_i/(1+\delta)\le h_i\le\mu_i\le1$.

For an integer $c\ge1$ take $e=v_2(c)$ and the least $n_0\ge1$ with
$M=2^e6^{n_0}>56cZ$. A split $0\le a\le1$ defines
$$
 \alpha_i=\lfloor aH_i\rfloor,\qquad
 \beta_i=\lfloor\lfloor(1-a)H_i\rfloor/\lambda\rfloor,\qquad
 E_i=H_i-\alpha_i-\lambda\beta_i,\qquad
 M_i=M2^{\alpha_i}3^{\beta_i}.
$$
The rounding losses give $0\le E_i<2+\lambda$. A passing cut admits
an integer $y_i\equiv cx_i\pmod{M_i}$ in $cW_i(\delta^{-1}+I)$.
The plain test takes $I=[0,1]$. Allowing an outward enlargement to at
most twice the length separately at each cut gives $I=[-1,2]$ for
existence. Every point of this union costs at most one extra unit
on one side. Since $3cW_i/M_i=cZ2^{E_i}/M<12/56$, the label is unique.
Define at passing cuts
$$
 z_i=\frac{y_i-cx_i}{cW_i},\qquad
 r_i=\frac{y_i-cx_i}{M_i}=\frac{cZ}{3M}2^{E_i}z_i .
$$
Then $h_i+z_i\in I$, $|z_i|\le2$, and $|r_i|<2^{E_i}/84<1/7$.
Congruence cancels $M_i$ from the numerator, leaving reduced
denominator $q/\gcd(q,c)$ for $r_i$.

## Charges and their inverse

At all cuts put $k_i=i+\alpha_i$ and $l_i=j_i-\beta_i$.
They gain $S,p$ per lap. Their increments belong to
$\{0,1,2\},\{0,1\}$ respectively, since a one raises $H$ by
$s-1\le1$ and a zero lowers it by one. For passing cuts $i<j\le i+S$
take $t=j-i$, $B$ the intervening block starting at $i$, and
$K=k_j-k_i$, $L=l_j-l_i$, $\tau=2^{-\rho J}$. The charge is
$$
 d=2^K r_j-3^L r_i
  =\frac{2^t y_j-3^J y_i-cN(B)}{M2^{\alpha_i}3^{\beta_j}}
  \in\mathbb Z .                                               \tag{2}
$$
The two expressions have coprime denominator supports. Adjacent cuts
give $|d|<(4+3)/7=1$. If the passing set is nonempty and all charges
between successive passes vanish, one lap gives $Dr_i=0$. Thus $q\mid c$
and all cuts pass. Conversely $q\mid c$ supplies the labels $cx_i$.
Any mixture of passes and failures therefore needs a nonzero charge.

Substitution in (2) gives
$$
 z_j=\tau z_i+\frac{3M}{cZX}d,\qquad
 X=2^{K+E_j}=2^{E_i+\lambda L+\rho J}
   =2^{sJ+H_i-\alpha_i-\lambda\beta_j}.                        \tag{3}
$$
Only zeros can decrease $\beta$, each by at most one, so
$\beta_i-\beta_j\le t-J$. The three formulas give
$X<12\min(2^K,3^L(1+\delta),2^{st})$. For a nonzero charge its
jump size $A=3M|d|/(cZX)$ satisfies $168|d|<AX$ and $A\le4$.
Thus $|d|<2^K$ and, at ceiling dates, $|d|<3^L$. In particular
$$
 k_i\le P=k_i+v_2(|d|)<k_j,\qquad
 l_i<R=l_j-v_3(|d|)\le l_j .                                  \tag{4}
$$
These positions increase strictly on successive charged segments,
including across the lap boundary.

For the inverse construction mark proposed passes including a height
minimum rotated to cut zero. Prescribe integer charges on consecutive
marked pairs lifted into $[0,S]$. Define
$\Sigma=\sum_{i\to j} d\,2^{k_i}3^{p-l_j}$. There are labels at all
marked cuts with these charges exactly when
$$
                     cN+M\Sigma\equiv0\pmod D                  \tag{5}
$$
and the periodic solution of (3) has $h_i+z_i\in I$ there.
Indeed the full contraction in (3) is $2^{-\eta}<1$, giving a unique
periodic solution. Multiplying the first identity in (2) by
$2^{k_i}3^{p-l_j}$ and summing gives $Dr_0=\Sigma$ since
$k_0=l_0=0$. This proves necessity. Restarting at any marked cut
with both clocks shifted to zero gives $Dr_i\in\mathbb Z$ because
all powers in the shifted sum have nonnegative exponents. Now set
$y_i=cx_i+M_i r_i$. Condition (5) gives integral $y_0$, and the
second identity in (2) propagates only dyadic denominators forward.
Each $y_i$ also has denominator dividing the odd $D$, so all are
integral. The required congruences follow from $Dr_i\in\mathbb Z$.

An intermediate pass $u$ splits a charge according to
$$
 d_{ij}=2^{k_u-k_i}d_{uj}+3^{l_j-l_u}d_{iu}.
$$
Hence a unit charge over two steps forces the middle cut to fail.
Over three steps either interior pass would leave one adjacent
charge zero. Thus a unit charge forces both interiors to fail if
$k_u>k_i$ and $l_j>l_u$ at each of them.

For necessary conditions start at any passing cut, even when all
minima fail. Multiply each signed jump in (3) by $2^{\rho J'}$,
where $J'$ counts ones from that start to the jump end. The sum
telescopes to $\delta z_{\rm start}$. Each weighted magnitude is
between $A$ and $(1+\delta)A$. Since
$k_j-\lambda l_j=\rho j_j-E_j-m$, these magnitudes are a common
positive factor times
$$
                          |d|2^{k_i}3^{-l_j}.                  \tag{6}
$$

## One charge and the first three failure counts

For a single nonzero charge from $i$ to $j$ the complementary arc
contracts without a jump. Thus $A=(1-2^{-\eta})|z_j|$. Since
$168<AX$ and $X<12\cdot2^{st}$,
$$
                   7<(1-2^{-\eta})2^{st}.                    \tag{7}
$$
If $\eta<1/p$ this forces $st>\log_2(7p)$. At a ceiling date with
$s\le5/3$, a single failure would leave just one charged segment,
of length two, whereas $2^{10/3}/2<7$. This excludes one failure
for every clearing on all sufficiently large ceiling dates.

Suppose now that $p\ge1000$ and $0<\delta\le1/10000$.
We show that the plain test excludes one through three failures.
For the enlarged test assume also
$$
 |a-b\lambda|>\eta\qquad(a\in\mathbb Z,\quad 0<b<p,\quad b\in\mathbb Z).
                                                               \tag{8}
$$
Here $a,b$ are approximation indices independent of the split.
Then one and two failures are impossible, and three require integers
$a,b$ with
$$
              1<5\cdot2^a/3^b<1+\delta,\quad
              0<a<S,\quad 0<b<p.                              \tag{9}
$$

Indeed $\lambda<1.585$ and $\eta\le2\delta$ give $s<1.5851$,
so $2^{2s}<9.01$ and $2^{3s}<27.01$. Starting at a minimum,
the one of rank $r$ from zero has height at most $(s-1)r$.
Thus $Z\ge\sum_{r=0}^{19}2^{(1-s)r}>2.99$, using
$2^{1-s}>6665/10000$.

For a segment of length $t$ as in (2), substitution into (1) gives
$$
 h_j=\tau h_i+U-(1-\tau)/\delta,\qquad
 U=\frac1Z\sum_{\substack{0\le b<t\\w_{i+b}=1}}
          2^{-H_{i+b}}2^{-\rho(J-J_b)}.
$$
The one at offset $b$ of rank $r=J_b$ has height $H_i+sr-b$,
and $b\le r+t-J$. Use the last expression for $X$ in (3) to get
$$
 UX\le\frac{2^{sJ+t-J}}Z\sum_{r=0}^{J-1}(2/3)^r .
$$
This majorant increases with $J$ at fixed $t$, giving $UX<5.1$
at $t=2$ and $UX<19.1$ at $t=3$.

Two allowed positions in $I$, one multiplied by $\tau$, differ
by at most the length of $I$ since $0\in I$. Also
$(1-\tau)/\delta\le J/p$ by convexity of $(1+\delta)^{-J/p}$
in $\delta$. Consequently at $t=2,3$ a nonzero jump satisfies
$$
                 168|d|/X<A\le |I|+0.003+U .
$$
At $t=2$ this gives $A\le3.003+5.1A/168$ and
$A>168|d|/(12\cdot9.01)$. Thus $1.553<A<3.098$ and $|d|=1$.
The plain upper bound with $1.003$ in place of $3.003$ is
impossible. At $t=3$ we get
$168|d|<3.003\cdot12\cdot27.01+19.1<1008$, hence $|d|\le5$.

With one to three failures a solitary charge has $t\le4$, impossible
by (7) since $1-2^{-\eta}<\delta$. With at least two charges one
segment must have length two, proving the plain exclusion.
Three charges would all have length two. Two of the same sign
would then outweigh any opposing term in (6) by more than
$2\cdot1.553-3.098(1+\delta)>2\delta$, contradicting the telescoping
sum. This leaves two charges, necessarily opposite, at lengths two
and either two or three.

If neither absolute charge is five, both have prime factors only
among two and three. By (4) and (6) the ratio of second to first
weighted magnitude in a traversal is $v=2^a/3^b$, where $a,b$
are the differences of the $P,R$ positions. Both are strictly
internal to the lap ranges. Restarting with the other charge gives
$(1+\delta)/v$. By (8), either $a-b\lambda<-\eta$ or
$a-b\lambda>\eta$. In the latter case (8) for $(S-a,p-b)$ forces
$a-b\lambda>2\eta$. Thus one traversal has ratio above
$(1+\delta)^2$. The larger magnitude is at least $1.553$ in
either traversal, yielding discrepancy greater than
$1.553(1-(1+\delta)^{-2})>2\delta$, again impossible.

If a five occurs it must be on the length-three segment. Take it
second, giving $v=5\cdot2^a/3^b$ with the same internal ranges.
Its weighted magnitude exceeds $840/(12\cdot27.01)>2.59$.
Outside (9) one traversal has ratio at least $1+\delta$, hence
discrepancy at least $2.59\delta/(1+\delta)>2\delta$. This proves
the necessary condition including exclusion of the endpoints.

## Upper convergents and the factor five

The continued fraction of $\lambda$ is infinite since no positive
powers of two and three coincide. Starting from $(0,1),(1,0)$,
each column is the latest column times the current partial quotient
plus the preceding column. Thus consecutive columns have determinant
of absolute value one. Substitution of the remaining complete
quotient $x>1$ at an upper convergent $(S,p)$ with predecessor
$(A,B)$, $0<B<p$, gives $\lambda=(xS+A)/(xp+B)$. Hence
$A-\lambda B=-x\eta$ and $\eta=1/(xp+B)<1/p$. A vector with
integer coordinates and denominator strictly between zero and $p$
in this basis uses the predecessor alone or has coefficients of
opposite signs. Its absolute error is therefore greater than $\eta$.
This proves (8). The errors alternate signs and the denominators
grow unboundedly, giving infinitely many upper dates satisfying
the small-$\delta$ hypotheses.

At $(S,p)=(24727,15601)$ take $(A,B)=(1054,665)$. Directly
$SB-pA=1$, $54000D<T$, $D>0$, and $3^{p+B}>2^{S+A}$.
Thus $A-\lambda B<-\eta$ and the same basis argument gives (8).
For each $1\le b<15601$, take the least $a\ge1$ with
$5\cdot2^a>3^b$. The integer check gives
$54000(5\cdot2^a-3^b)\ge3^b$ in every case. Larger $a$ only
increase the excess, so (9) fails. This proves the lower bound
four without restricting $c$.

## Two failures at arbitrarily small excess

**Triple construction.** Along any sequence $k\to\infty$,
$0<n-\lambda k\to0$, take $S=3n,p=3k$. Eventually a primitive word at
clearing $c=2^n-3^k<2^{S/3}$ has exactly two failures, at the split
$a=0.9324$.

Let $\theta=2^n/3^k$ and take the least positive $t$ with
$$
 B=\frac{6^t}{56c}>120.
$$
Then $B\le720$. (16) gives $t=n/(1+\lambda)+O(\lg k)$. Put $i=99$,
$r=152+t$, $J=99+k-t$. Form one period of length $n$, with ones at
$$
 0,\ldots,J-1,\qquad r+1,\ldots,r+k-b-J,\qquad
 \lfloor nz/k\rfloor\quad(k-b\le z<k)
 \tag{10}
$$
for $0\le b\le600$. These lists are strictly successive and disjoint for
large $k$. In fact $J/k\to1/(1+\lambda)$, $r/k\to\lambda/(1+\lambda)$, and
the end of the middle list divided by $k$ tends to
$2\lambda/(1+\lambda)<\lambda$. Triple this period. Move the one at $r+1$
back to $r$ only in the first copy.

The new height at $r$ is
$$
 sJ-r=99(s-1)-53+n-(1+s)t\longrightarrow+\infty.
$$
Indeed $n-(1+s)t=-\lg(56B(1-\theta^{-1}))-(s-\lambda)t$ with the last term
tending to zero. The original start of that run is one unit lower in
height. All odd positions have nonnegative raw height and the minimum zero
is preserved, since heights rise on runs of ones, and a zero descends to
the next one or another zero.

At $b=0$, $Z$ is bounded by six geometric sums of ratio $2^{1-s}$ and is
less than 120. Each increase of $b$ relocates one high final term in the
middle run to height in $[0,1)$ in each copy. The increase is positive and
at most three for large $k$. At 600 the tail alone contributes more than
900. Stop just before the first $Z\ge B$. Then $B-3\le Z<B$ and $M=6^t$ is
precisely the required base, with $56<M/(cZ)<57.5$.

Use unit charges $-1,+1$ on $[i,i+2]$ and $[i+n,i+n+2]$. Elsewhere mark
all cuts with zero transport charge. At either starting point
$H_i=99(s-1)$ tends to a value between 57.91 and 57.92. Direct
substitution gives $\alpha_i=53$ and $\beta_i=\beta_{i+2}=1$ eventually.
In particular $l_{i+2}=100$ for the first jump. Let $V$ be (10) before the
move. Directly,
$$
 N=N(V)D/c-2^r3^{p-1-J},\quad
 \Sigma=2^{152}3^{p-100-k}c,\quad
 M\Sigma=c\,2^r3^{p-1-J}.
$$
Thus (5) holds exactly. Both jumps have size
$$
 A=\frac{3M}{cZ}\frac{3}{2^{H_i-53+2s}}<1.93
$$
eventually. Here $2^{4.91}>30$ and $2^{2s}>9$. From one jump end to the
next there are $k$ ones in the short direction and $2k$ in the other.
Solving the two real equations gives the errors just after the negative
and positive jumps respectively,
$$
 -A\frac{\theta^2+\theta}{1+\theta+\theta^2},
 \qquad A\frac{\theta^2}{1+\theta+\theta^2}.
$$
In between they contract. Eventually all errors lie in $[-1.30,0.66]$.

For any cut the ordered weights around the circle before the move consist
of three repetitions, hence $\mu_i\ge1/3$ by grouping ranks $v,v+k,v+2k$.
After the move the weights still occur in that cyclic order with a single
weight decreased by less than one. This holds even for a cut between the
exchanged bits by using the appropriate cyclic starting rank in the old
list. Therefore $h_i\ge(1/3-1/Z)/(1+\delta)>0.31$ eventually. Together
with $h_i\le1$ this fits the enlarged intervals. The inverse lemma proves
exactly two failures. Finally $D\mid qc$ since the perturbation in $N$ is
a unit modulo $D$. By (16), $q\ge D/c>2^{S/2}$ eventually, impossible for
a proper power by the shorter return equation.

Taking $(n,k)$ from the upper convergents gives infinitely many
such triples. Together with (7)
this gives the liminf at the one-third exponent. The next argument lowers
that exponent.

### Reducing the clearing exponent to one eighteenth

**Multiplicity construction.** Keep $k\to\infty$ and $0<n-\lambda k\to0$.
Now use $m$ for the multiplicity, taking any fixed $2\le m\le18$, so
$S=mn,p=mk$. Then $F_{2^{S/m}}=2$
eventually, again with a primitive witness at $c=2^n-3^k$.

To see the tradeoff, keep the first two charge starts $i,i+n$ with two
ones each, unit signs $-,+$, and the same expression $H_i=(s-1)i$ for the
local height. Write
$\alpha=\alpha_i$, $\beta=\beta_i=\beta_{i+2}$. In (10) replace the
parameters by
$$
 J=i+1-\beta+k-t,\qquad r=i+\alpha+t,\qquad
 B=6^t/(56c).
$$
Take $m$ copies and make just the first move. Whenever the indicated
positions fit with a preserved minimum, the two-charge calculation now
gives
$$
 \Sigma=2^{i+\alpha}3^{p-i-2+\beta-k}c,\quad
 M\Sigma=c2^r3^{p-1-J},\quad A=\frac{3M}{cZ\,2^{E_i+2s}} .
$$
To check the first identity, the negative and positive terms share
$2^{i+\alpha}3^{p-i-2+\beta-k}$ and leave $2^n-3^k$ after factoring.
The change to $N(V)D/c$ is $-2^r3^{p-1-J}$. Here $M=6^t$ is required. Put
$G=\sum_{u=0}^{m-1}\theta^u$. Immediately
before the negative jump, meaning the error transported to its end without
adding that jump, the value is $A/G$. This follows by transporting through
one period to the positive jump and then $m-1$ periods back. Hence the two
post-jump errors are $-A(1-1/G)$ and $A\theta^{m-1}/G$. The grouped-rank
lower bound becomes
$$
 h_i\ge\left((m-1)/(2m)-1/Z\right)/(1+\delta)
$$
at every cut. These identities also apply to the finite check below.

We can make the exponent loss $E_i$ approach $2+\lambda$ from below while
keeping both ternary depths equal. Put $\sigma=1/100000$. Choose a fixed
$\beta\ge1$ such that $0<\{(\beta+1)\lambda\}<\sigma$, and let
$L=\lceil(\beta+1)\lambda\rceil$. Choose a fixed arbitrarily large $i$
with $\{(\lambda-1)i\}\in(1-2\sigma,1-\sigma)$. Both choices follow from
the elementary irrational rotation argument in the all-date construction
below, which works for arbitrarily fine meshes and for every translate.
Fix $a$ by
$$
        (1-a)(\lambda-1)i=L-\sigma/2.
$$
Choose $i$ so large that $2(1-a)<\sigma/4$. At the limiting slope and at
all sufficiently close slopes from above, the two inner floors for the
ternary depth at $i,i+2$ equal $L-1$, whose quotient by $\lambda$ has
floor $\beta$. At the limit $\alpha=\lfloor(\lambda-1)i\rfloor-L$ with
strict margins, and
$$
 E_i>2+\lambda-3\sigma .
$$
Indeed at the limit $E_i=\{(\lambda-1)i\}+L-\lambda\beta$, giving the
displayed strict lower bound. All these inequalities persist since $i$ is
fixed. Irrationality throughout follows from unique factorization.

Take $t$ least with $B>10^6$ and allow $0\le b\le 7000000$ in (10). All
new indices differ from the original construction by bounded amounts
independent of $k$ apart from the change of $t$ by a bounded amount. In
particular $sJ-r=E_i+s-\rho\beta+n-(1+s)t\to\infty$. The move increases
the height of that one by one, so its
contribution decreases. With $b=0$, the two runs per copy contribute less
than $6m$ in
total, below $10^6$. Now $B\le6\cdot10^6$ and each increase in $b$ adds at
most $m$, eventually positively. The tail alone at the upper endpoint
contributes more than $7\cdot10^6$ since $m\ge2$. Thus $B-m\le Z<B$ can be
achieved, making $M=6^t$ the least base. The amplitude satisfies
$$
 A<\frac{14}{9}\,2^{3\sigma}\frac{10^6}{10^6-18}<1.556.
$$
As $\theta\to1$, the positive error is bounded above eventually by a
constant less than one. For the negative error use the strict inequalities
$$
 1.556(1-1/m)<1+\frac{m-1}{2m}-\frac1{999982}
 \qquad (2\le m\le18).
$$
They follow by checking the largest $m$, or by the rational loop in the
verifier. Thus the real margins persist for large $k$. The inverse lemma
and (7) give equality. Finally $q\ge D/c\ge2^{(m-1)n}$ by the
difference-of-powers factorization, strictly for $m>1$, so no proper power
occurs. Taking $m=18$ and using (7) at all sufficiently large ceiling
dates gives $\liminf F_{2^{S/18}}=2$ there.

## Exact finite witnesses on one ray

The verifier uses zero-based indices. In each example the common
denominator exceeds $2^{S/2}$, ruling out a proper power. The failed
indices in the statement are exactly the interiors of the charged
segments. In the triple example take
$n=24727,k=15601,t=9565,b=123$ in (10), perform the indicated exchange,
and use the split $a=0.9324$ and the two charges of the triple
construction. The interval for $Z$ lies in $[274.454,274.467]$. The
calculations check the least base, congruence, and every required real
window directly, without using any asymptotic threshold.

For the twelvefold example take $m=12$, the same base pair, $t=9566$,
$b=187$, $i=5161$, $a=1-6622/10^6$. The parameters of the
multiplicity construction are $\alpha=2998$, $\beta=11$, $J=11186$,
$r=17725$. The
verifier checks the base word, the swap and the two clock depths,
$1651<Z<1652$, the least base, $0<\delta<1/4000$ and $A<1.586655$. It
subtracts the one weight lost in the swap from twelve times the original
sum. The exact geometric factors in the multiplicity construction certify
the two real margins directly, and (5) certifies all congruences. The
reduced denominator has 296712 bits. Inequality (7) rules out one failure.

For the primitive base date itself take $S=24727,p=15601$, $i=19653$,
$j=14924$. Write $u_z=\lfloor Sz/p\rfloor$. The first 6552 one positions
in rank order are
$$
 u_z-\min(6,\max(0,u_z-z-u_{135}+135)),\quad 0\le z<6552 .
$$
Continue with consecutive positions until there are $j$ ones. Place 665
consecutive ones starting at $i$, then $p-j-665$ consecutive ones starting
at $i+1054$. Use $a=995005/1000000$, $+1$ on $[i,i+3]$ and $-1$ on
$[i+1054,i+1057]$. Both starts have $\alpha=3980$ and both ends
$\beta=11$. Hence
$$
 \Sigma=2^{i+3980}3^{p-j-3+11}
 -2^{i+1054+3980}3^{p-j-668+11}.
$$
Here $\gcd(N,D)=1$. For the exact dyadic bounds $Z_-,Z_+$ defined below
take the least $t\ge1$ with $6^t\ge200000D Z_+$. Take the largest odd $c$
strictly below $\lfloor6^t/(56Z_-)\rfloor$ satisfying (5). The verifier
computes this progression modulo $2D$, checks $0<c<2^S$, the least base
and all arc conditions. Here $171.899<Z<171.907$. The largest normalized
error is below 1.812 and occurs when the real interval has enough space
above $x_i$. The indivisibility test following (5) certifies four
failures.

**Enclosures.** Use scale $U=2^{56}$. Starting with $U/2$ for both bounds,
apply $v\mapsto\lfloor\sqrt{Uv}\rfloor$ to the lower and
$v\mapsto1+\lfloor\sqrt{Uv}\rfloor$ to the upper 14 times. These enclose
$U2^{-1/16384}$. Repeated multiplication and division by $U$ rounding
outwards gives both bounds at each mesh point. For $H=m+v$ with $0\le v<1$
use the next mesh point for the lower, the preceding or equal point for
the upper, and shift by $m$ rounding outwards. Sum over ones for
$Z_-,Z_+$. In the normalized error at a high cut, keep the integer shift
in the denominator to avoid underflow. If $R_i=D r_i$, the checker starts
with $R_0=\Sigma$ and at every marked step divides $3^L R_i+Dd$ exactly by
$2^K$. It checks return and independently rebuilds $\Sigma$ from the
clocks. At each arc start it encloses
$$
       \frac{3M R_i\,2^{\alpha_i}3^{\beta_i}2^{-H_i}}{cDZ}
$$
including contraction anywhere in $[1/(1+\delta),1]$ with either sign. It
rounds out to millionths. To enclose $\mu_i$ use the same mesh weights in
the rank sum and opposite bounds in the denominator. Moving past a one
subtracts the total weight from the rank sum and adds $p$ times the
departing weight, an identity valid separately on both lists. Equation (1)
now certifies the window at each marked cut. This construction verifies
existence at one split. The lower bounds quantify over **all** splits and
placements.

## Bounded failures at every large ceiling date with a larger clearing

**All ceiling dates.** At every sufficiently large ceiling date there is a
primitive word with $q=D$ and an odd $c<740D$ giving between one and 48
failures. With the plain rule the upper bound becomes 72.

We give the details since a congruence that requires a free residue of $c$
has a different cost from Triple construction.

**A unit numerator lemma.** Suppose a word template has a contiguous
stretch of $m\gg p$ disjoint consecutive two-bit slots, each independently
$10$ or $01$, with the remaining bits fixed and $S\le2p$. Here and below
$\gg$ means a constant lower multiple. Some filling has $\gcd(N,D)=1$ for
all sufficiently large $p$.

Indeed the random numerator is a constant plus independent fair bits times
coefficients in ratio $4/3$, each a product of powers of two and three.
Modulo $b>1$ dividing $D$ these are units. For each nonconstant additive
character, take the signed least representatives of its frequencies times
the coefficients. They are nonzero. In any $1+\lceil\lg b\rceil$
consecutive places some absolute value is at least $b/8$. Otherwise
$3u_{i+1}=4u_i$ holds over the integers since the difference has magnitude
below $b$, forcing the first representative divisible by
$3^{\lceil\lg b\rceil}>b$. The corresponding fair-bit characteristic
factor has magnitude at most $\cos(\pi/8)<31/32$ by the half-angle
formula. Multiplication and the geometric-series identity for the sum of a
character over a full residue system give
$$
 |\Pr(b\mid N)-1/b|\le(31/32)^{\lfloor m/(1+\lceil\lg b\rceil)\rfloor}.
$$
For primes dividing $D$ up to $p^2$, truncate inclusion-exclusion at the
first odd integer $k\ge(\lg p)^2$. This gives a lower bound, since on an
outcome with $r>0$ hits the truncated alternating binomial sum is
$(-1)^k\binom{r-1}{k}$ (zero past the end). There are at most $2p$
relevant primes. The moduli have logarithm $O((\lg p)^3)$, and at most
$(2p+1)^{k+1}$ terms occur. The total uniformity error is $o(p^{-4})$. For
independent probabilities $1/l$ the truncated sum differs from the full
product by at most
$$
 \sum_{j>k}(1+2\ln p)^j/j!=o(p^{-4})
$$
by the integral bound on the harmonic sum and $j!\ge(j/\mathrm e)^j$ from
integrating $\ln$.

All prime divisors here are odd, so the independent product is at least
the product over all odd integers from 3 through $p^2$. We have
$$
 \prod_{\substack{3\le i\le p^2\\i\ {\rm odd}}}(1-1/i)
 \ge \left(\prod_{i=2}^{p^2}(1-1/i)\right)^{1/2}=1/p,
$$
by pairing each odd index with its smaller even predecessor. Use the
character estimate also on individual primes $p^2<l\le2^{\sqrt p}$. The
count of primes above $p^2$ dividing $D$ is at most $2p/(2\lg p)$ by their
product. Thus their individual uniform costs sum to $o(1/p)$ and the
errors are exponentially small in $\sqrt p$. For larger primes condition
on all but the first $r=\lfloor\sqrt p/3\rfloor$ slots. Up to a unit their
coefficients are $4^j3^{r-1-j}$. Subset sums are distinct integers by the
least differing base-four position modulo four after division by its power
of four. Their total is $4^r-3^r<l$. Each prime therefore costs at most
$2^{-r}$. This proves the lemma.

**Preparing many jumps.** Specify positions of ones $A_j$ by odd rank. Use
$A_j=j$ through rank 199. From 200 through $\lfloor p/100\rfloor$ use
$\lfloor sj\rfloor-100$, subject to the modifications below. Then continue
by consecutive positions until rank $\lceil p/2\rceil-1$. Use
$\lfloor sj\rfloor$ from $\lceil p/2\rceil$ through
$\lfloor51p/100\rfloor$. Continue by consecutive positions to rank
$\lfloor3p/4\rfloor-1$, then put $\lfloor p/100\rfloor$ consecutive free
slots as in the lemma, then consecutive ones and final zeros to length
$S$. The lists fit for large $p$. In particular the climb before the slots
adds at least $(s-1)(0.23p)-2$ to the height and the slots lose at most
$2\lfloor p/100\rfloor+1$. All heights are nonnegative with minimum zero.

Within $p/500<j<p/250$ use 12 disjoint successive rank intervals of equal
length up to rounding. In each select $\gg p$ ranks at mutual distances at
least six, also across intervals, with $\{sj\}\in[0.820,0.821]$. To see
availability, a fixed finite initial segment of the multiples of $\lambda$
forms a circular net of mesh less than $1/4000$. Indeed pigeonholing
fractional parts produces a nonzero signed step of size less than $1/8000$
modulo one, and finitely many forward multiples of that step cover the
circle to this accuracy in either direction. For $s\to\lambda$ the same
finite segment has gaps less than $1/2000$, as does every translate. Use
disjoint blocks of this fixed length with six spare positions at each end.
At selected ranks replace the next three positions by $A_j+1,A_j+2,A_j+3$.
These moves only advance ones, the next unaltered rank still fits, and the
selected heights are unchanged.

Choose a unit numerator filling. The central ranks near $p/2$ contribute
at least $p/300$ to $Z$ for large $p$. The earlier high plateau
contributes at most $p2^{-100}$, and consecutive climbs contribute bounded
geometric sums. The free slots are exponentially high. Thus for cuts in
the selected region, including the four following bits, the relative ranks
of the central ones lie between $0.496-O(1/p)$ and $0.508+O(1/p)$.
The mass outside this central range is at most
$300\cdot 2^{-100}+o(1)$ after normalization. Thus $\mu_i$ lies in
$[0.48,0.53]$ eventually. In (1) the lower bound can be
sharpened to $\mu_i\ln(1+\delta)/\delta$ by $e^x\ge1+x$. Since
$\ln(1+\delta)/\delta\ge\ln2>2/3$ for $0<\delta<1$ (integrate the tangent
to $1/x$ at $3/2$ on $[1,2]$), here $0.32\le h_i\le0.53$.

**Cancellation.** Use $a=0.962$, and choose length $t=3$ for enlarged or
$t=4$ for plain. At a selected start $i=A_j$ we have $\alpha_i=96$,
$\beta_i=\beta_{i+t}=1$. Define the positive weight
$$
 b_i=2^{\rho(j+t)}2^{-(H_i-96-\lambda+st)} .
$$
This is the weighted jump (6) divided by $3M/(cZ)$, starting the lap at
zero. The ratio of any two such weights is at most $2^{0.003}<1.003$. Also
$174 b_i<0.71$ for $t=3$ and $174 b_i<0.24$ for $t=4$. For example
$2^{4.82}>28$, $2^{\rho(j+t)}<1.005$ eventually, and $2^s>3$.

Choose one rank in each of the 12 intervals. There are $\gg p^{12}$
choices, with sums of weights in a bounded interval. Sorting gives two
different choices with sum difference $O(p^{-12})$, allowing ties.
Subtract, cancel coincidences, and place the resulting unit charges on
their respective segments. Mark every cut except the interiors of these
segments. By (16) the sum difference is less than $\delta/17400$
eventually. This choice precedes the choice of $c$.

Take the least power $M=6^{n_0}\ge7000ZD$. The interval
$[M/(58Z),M/(57Z)]$ has length greater than $2D$. Since $N$ is a unit
there is an odd $c$ in it satisfying (5). Then $M$ is exactly the least
required base and $c<42000D/57<740D$. The absolute initial error is at
most $1/100$ by the cyclic weighted sum. Each completed interval
contributes in magnitude at most $0.003$ times the largest weighted jump,
and the one unfinished interval contributes at most that largest jump.
Consequently throughout the selected region
$$
 |z_i|\le0.01+(1+12\cdot0.003)
 \begin{cases}0.71& t=3,\\0.24&t=4.\end{cases}
$$
These bounds fit the two respective rules there. Before this region the
magnitude is at most $0.01$, and after it at most $0.02$ by the total
cancellation. This suffices everywhere for the enlarged rule. For the
plain rule we must also control endpoints when $h_i$ approaches zero or
one.

For that purpose one can demand a smaller fixed multiple of $\delta$ in
the sorting step. In fact among the $p$ ranks in any cyclic ordering, each
normalized weight is at most $300/p$. At most $p/1200+1$ ranks lie at
either specified end within fraction $1/1200$ of that end. Thus at least
half the weight has $J_t/p\ge1/1200$, and at least half has
$1-J_t/p\ge1/1200$, for large $p$. By (1) and convexity, $h_i\ge1/4800$
and $1-h_i\ge1/2400$ everywhere. Choose a difference below
$\delta/(174\cdot 20000)$, possible by the same comparison. This gives
exterior errors at most $1/10000$.

The inverse lemma gives all marked successes. At least one charge is
nonzero, so exact clearing is impossible by uniqueness. At most 24
segments each omit $t-1$ cuts. Finally $q=D>2^{S/2}$ eventually by (16),
proving primitivity.

**Five intervals.** The preceding proof uses twelve intervals only to get
$p^{-12}=o(\delta)$. By
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|the rotation bound in L15339, Section 8, (3)]],
$\delta\ge(\ln 2)\eta\gg p^{-91/20}$. Instead partition the same rank
range into five successive intervals, still with $\gg p$ separated
choices in each. The difference is now $O(p^{-5})=o(\delta)$.
It meets even the plain tolerance above. At most five intervals can
contribute completed pairs, so the partial sum bound only decreases.
All other estimates use the original range of ranks and unchanged
split and clearing parameters. The bounds on the absolute errors in the
selected region are now
$0.01+1.015\cdot0.71=0.73065$ and $0.01+1.015\cdot0.24=0.2536$.
There are at most ten charged segments. They omit at most 20 or 30
cuts respectively.

## Distance and number of exactly cleared words

### Distance without a width or rank restriction

**Distance bound.** At fixed strip totals let
$$
 X_0=\frac{p2^S}{3D},\qquad Y=\lg\big(c(1+X_0)\big).
$$
For two distinct necklaces with denominators dividing $c$, any alignment
of any rotations by matches, substitutions, deletions and insertions, with
$d$ nonmatches, satisfies
$$
 S+1\le (Y+sd/2+1)\frac{\lambda^{d+1}-1}{\lambda-1}.           \tag{11}
$$
This also holds for Hamming distance between any two different marked
words, even within one necklace. If both minimum cuts are aligned, one may
drop $sd/2$. The two denominators can always use their least common
multiple for $c$.

At each alignment vertex use the two current heights, keeping the
corresponding height unchanged at a blank. Their difference changes only
at a nonmatch, by at most $s$ in absolute value. Over the circle the total
change is zero, so the oscillation of the difference is at most $sd/2$ by
adding only the positive increments. At a height minimum of the first word
the other height is therefore at most $sd/2$, by comparison with the other
word's minimum. Cut the alignment at this vertex.

By (1), $Z\le p$ gives $x_i\le2^{H_i}X_0$ at every cut. The labels $u=cx$
are positive integers. The parity of $x=u/c$ is uniquely determined since
its reduced denominator is odd. Thus equality at any aligned vertex forces
equality of the two rotated words by forward iteration. This contradicts
distinct necklaces. In a Hamming comparison of distinct markings, equality
at the same date likewise forces equality of the markings by periodicity.
For two different labels, a common segment of $b$ bits with $J$ ones gives
$$
                 2^b\mid u-u',\qquad 3^J\mid u_{\rm end}-u'_{\rm end}.
 \tag{12}
$$
Indeed the difference transports by $3^J/2^b$. In particular a common
segment needs $2^b<\max(u+c,u'+c)$. At the chosen start this maximum is at
most $2^{Y+sd/2}$ by (1). Each alignment column increases it by a factor
at most $3/2$, since an odd step sends $u+c$ to $3(u+c)/2$ and a zero or
blank does not increase it. If $m$ columns have been consumed, the next
matching run has length at most $Y+sd/2+(\lambda-1)m$. Including a
following nonmatch gives the update $m\mapsto \lambda m+Y+sd/2+1$ as an
upper bound. Allow one dummy nonmatch after the last run, even if empty.
The resulting length is at least $S+1$. Iterating $d+1$ times proves (11).

By (16), $Y=O_B(\lg S)$ for $c\le S^B$. If $d\ge2\lg S/\lg\lambda$ the
claimed asymptotic distance already holds. Otherwise taking logarithms of
(11) gives $d\ge(\lg S-\lg\lg S)/\lg\lambda-O_B(1)$. Thus for the exact
integer core, any edit ball of radius less than half the least $d$
permitted by (11) contains at most one necklace, by concatenating
alignments. The bound is unconditional even if the core is empty. The
limited comparison within a necklace is essential, since deleting the
first letter and appending it can rotate a word at cost two.

### Pooling all widths, all periods and all denominators

Write $h=-r\lg r-(1-r)\lg(1-r)$ at $r=1/\lambda$. A primitive necklace is
counted once, at its least period. Consider only native positive rational
cycles. In this subsection $q$ always means **reduced** denominator. For
$0<u\le1$ define $\mathcal P_q(u)$ by $u/2<\delta\le u$ across all
periods. The following estimate uses no irrationality measure.

**Counting bounds.** With $R=\max(1,q/(3u))$ and $L=\max(1,\lceil\lg R\rceil)$,
$$
        |\mathcal P_q(u)|\le 2^{36} R^h/\sqrt L .              \tag{13}
$$
On any primitive upper direction $(a,n)$, $\epsilon=a-\lambda n\in(0,1)$,
let $B_m$ be the sum of $q^{-2}$ over primitive necklaces at $(ma,mn)$.
Then
$$
         \sum_{1\le m<1/\epsilon}B_m
       \le 2^{52}\frac{\epsilon^{-h}}{\sqrt{1+\lg(1/\epsilon)}} . \tag{14}
$$
The same bound covers just the integer cycles. For exact clearing $c$ at a
single ceiling date $(ma,mn)$, including powers, a finite necklace bound
is
$$
      2^{36}\sum_{d\mid m}\sum_{q\mid c}
            \frac{\max(1,q/(3u_d))^h}
                 {\sqrt{\max(1,\lceil\lg\max(1,q/(3u_d))\rceil)}},
      \qquad u_d=2^{d\epsilon}-1 .                              \tag{15}
$$
Multiply by $ma$ for a marked-word bound. One may discard terms where
$q\nmid2^{da}-3^{dn}$. If $(a,n)$ is not reduced, first reduce the
direction.

First consider any finite family of the specified primitive cycles with
$S\ge32$. Use **all** shortcut markings. Their integer labels $xq=v$ are
distinct across the family by deterministic continuation and primitivity.
Advancing a fixed number of steps permutes this set. By multiplying the
step ratios on each cycle,
$$
        \sum_{w_i=1}\ln(1+q/(3v_i))=\ln(1+\delta).
$$
Also $v_i\ge R$ by (1), and $R\le2^S$ since $q\le D$ and $\delta\le u$.
Thus each cycle contributes at least $3u/(4q)$ to the sum $P$ of $1/v$
over all markings, by $\ln(1+\delta)\ge\delta/2$ and $\ln(1+x)\le x$.

Use shells $2^jR\le v<2^{j+1}R$ for $j\ge0$. Advance $b=L+j$ shortcuts to
$v'$. Call a start falling if $v'<v/(64\cdot2^{j/32})$. Its weight is
bounded by $2^{-j/32}/(64v')$. By injectivity for each fixed shell,
summing falling weights gives at most
$$
       \frac{P}{64(1-2^{-1/32})}<3P/4 .
$$
For all other starts let $J$ be the number of ones in the $b$ bits. Their
additive log gain above $J\lambda-b$ is at most
$\lceil b/S\rceil\eta\le2+j/32$, using positivity of every gain and
$L\le S$. Therefore
$$
                       J\ge r(b-8-j/16).
$$
The first $b$ bits determine $v\bmod 2^b$ by the segment equation with
multiplier $q$ on the offset. The shell length is at most $2^b$, so each
word represents at most one start there.

For completeness the number of these words is at most
$$
          9\,2^{hb+\xi(8+j/16)}/\sqrt b,\qquad
          \xi=r\lg(r/(1-r)).
$$
Under the Bernoulli law of bias $r$, each weight class has probability at
most $3/\sqrt b$. Indeed its probability is a coefficient of $(1-r+rz)^b$,
bounded by the average modulus on the unit circle by integrating the
finite expansion. At angle $t$ with $|t|\le\pi$ this modulus is at most
$\exp(-2br(1-r)t^2/\pi^2)$ by $\sin(|t|/2)\ge |t|/\pi$ and
$1-x\le e^{-x}$. On substituting $y=\sqrt{2br(1-r)}|t|/\pi$, use
$\int_0^\infty e^{-y^2}dy\le1+e^{-1}$ by comparison with $e^{-y}$ beyond
one. Since $r(1-r)>0.23$ this gives the claimed constant. The reciprocal
individual word probability is $2^{hb-(J-rb)\lg(r/(1-r))}$. Sum from the
first permitted $J$ using a geometric factor $1/(1-(1-r)/r)<3$.

Here $0.94<h<0.96$, $0<\xi<0.52$. Indeed $0.630<r<0.631$.
Binary entropy decreases there and $r\lg(r/(1-r))$ increases.
The evidence checks the endpoint bounds by integer powers. The shell
weights thus sum over the nonfalling part to at most
$$
 \frac{9\cdot 2^5\,2^{hL}}{R\sqrt L}
 \sum_{j\ge0}2^{-j(1-h-\xi/16)}
 \le \frac{9\cdot32\cdot256\,2^{hL}}{R\sqrt L}.
$$
Since this bounds at least $P/4$, $q/u\le3R$ and $2^L\le2R$, the claimed
constant has room to include all $S<32$. Indeed those words number less
than $2^{32}$ and $R^h/\sqrt L\ge1$ (use $R>2^{L-1}$ for $L\ge2$). Taking
arbitrary finite families proves (13) even without first assuming
finiteness.

For (14), pool the entire collection into $u=2^{-j}$ shells. Only
$j\le J_0=\lfloor\lg(2/\epsilon)\rfloor$ occur since
$\delta\ge\epsilon\ln2>\epsilon/2$. Then $R\le q2^j$, $L\ge (1+j)/4$ and
$\sum_{q\ge1}q^{h-2}\le1+1/(1-h)<26$ by integration. Moreover
$$
 \sum_{j=0}^{J_0}\frac{2^{jh}}{\sqrt{1+j}}
 \le\frac{2^{J_0h}}{\sqrt{1+J_0}}\sum_{l\ge0}(l+1)2^{-lh}
 \le\frac{5\cdot2^{J_0h}}{\sqrt{1+J_0}} .
$$
This proves (14), with slack. Every power in (15) has a unique primitive
root whose totals lie at a divisor of the multiplicity by coprimality.
Apply (13) to each possible root.

The argument also gives an explicit dependence on multiplicity. In a
dyadic range $M\le m<2M$, $m\epsilon<1$, one can replace $\epsilon$ by
$M\epsilon$ in (14), by the same shell proof. Count only the primitive
population in that assertion. This upper bound can exceed one. No
argument here forces all terms on any unbounded sequence of rays to
vanish.

## Effective logarithm separation and arithmetic details

We need a polynomial lower bound for the edit estimate and an exponent
below twelve for the sorting argument. On the whole strip,
$$
                  \delta\ge S\ln2-p\ln3>2^{-800}p^{-45/4}.      \tag{16}
$$

Let $A(n)$ be the lcm through $n$, $A(0)=1$, $h_0=1806$ and
$E=\{2,3,7,43,h_0\}$. The reciprocals sum to one. In
$V=n!/\prod_{d\in E}\lfloor n/d\rfloor!$, counting multiples of each prime
power $l^j$ gives contribution $b-\sum_d\lfloor b/d\rfloor$ to the
valuation at $l$, $b=\lfloor n/l^j\rfloor$. It is nonnegative, and
positive for $1\le b<h_0$ by the nonintegral last term. Hence
$A(n)\mid V A(\lfloor n/h_0\rfloor)$. The denominator counts sum to $n-t$
for $0\le t\le4$. The multinomial probability of those counts on $n-t$
trials with probabilities $1/d$ is at most one. Thus
$V\le n^4\prod_d d^{n/d}$ for $n\ge1$. Inducting with
$A(\lfloor n/h_0\rfloor)\le3^{\lfloor n/h_0\rfloor}$ gives the majorant
$n^4 C_0^{n/h_0}$ where $C_0=3\prod_d d^{h_0/d}$. The verifier checks
$A(n)<3^n$ for $1\le n\le10000$ and
$$
         C_0\,101^{h_0}<300^{h_0},\quad 10000^4<(101/100)^{10000}.
$$
Since $x^4(100/101)^x$ decreases thereafter by differentiation, induction
closes.

Use
$$
 f(t)=\frac{(t-2)^{30}(t-3)^{47}(t-4)^{32}(5t-12)^{12}(11t-24)^2}{t^{61}},
 \quad M_0=144\cdot10^{37},\quad U=M_0/3^{62}.
$$
It belongs to $\mathbb Z[t,12/t]$ by factoring it as
$$
 (t-7+12/t)^{32}(t^2-7t+16-12/t)^{15}(5-12/t)^{12}(11-24/t)^2 .
$$
On $[2,4]$, $|f|<1/M_0$ by the 20000 equal cells in the verifier. On each
use the larger endpoint magnitude for each linear numerator factor and the
lower endpoint for the denominator.

Take the first positive odd $l$ with $6p U^{-l}\le1/2$. The constant
coefficient $c_0$ of $G=t f^l$ is negative. All numerator roots are
positive and at the required degree $61l-1$ the sign is $(-1)^{62l+1}$.
Alternating coefficients give $|c_0|\le(14/5)|f(-14/5)|^l$. Let
$$
 I=(S-2p)\int_2^3 G(t)\frac{dt}{t}+(S-p)\int_3^4G(t)\frac{dt}{t}.
$$
The signs on those intervals give $0<I<2pM_0^{-l}$. The constant
contributes $c_0(S\ln2-p\ln3)$. Every other exponent is bounded in
absolute value by $62l+1$. At all endpoints $t,12/t$ are integral. Thus
after multiplication by $A(62l+1)$ the nonconstant contribution is an
integer, positive by the signs. The same multiplier sends $I$ below $1/2$.
Hence
$$
 S\ln2-p\ln3>\frac{(3^{62}|f(-14/5)|)^{-l}}{17}.
$$
Minimality implies $U^l\le12pU^2$ also for $l=1$. The verifier checks
$U>1$, $(3^{62}|f(-14/5)|)^4<U^{45}$ and $17^4(12U^2)^{45}<2^{3200}$. This
proves (16) using $\ln(1+\delta)\le\delta$.

## Finite checks and scope

For a path of odd states $z_i/r$ with $2^{g_i}z_{i+1}=m z_i+t_i r$,
let $A_j=\sum_{i<j}g_i$, $S=A_p$ and
$N_3(b)=\sum_{j<p}2^{A_j}3^{p-1-j}b_j$. Subtract the native law
edge by edge. This gives
$$
 2^S z_p-3^p z_0-rN_3(1)=N_3(b),\qquad
 b_i=(m-3)z_i+(t_i-1)r .
$$
An actual positive integer cycle requires closure, positive states,
$D>0$, every $b_i=0$ and reduced denominator one. A cancellation
in the sum does not check the local law. For example, the offsets
$-1,5,7$ in place of one give defects $-2,4,6$. Replacing three by
five gives $2z_i$. An edited step on a loop from 445 and the odd trap
$(3x-M)/2$ at $M=10^{12}+3$ also violate the local test. A native
rational path such as the one from $19/5$ passes the local law but
has denominator five. For a modified path the word estimates apply to
the native rational return of its binary word. The check on open
paths keeps both endpoints.

For example, on the 17-gap loops from 445 with initial successor
167, 83 or 41, the native denominator is 5077565 in each case.
Only the first successor is native. In that loop the edit leaves 167.
For open controls take $Q=2^s w$ with $0\le s\le8$ and
$w=3,9,15,75$. For starts $5,7,11,13,17,23$ require residue
$-1\bmod 2^{s+1}$. When needed take one shortcut, add $kQ$ and
advance $s$ native shortcuts to reach this residue. As
$0\le k<2^{s+1}$ varies, the $s$ parities agree. The final
displacement is $k3^Jw$ for the common count $J$, so exactly
one $k$ works. Then at each of 32 steps choose the unique one
of the shortcut and its translate by $Q$ retaining the residue.
The two differ by half the modulus. A separate path from five
takes the odd one of the shortcut and the shortcut minus one
for 128 steps. The accumulated defects in the two families
have opposite signs. These finite paths do not prove divergence.

The census checks use every ceiling necklace through $p=7$ and distinct
clearings in $\{1,5,12,q\}$. All split tables are obtained by testing the
breakpoints $i/H$ and $1-i/H$ for positive heights and integers
$0\le i\le H$, both endpoints and intervening midpoints. Both inner floors
are constant on each open piece. Small intervals use bisection for a
dyadic enclosure of $2^{r/d}$ by comparing $d$th powers after scaling.
Increase precision until the least base and integer endpoints agree on
both bounds. The 414 necklace-clearing cases include 109 with zero
failures. The congruence check works also when the minimum fails, by
telescoping from a passing cut and using the segment identity back to zero
modulo $D$ (two and three are units).

At $(27,17)$ enumerate odd integer labels $cx$ from 1 through
$\lfloor c X_0\rfloor$ for odd $c=1,5$ and iterate the exact scaled
recurrence. This covers every minimum by (1). There are no clearing-one
necklaces and exactly two at five, with least odd labels 187, 347.
Comparing all rotations gives minimum Hamming and ordinary unit-cost edit
distance six between these necklaces. For the latter use the prefix
recurrence taking the least of deleting, inserting, and matching or
substituting the last letter, with empty-prefix cost equal to length. The
verifier checks the spacing divisibility and a rounded form of (11) on 106
distinct comparisons, using $\lambda<8/5$, $s/2\le1$ and rounding the
initial log bound up. This finite example has no implication of a second
positive native integer cycle.

The integer case is checked over all admissible totals through
$p=46803$. At each $p$, $X_0$ decreases in $S$, so the integer floor is
largest at the bit length of $3^p$. The largest such floor is 285825386.
It suffices to prove that every integer $2\le x\le285825386$ drops
strictly below itself, by induction and the minimum bound. The first 17
steps use residue rows $(r,y,m)$ meaning $T_{\rm nat}^i(r+2^i u)=y+mu$ for
nonnegative integers $u$, with $T_{\rm nat}$ the native shortcut extended
by zero. Start with $(0,0,1)$ and split $u$ by parity. Each child at the
next depth applies the shortcut to $y$ or $y+m$ and multiplies $m$ by
three just at odd departures. Drop a row when the intercept has decreased
below the new starting residue and the slope is less than the new modulus.
For the remaining 6006 rows, check all 13097137 relevant lifts. A 12-bit
table applies the identical affine identity in blocks until descent,
requiring at most 32 blocks in this check. Thus the only integer words in
range are powers of $10$ up to rotation. This is a local replay bound,
with no claim about computational records.
