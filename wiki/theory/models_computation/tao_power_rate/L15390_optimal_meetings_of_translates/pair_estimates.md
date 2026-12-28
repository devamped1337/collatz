---
name: theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates
desc: |
  Control the signs of parity agreement on blocks of two
  translates, and bound the chance of a specified block
  for a random translate. Count adjacent mergers at 47
  steps and restricted mergers at 126 steps.
tags: []
sources: []
created: 2026-12-26T11:03:00Z
updated: 2026-12-26T11:03:00Z
---

# theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates

***

The [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof|comparison of count ranges]]
uses the time spent at small gaps, cancellation on blocks starting
at a large gap, and a bound on word probabilities for a random
shift. The final section gives the finite counts for adjacent starts.

## 1. Fair parities and the intercept

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$. Write
$J_t(u)$ for the number of odd sites among $T^i u$, $0\le i<t$.
Use independent fair bits of $x$, lowest first. Through date
$t$ it suffices to take any lift of $x$ modulo $2^t$ making
the starts positive. For a start $u=x+h$ with fixed integer
$h$, write $j=J_t(u)$ and
$$
 T^t u=2^{-t}3^j u+U_t(u),\qquad U_0=0.
$$
If $e$ is the parity at date $t$, then
$U_{t+1}=(3^e U_t+e)/2$. By induction adding $2^t z$ to $x$
preserves the parities at dates below $t$ and adds $3^j z$
to this site. Thus each prefix of $t$ bits has one extension
for each $e$. The parity words of length $t$ are in bijection
with the residues, and the site has fresh fair low bits
conditionally on the prefix. In particular $\mathbb E U_t=t/4$
by the recursion.

If the odd departures occur at $0\le i_1<\cdots<i_j<t$, then
$$
 2^t U_t=\sum_{a=1}^j 3^{j-a}2^{i_a}.
$$
This integer determines the word at fixed $j$. Its valuation
at two gives $i_1$ when $j>0$. Subtract that summand and
repeat. When $j=0$ all parities are even.

For starts $x,x+d$ with $d\in\mathbb Z$ define
$D_t=J_t(x+d)-J_t(x)$. Two prescribed translates reduce to this
case by translating the uniform input. Order the current sites by
count, writing $Z$ for the lower and $Y$ for the upper, with a
fixed choice at ties. Put
$$
 g=|D_t|,\qquad B=Y-3^g Z .
$$
The lifting rule shows that the integer $B$ is determined by
the prefix. In particular coalescence in site and count is the
event $(g,B)=(0,0)$, which persists. With $e,f$ the parities
of $Z,Y$, respectively, $f\equiv e+B\bmod 2$. Set
$$
 c_t=(2e-1)(2f-1)=(-1)^B .
$$
This is known before the next bit. For $c_t=1$ the gap holds.
For $c_t=-1$ the signed difference $D_t$ moves by a conditionally
fair sign, since either parity for $Z$ is equally likely. The sign
of the change uses the original order of the starts. Let $Q_n$
count moves at dates $0\le t<n$.

We use the bound $2\exp(-z^2/(2b))$ for the probability
that a sum of $b$ independent fair signs has absolute value
at least $z>0$. Indeed $\cosh u\le\exp(u^2/2)$ by the series.
Apply the exponential moment bound with $u=z/b$ to both signs
of the sum.

## 2. Visits and moves

For each integer $i$ let $M_i(n)$ count moves from $D_t=i$ before $n$.
The conditional mean gain in $|D_t-i|$ is one on a move
from $i$ and zero otherwise. Squaring the signed gap gives
conditional mean gain one on every move. Hence
$$
 \begin{aligned}
 \mathbb E D_n^2 &=\mathbb E Q_n\le n,\\
 \mathbb E M_i(n)&=\mathbb E|D_n-i|-|i|
         \le\mathbb E|D_n|\le\sqrt n.
 \end{aligned}                                                   \tag{1}
$$
In particular there are $O(\sqrt n)$ moves from zero in
expectation, even if a large proportion of dates are ties.

We also bound the time spent at small nonzero levels. Upon
entry to a level $i\ne0$, at least $j$ holds in succession
require equal next words of length $j$. This is equivalent to
$$
 (3^{|i|}-1)Z+B\equiv0\bmod 2^j.
$$
Write $v_2$ for the exponent of two. For odd $k$ we have
$3^k\equiv3\bmod8$. Squaring once gives
$v_2(3^{2k}-1)=3$, and each further squaring adds one. Thus
$v_2(3^{|i|}-1)\le2+v_2(|i|)$. Given the entering prefix, the
chance of the holds is at most
$\min(1,2^{2+v_2(|i|)-j})$. This uses fresh bits at entry,
which follows by summing over the possible entering prefixes.
Summing from $j=0$ bounds the expected duration through the
next move by $4+v_2(|i|)$. There are at most $1+M_i(n)$
entries before $n$. Applying the duration bound at each
entry, then using (1) and $\sum_{i=1}^k v_2(i)\le k$ by
counting multiples, gives
$$
 \mathbb E\,\#\{t<n:0<|D_t|\le2n^{3/10}\}=O(n^{4/5}).
                                                                    \tag{2}
$$

## 3. Blocks starting at a large gap

As $n\to\infty$, put $b=\lceil n^{1/4}\rceil$.
With probability $1-o(1)$, simultaneously
at all integer starts $l$ with $n^{7/10}\le l\le n-b$ and
$|D_l|>n^{3/10}$,
$$
 \left|\sum_{l\le t<l+b} c_t\right|\le b n^{-1/20}.                \tag{3}
$$
The error is uniform in the prescribed integer $d$, with no
size restriction.

First require each count at $l$ to differ from $l/2$ by at
most $n^{3/5}/2$, and both corrections $U_l$ to be at most
$n^{10}$. Over all dates considered the probability of a violation
is at most $4n\exp(-n^{1/5}/2)+O(n^{-8})$ by the fair-sign
bound and Markov's inequality using $\mathbb E U_l=l/4$.
In particular $g=|D_l|\le n^{3/5}$.

For each $l$ use the restrictions only at this date. Fix
the count of each translate, with $g>n^{3/10}$. Write
$j_+,j_-$ for the larger and smaller counts, $h_+,h_-$ for
the corresponding shifts, and $U_+,U_-$ for their corrections.
Then
$$
 B/3^g=2^{-l}3^{j_-}(h_+-h_-)+U_+/3^g-U_- .
$$
The first term is fixed. Hence $\lfloor B/3^g\rfloor$
has only $O(n^{10})$ choices. This count is uniform in the displacement.

For a fixed integer $B$ the joint probability of the specified
counts, the restrictions at $l$, and this intercept is at most
$$
 2^{-l}+n^{10}3^{-g}.                                             \tag{4}
$$
Indeed $2^l U_+\equiv2^l B\bmod 3^g$, since $j_+\ge g$.
This leaves at most $1+2^l n^{10}3^{-g}$ possible numerators.
Each determines one upper word at most, and each word has
unconditional probability $2^{-l}$. There is no division by
the probability of the counts or of the restrictions.

Given the prefix, the probability of violating (3) is a
function of $g,B$, obtained by taking $Z$ uniform modulo $2^b$
and $Y=3^g Z+B$. Average this function over $3^g$ consecutive
integers $B$ with one fixed quotient. Their residue law modulo
$2^b$ is within $2^b/3^g$ of uniform in total variation, by
counting how many times each residue occurs. For uniform
residues independent of $Z$ the two sites, hence their two
words, are independent uniform. Thus the average is at most
$$
 2\exp(-b n^{-1/10}/2)+2^b 3^{-g}.
$$
Multiply by $3^g$ and the bound (4). Since $g\le n^{3/5}$ and
$l\ge n^{7/10}$, the multiplier $3^g2^{-l}+n^{10}$ is at most
$1+n^{10}$ for large $n$. Both errors
are smaller than any inverse power of $n$, since $b\ge n^{1/4}$ and
$g>n^{3/10}$. Summing over the polynomially many quotients,
counts, and dates proves (3).

## 4. A prescribed word for a random shift

For integers $r\ge1$ put $\theta=\log_2 3$,
$\gamma=1-\theta/2$ and $q=r/\gamma$.
Fix $0<\delta<1$ and write $T_*=\lfloor(1-\delta)q\rfloor$.
Take a block starting at $t\le T_*$ of length $b\le\delta r/4$.
Here $0\le t$ and $b\ge1$ are integers. Fix the bits of $x$
through the end of the block, using a positive representative.
Take $h$ uniform among integers in $[0,2^r)$.
For the start $x+h$ restrict the past by
$$
 |J_t(x+h)-t/2|\le\alpha r,\qquad U_t(x+h)\le 2^{\alpha r}.   \tag{5}
$$
For all sufficiently small fixed $\alpha>0$ depending on $\delta$,
the probability over $h$ of (5) **and** any specified next word
of length $b$ is at most
$$
 C(r+1)2^{3\alpha r-b}.                                          \tag{6}
$$

To see this, fix $j=J_t(x+h)$ and put $F=2^{r-t}3^j$ and
$E=2^{\alpha r}$. Then
$$
 \log_2 F\ge(\delta-\theta\alpha)r,\qquad
 3^j2^{-t}\le2^{\theta\alpha r}.
$$
Choose $\alpha$ so that $\delta-\theta\alpha\ge
\max(\alpha,\delta/4)$. Thus $F\ge\max(E,2^b)$.
By the formula for $T^t(x+h)$ in Section 1, the current
integer site lies in an interval of length $F+E$. Its next
word specifies a residue modulo $2^b$, so at most
$1+(F+E)2^{-b}$ integers fit. Each site $y$ prescribes
$2^t U_t\equiv 2^t y\bmod 3^j$, allowing at most
$1+2^t E/3^j$ past words. The past word and $y$ determine
$x+h$. Dividing the product of these two bounds by $2^r$
gives at most
$$
 3\cdot2^{-b}(3^j2^{-t}+E)\le 6\cdot 2^{3\alpha r-b}.
$$
Sum over the $O(r+1)$ counts. This proves (6) even at $t=0$.

Now take $x$ fair and independent of the shift. For each
fixed $h$ the probability that (5) fails is exponentially small in
$r$. Use the fair-sign bound at $t=O(r)$ and $\mathbb E U_t=t/4$.

Suppose $b\ge c_0 r$ for fixed $c_0>0$. Compare the block word of
$x+h$ with that of $x$, or with that of $x+h'$ for an
independent uniform shift $h'$. Use $c_i$ for the product of
the two parity signs at date $i$ in this pair. For each fixed
$\rho>0$ the joint probability of
$$
 \left|\sum_{t\le i<t+b}c_i\right|>\rho b                        \tag{7}
$$
is exponentially small in $r$, with $\alpha$ chosen sufficiently
small after $\delta,c_0,\rho$. Indeed, with one uniform word
and a fixed other word, or two independent uniform words, this
costs at most $2\exp(-\rho^2 b/2)$. Given $x$, the restricted
word probabilities (6) multiply for independent shifts. The
cost relative to uniform words is at most
$C^2(r+1)^2 2^{6\alpha r}$ on the restrictions, increasing
$C$ to at least one. Choose $6\alpha\ln2<c_0\rho^2/2$ and
add back the omitted mass. This argument does not condition
on the event (5).

## 5. Finite counts for adjacent inputs

Use $d=1$ and count positive representatives once per residue
modulo $2^t$ at each date $t$. We ask for equality of both site
and count by the deadline.

The state at date zero is $(g,B)=(0,1)$. A residue prefix
with current state $(g,B)$ has two children, one per parity
$e$ of $Z$. Compute $f$ as in Section 1 and put $h=g+f-e$.
If $h\ge0$, the child before choosing an order at a tie is
$$
 \left(h,\frac{3^f B+f-3^h e}{2}\right).
$$
This follows by subtracting $3^h T(Z)$ from $T(Y)$. If $h<0$
then $g=0$, $e=1$, and $f=0$. The new order is reversed, so
subtract $3T(Y)$ from $T(Z)$ to obtain $(1,(1-3B)/2)$.
At a tie take the absolute value of the new intercept by
interchanging the two sites if needed. This preserves the test
and still leaves one extension per lower parity. At a positive
gap keep the sign.

Thus prefixes with equal states have identical child counts.
One may evaluate the children by using $Z=0,-1$ for the two
parities. These are algebraic representatives fixed by $T$.
The formulas just proved are independent of the representative.
Every prefix itself admits positive lifts.

Pool multiplicities by state. On reaching $(0,0)$ add the
multiplicity to a separate total of merged prefixes. At each
new date double the previous merged total before adding fresh
mergers. For deadline 47 discard at date $t$ only if $g>47-t$,
since $g$ falls by at most one per step. No merger by the
deadline is lost. For deadline 126 instead discard on first
exit from $g\le9$, $|B|\le16\cdot3^g$. This counts exactly
the restricted set. Discarded prefixes also have twice as many
extensions on each subsequent row. Together with the merged
and retained prefixes they total $2^t$.

The [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/_index|full finite replay]]
implements this recursion. For the first computation the
cumulative totals at dates 46 and 47 are
$32495066257855$ and $65211163757147$. Subtracting twice
the former from the latter gives $221031241437$ first mergers
at date 47. For the second, the final merged total is
$$
 N=43102153277468366528971476013092262898.
$$
Direct integer comparison gives $50000N>25333\cdot2^{126}$.
Paths that exit the restricted region could still merge by
date 126. No part of the asymptotic proof uses this enumeration.

For the arithmetic bounds, in the first computation a
retained parent has $g\le\min(t,47-t)\le23$, and in the
second it has $g\le9$. Hence a child needs powers of three
only through exponent 24. With signed 64-bit stored intercepts
and the representatives above, $|Y|\le2^{63}+3^{23}$ and
$|T(Y)|\le(3|Y|+1)/2$. Forming the new intercept in signed
128-bit arithmetic is safe, and storage requires a checked
conversion. Nonnegative multiplicities and their partial
sums never exceed $2^{126}$, within unsigned 128-bit range.
The table compares both coordinates of a state for equality.
