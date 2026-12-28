---
name: theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_proof
desc: |
  A carry fixes the distance and a unit residue. Rotate gap
  compositions and bound collisions by a power sum. For every
  target use a short merging prefix and strict suffixes. Near
  distance one only a final group of ones can be delayed.
tags: []
sources: []
created: 2026-12-26T22:59:25Z
updated: 2026-12-26T23:04:20Z
---

# theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_proof

***

For the [[theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/_index|distance bounds]] use binary logs.
Only Section 4 uses the arithmetic hypothesis. The last two
sections also cover the boundary cases of the statement.

## 1. Carries and dates

A parity word of length $j$ with $r$ ones in positions
$0\le i_1<\cdots<i_r<j$ gives
$$
       2^jT^j x=3^r x+c,\qquad
       c=\sum_{\nu=1}^r3^{r-\nu}2^{i_\nu}.                     \tag{6}
$$
This follows by composition. Each word gives a positive
integer inverse at $n$ exactly when $c\equiv 2^j n\bmod3^r$.
Indeed remove the last letter. A zero doubles the target.
For a one, reducing the congruence modulo three gives
$2n\equiv1\bmod3$, so $(2n-1)/3$ is a positive odd integer.
Subtract $2^{j-1}$ and divide by three to get the shorter
congruence. This proves sufficiency by induction. The reverse
steps also give uniqueness.

The distance is $c/3^r>0$. The least position is the exponent
of two dividing $c$. Subtract its contribution in (6) and
repeat to recover all positions. Appending zeros leaves $c$
unchanged. The upper bound $c\le2^{br}$ with $b=\theta+a$
therefore permits at most
$$
        \binom{\lfloor br\rfloor+1}{r}
                   =2^{r h(b)+O_b(\log r)}                      \tag{7}
$$
different carries by Stirling's formula. Each is a unit at
three by its last term.

Two has order $2\cdot3^{r-1}$ modulo $3^r$. Indeed its
order modulo three is two and the exponent of three in
$4^{3^i}-1$ is $i+1$ by induction using cubing. Thus every
unit occurs once in a period of $u$. On any interval of dates
in the statement each unit has frequency comparable to $3^{-r}$,
by counting complete periods. The same comparison holds after
removing an initial segment of $O(r)$ dates if the chosen
residue set has exponentially many members, by subtracting
at most $O(r)$ occurrences from the total.

Equation (7) gives the mean upper bound, hence the upper
bound in (1) and the upper bound outside $o(H)$ dates in
(3) by Markov's inequality.

## 2. A prescribed beginning and many short suffixes

Put $U=\lceil\log(2+M)\rceil$. Take integers $\ell\to\infty$
with $U=o(\ell)$ and $\ell=o(r)$, for example
$\ell=\lceil\sqrt{rU}\rceil$. Use
[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534 (1)]]
with its $j=0$, $u=U$, $k=\ell$ and $N=2\ell$.
The count displacement there is zero and $U/\ell\to0$.
The lower bound gives positive probability, so there is
a parity word $w$ of length $d=2\ell$ with $\ell$ ones
for which all shifts of magnitude at most $M$ have agreed
in site and odd count by $\ell$ steps. Use just the tracks
of dilation exponent zero.

This agreement holds for every lift of the word, using
the signed shortcut for the moment. Indeed a parity word
of length $d$ determines the start modulo $2^d$ by (6).
Changing a start by $2^d m$ preserves its first $d$ bits
and changes its site at step $i\le d$ by
$2^{d-i}3^{J_i}m$, by induction. The shifts therefore still
agree. If the common final target is positive, every shifted
start is positive since nonpositive integers stay nonpositive.

Write $q=r-\ell$. For any suffix $v$ with $q$ ones,
$$
                   c_{wv}=3^q c_w+2^d c_v .                    \tag{8}
$$
We have $c_w\le3^d-2^d$ by comparison with $d$ ones.
Choose $\theta<b'<b$ and $D=\lfloor b'q\rfloor$.
A word $v$ of length $D$ beginning with one is described
by the distances $H_1<\cdots<H_q=D$ from the end to its
ones, counting the last position as distance one. Their
successive increments form a composition of $D$ into $q$
positive gaps. We have
$$
                    2^{-D}c_v=\sum_{i=1}^q 3^{i-1}2^{-H_i}.
                                                                    \tag{9}
$$
At least $1/q$ of these compositions satisfy $H_i\ge iD/q$
for all $i$. Rotate a composition after a minimum of
$H_i-iD/q$, including $H_0=0$. The new partial sums have
the required property and each image has at most $q$ originals.
Thus a family of
$$
             2^{q h(b')+O_{b'}(\log q)}
$$
words satisfies $c_v\le q2^D/3$ for large $q$, by (9)
and $D/q>\theta$. The count follows from
$\binom{D-1}{q-1}$ and Stirling's formula. For each of these
words, (8) gives $c_{wv}\le2^{br}$ for large $r$, since
$q\theta+d\theta<br$ and $d+D<br$ both with linear slack.
For every $j\ge d+D$ append zeros to reach length $j$.
At dates with the corresponding residue this gives a center.
Distinct words in this family have distinct carries.

## 3. Frequencies without an arithmetic hypothesis

For all words of length $D$ and count $q$ let $N_z$ count
those with $c_v\equiv z\bmod 3^q$. Multiplication by $2^D$
permutes the residues, so the fixed-count power sum in
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
applies by (9), allowing $H_q\le D$ in the full family.
For fixed order $s>1$ its two outer ranges have dividing
points $b_s$ and $d_s$ with
$$
 (1-b_s)^s+3^{s-1} b_s^s=1,\quad 0<b_s<1,\qquad
 d_s=1-(1-b_s)^s .
$$
Both tend to $1/b_*$ as $s$ decreases to one. At each
fixed $0<x<1$ the derivative in $s$ of the left side
with $b_s$ replaced by $x$, at one, is
$(\ln2)(\theta x-H_2(x))$. It changes sign at $1/b_*$.
Testing on either side and using uniqueness of the
interior root proves the limits.

Let $m_u$ count the chosen words of Section 2 by full
residue $c_{wv}\bmod 3^r$. Reducing to $3^q$ can only
increase the power sum, and the reduced map in (8) is
multiplication by a unit on $c_v$. Hence
$\sum_u m_u^s\le\sum_z N_z^s$.
Also $\sum_u m_u=2^{r h(b')+o(r)}$.

If $b'<b_*$ choose fixed $s>1$ close enough to one that
$q/D>d_s$ eventually. The upper outer range gives
$$
              \sum_z N_z^s=2^{D H_2(q/D)+o(D)}
                           =2^{r h(b')+o(r)}.
$$
Hölder's inequality gives at least $2^{r h(b')-o(r)}$
distinct residues, by raising the total mass to power $s$
and dividing by this power sum before taking the
$1/(s-1)$ power. Section 1 converts these to dates
$j\ge d+D$. Let $b'$ increase to $b$ to prove the lower
bound in (1), including $b=b_*$.

If $b>b_*$ choose $b_*<b'<b$ with $h(b')>h(b)-\epsilon/2$.
For fixed $s>1$ sufficiently near one we have $q/D<b_s$
eventually. The lower outer range gives
$$
           \sum_z N_z^s
              =2^{r(s h(b')-(s-1)\theta)+o(r)}.
$$
Discard residues with $m_u<2^{(g(a)-\epsilon)r}$. Their
total mass is at most $2^{(h(b)-\epsilon)r}$, negligible
relative to the full mass. Hölder now gives at least
$2^{r\theta-o(r)}$ remaining residues. This proves (2).

## 4. A lower bound at every sufficiently late date

Suppose $b>b_*$ and use $b_*<b'<b$, $w,q,d,D$ as above.
Choose a positive odd integer $Y$ with
$2^{d+D}Y\equiv u\bmod3^r$. It is prime to three.
Use [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505 (2)]]
under its rational Subspace Theorem hypothesis to prescribe
the starting class
$$
                   z\equiv2^{-d}c_w\bmod3^\ell .
$$
This is a unit class because $w$ has at least one odd step.
The modulus is an odd multiple of three with logarithm
$o(D)$. Choose $s>0$ so small that $1/b'<(1-s)/\theta$.
Then $q/D$ remains in a compact subinterval of
$(0,\min(1/b_*,(1-s)/\theta))$. Taking the gap cap $D$
gives at least $2^{q(h(b')-\theta)-o(q)}$ strict arrival
words $v$ of duration $D$ from those starts to $Y$.
Here we used $D H_2(q/D)=q h(b')+o(q)$ and absorbed
the modulus into the error.

For a final segment of duration $H_i$ beginning at the
$i$th odd site from the end, the starting value is both
greater than $2^{sH_i}Y$ by strictness and at most
$2^{H_i}Y/3^i$ by (6). Hence $3^i2^{-H_i}<2^{-sH_i}$,
so (9) gives $c_v\ll_s2^D$. The same distance bound from
Section 2 follows. Moreover $3^q z=2^D Y-c_v$, giving
$$
          2^{d+D}Y-c_{wv}=3^q(2^d z-c_w)\equiv0\bmod3^r .
$$
At the actual date $j\ge br$ append $j-d-D$ zeros.
The congruence in Section 1 holds at $n$, regardless of
the parity of $2^{j-d-D}n$. No strictness is needed at
the actual target. Letting $b'$ increase to $b$ proves
the uniform lower bound in (3). The first $O(r)$ dates
are negligible. Combining (1) and (3) at fixed exponents
arbitrarily close to $a_*$ on either side gives the
nearest distance in the statement.

## 5. The transition at one

For $r$ ones the least carry is $3^r-2^r$, from the
first $r$ positions. Suppose the first delayed one leaves
$m$ ones to place including itself. Delaying this entire
group by one is the least possible change. It adds
$$
                  2^{r-m}(3^m-2^m)
                         =2^r((3/2)^m-1).
$$
At radius $1+\Delta$ the allowed increase is $2^r(1+W)$.
Thus $m\le q$ as defined in (5). The first $r-q$ letters
must be ones. The remaining $q$ ones have carry $c'$ and
the full carry and restriction are
$$
        c=3^r-2^{r-q}3^q+2^{r-q}c',
             \qquad c'\le3^q+2^q W.                             \tag{10}
$$
The residues of $c'$ must still be counted modulo $3^r$,
since $2^{r-q}$ is a unit. For bounded $\Delta$ and $j\ge3r$
the duration imposes no further restriction for large $r$.
Indeed the largest occupied position in (6) is at most
$\theta r+\log(1+C)$.

If $W<1/4$ then $q=1$ and $c'=1,2$ are the only choices.
For $\Delta=0$ these give the two stated residues already
for $j\ge r+1$. A center at distance at most one cannot
have $x+1$ also below $P$. At $W=1$ and $r\ge2$, $q=2$
and (10) gives $c'=5,7,10,11$, all distinct modulo $3^r$.

For growing $q$ put $R'=1+(2/3)^q W$. This is at least
$2-2(2/3)^q$ and at most $\max(5/2,1+C)$ by the definition
of $q$, distinguishing $q<r$ from $q=r$ for the upper bound.
The estimate (7) with $q$ ones and maximum position
$\theta q+O_C(1)$ bounds the number of choices by
$2^{q h(\theta)+O_C(\log q)}$.

For a lower bound put $m=\lceil\log_{3/2}(4q)\rceil$ and
$k=q-m$. For large $q$ fix $m$ initial ones in this suffix
and use the rotations of Section 2 on $k$ ones of duration
$D=\lfloor\theta k\rfloor$. Each term of (9) is then at
most $2/3$, since $i(\theta-D/k)\le1$. The last $k$ ones
therefore have carry $c''$ with $c''/3^k\le2k/3$.
Consequently
$$
              c'/3^q=1+(2/3)^m(c''/3^k-1)\le3/2\le R'.
$$
There are at least $\binom{D-1}{k-1}/k$ such carries.
Their binary log is $q h(\theta)+O(\log q)$ by Stirling.
At most $O_C(1)$ lie in each class modulo $3^r$ by (10).
This proves (5), absorbing bounded $q$ in the error.

## 6. Rational displacements

For $v=k-u/3^r$ the reduced denominator is $3^r$.
An even step preserves the denominator and each odd step
removes exactly one factor of three until the value is
integral. Indeed an odd $a/3^m$ with $3\nmid a$ and
$m\ge1$ maps to $(a+3^{m-1})/(2\cdot3^{m-1})$. The
numerator is even, and if $m>1$ it is prime to three.
Before the $r$th odd step the value
cannot vanish, so each intervening run of halvings is
finite.

If the value after the $r$th odd step is $-d\le0$ at
date $t$, then (6) gives
$$
          c+2^t d=u-3^r k\le 2^{br+1},\qquad b=\theta+a.
$$
The last letter is one, so $2^{t-1}\le c$ and $t\le br+2$.
For each such word the possible integers $d$ give at most
$O(1+2^{br-t})$ residues $u$. Summing over $t$ gives at most
$$
       O\!\left(\sum_{r\le t\le br+2}\binom{t-1}{r-1}(1+2^{br-t})\right)
                       \le 2^{r h(b)+O(\log r)}
$$
as an upper bound, since $b\le b_*<2$ and even the weighted
binomial term increases up to the last index for large $r$.
Indeed its successive ratio is $t/(2(t-r+1))$.
This proves the upper bound of (4).

Conversely a carry with $c\equiv u\bmod3^r$ produces a zero
from $v=-c/3^r$, so $k=(u-c)/3^r$. To check the parities,
subtract the projected start $P$ from the integer inverse.
Through the step before the last odd departure the difference
of the two current values is $2^{j-i}n/3^{r-J_i}$ at time
$i$, an even rational. Thus both follow the same word to
the last odd step, which leaves zero since any remaining
steps are halvings. For $a>0$ the carries in (1) have
$|k|\le2^{ar}$. For $a=0$ take instead the carries at
radius two from Section 5. They have $k=0$ or $-1$, and
(5) gives $2^{r h(\theta)+O(\log r)}$ residues. The date
comparison in Section 1 finishes (4).
