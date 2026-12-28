---
name: theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_proof
desc: |
  Bound the number of starts giving each tilted record.
  Count congruences on early differences or against a late
  fixed site. For the joint law retain small prime powers
  together and expand in the sparse remaining prime hits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/_index|L16126]]. Sections 1
to 3 are elementary. Sections 4 and 5 use the assumed
Subspace Theorem through the odd-class comparison of L15409.

## 1. The first descent

Work on one row. Set $m>0$ large in terms of $A$,
$r=\lceil m\ln B\rceil$, then choose $d$ so large that
$K=B^d>1201\cdot2^{2r}$ for all sufficiently large $B$.
Use strict running minima of $2^{t/16}y_{a,t}$, counting
date zero. At any such record of value $z=y_{a,s}>K$,
all earlier sites exceed $2^{(s-i)/16}z$ at dates $i<s$,
so use the ordinary rule. Also $s\le16(B+2)$ because
the initial site is at most $2X+1$. If $J=J_{a,s}$, then
$$
 0\le \ln\frac{2^s z}{3^J(x+a)}
 \le\frac1{3z}\sum_{i\ge1}2^{-i/16}.
$$
Indeed each odd site $y$ adds $\ln(1+1/(3y))$. Thus the
possible $x+a$ for fixed $s,J,z$ lie in
$2^s3^{-J}[z-C_2,z]$ for an absolute $C_2$. Since the
scale factor is $O(X/z)$ for a nonempty class and
$z\le 2X+1$, this gives $O(X/z)$ starts.

Call a record above $K$ bad if any of the blocks of length
$r$ starting at offsets $0,\ldots,r$ has more than
$11r/20$ odd steps. The next $2r$ steps are ordinary since
no step divides the site by more than two. On any $2^{2r}$
consecutive integers the ordinary parity words of length
$2r$ occur once each. Indeed, after fixing the first $j$
parities by the low $j$ bits, changing the start by $2^j$
changes the next site by the odd number $3^{J_j}$.
Thus the next binary digit selects the next parity.
For one block the fair tail is at most $\exp(-r/200)$.
For example, apply exponential Markov with parameter
$1/5$ to the sum of the centered bits using
$\cosh(t/2)\le\exp(t^2/8)$.

In a dyadic shell $[Y,2Y)$ meeting $z>K$ there are at most
$O(Y(r+1)\exp(-r/200))$ bad values, by covering the shell
with full parity intervals and testing the ordinary words.
Multiply by $O(X/Y)$ and sum over $O(B)$ shells and
$O(B^2)$ pairs $s,J$. Choosing $m$ large enough excludes
all bad records on either row outside probability
$O(B^{-A})$.

At a good record above $K$ the site after $r$ steps is at
most $2^{-r}3^{11r/20}z+(3/2)^r$. The slope is less than
$2^{-r/8}$ since $3^{22}<2^{35}$, and the offset follows
by adding the contributions at most
$\frac12\sum_{j<r}(3/2)^j$. Hence the new site is less
than $2^{-r/16}z$. The record score has decreased, so
some new record occurs within $r$ steps. For any date
$t<H_a(K)$, its last record must therefore lie less
than $r$ steps back. In particular every length $r$
block starting at such $t$ has at most $11r/20$ odd
steps. Its entire block uses the ordinary rule.

At each such start the site after the block is at most
$2^{-r/8}$ times the starting site for large $B$, by
the same slope estimate with its strict exponent margin
and $K>1201\cdot2^{2r}$. Taking full blocks from zero
gives $H_a(K)\le8B$, since otherwise after
$\lfloor8B/r\rfloor$ blocks the site is at most
$(2X+1)2^{-B+r/8}<K$. Also
$J_{a,H_a(K)}\le (11/20)8B+r\le 9B/2$.

For every $t\le H_a(K)$ in particular,
$$
 y_{a,t}=\lambda_{a,t}(x+a)+O(B^b),\qquad
 \lambda_{a,t}=2^{-t}3^{J_{a,t}}\le B^b                         \tag{3}
$$
for a fixed $b$ depending on $m$. The full-block offsets
are at most $(3/2)^r$ and their slopes at most $2^{-r/8}$.
Sum the resulting geometric bound and apply one remaining
partial block with slope and offset at most $(3/2)^r$.
All fixed powers of $B$ here are chosen before $M$.

## 2. Reduction to congruences

For every block, iteration gives
$$
 2^l y_{a,u}=3^k y_{a,t}+C+F.
$$
For the ordinary rule the affine fixed point is
$C/(2^l-3^k)$, of reduced denominator $D/\gcd(D,C)$.
It actually follows the given parity word on rationals
of odd denominator, using numerator parity. For any
rotation the corresponding fixed point still has odd
denominator and its parity is the first bit by reduction
of its carry modulo two. The first branch sends the fixed
point to that of the next rotation by cyclic composition
and uniqueness, proving the assertion.

Since $D$ is odd, for any divisor $q$ of $D$ the ordinary
carry is divisible by $q$ exactly when
$$
 y_{a,t}\equiv y_{a,u}-2^{-l}F\pmod q.                            \tag{4}
$$
For the actual carry drop $F$ in this congruence. These
are the two rules in (1) at the actual start.

For $t<H_a(Z^4)$ we have $t<H_a(K)$ for large $B$. First
suppose $u<H_{a'}(K)$. Fixing the rows, dates, and counts
in (3) shows that the difference of sites is
$$
 \alpha x+O(B^b),\qquad
 \alpha=\lambda_{a,t}-\lambda_{a',u}.
$$
Only nonzero differences of magnitude greater than $Z$
need testing for the prescribed modulus. For the blocks
on a single row there are no edits yet, and equality at
$t<u<H_a(K)$ is impossible. Such a repeat would prevent
the first entry, contradicting Section 1. Thus the same
restriction to large nonzero differences suffices for
both carries in this case, at every positive length.

Put $W=|\alpha|X$. For a nonempty test $W\gg Z$,
the difference is $O(W)$, and $W=O(B^b X)$. Any fixed
integer value occurs on a fraction $O(B^b/W)$ of the
original sample, by solving the inequality on $x$ with
the stated error. Counting multiples of $q$ in this range
gives a bound
$$
 O\big(B^b(1/q+1/W)\big)                                        \tag{5}
$$
for the fraction on which the test is needed and the
congruence holds. If any such multiple occurs then
$q\ll W$ because zero is omitted.

If $u\ge H_{a'}(K)$, also fix the entry site and date on
that row. Its site at $u$ is determined, with no size
restriction. In (4), when $a'=a$, the edits and $F$ are
determined too, since all edits are at or after entry and
the exponent of three at each counts only later odd steps.
Now apply (3) to $y_{a,t}$ alone with $W=\lambda_{a,t}X$.
Here $W\gg Z^4$ since $y_{a,t}>Z^4$. Counting all integers
in any prescribed residue class for this early site gives
(5), including exact equality with the late site. For
$q\le ZB^{m_1}$ with any fixed $m_1$ we again have $q\ll W$.

All these estimates are fractions of the whole octave
with given parameter values imposed. There are only
$B^{O(1)}$ tuples, since dates are at most $B^c$, counts
at most their dates, and an entry site is at most $K$.
No enumerations of parity words or of arbitrary late
site values are required.

## 3. Simultaneous divisor bound

Use the single integer
$$
 D_0'=D_*\prod_{1\le l\le B^c}\prod_{0\le k\le l}|2^l-3^k|.
$$
It is odd and $\ln D_0'=O(B^{4c})$ since the product
alone costs $O(B^{3c})$ in the logarithm. Every relevant
divisor divides this integer.

Choose $m_1$ large enough that for primes $p>B^{m_1}$
dividing $D_0'$ the sum of (5) over primes and tuples is
$O(B^{-A})$. This is possible because the number of primes
and tuples and the prefactor in (5) are polynomial, while
$1/W\ll1/Z$ is smaller than every fixed inverse power.
If a tested greatest common divisor still exceeds $Z$,
multiplying its remaining prime factors with repetitions
until passing $Z$ produces a divisor $Z<q\le ZB^{m_1}$.
For these divisors (5) costs $O(B^b/q)$ in both cases.

For $s=\ln\ln B/(2m_1\ln B)$ the sum of $1/q$ over all
such integers supported on primes at most $B^{m_1}$ is
bounded by
$$
 Z^{-s}\prod_{p\le B^{m_1}}(1-p^{s-1})^{-1}
 \le B^{-M/(2m_1)+o(1)}.                                       \tag{6}
$$
Indeed $p^s\le\sqrt{\ln B}$, and for $Y\ge2$
$$
 \sum_{p\le Y}\frac1p
 \le \exp(1)\ln(1+\ln Y).
$$
To see the latter, bound $1/p$ by $\exp(1)p^{-1-1/\ln Y}$,
then use the logarithm of the Euler product at $1+1/\ln Y$
and compare the series with its integral. Thus the logarithm
of the product in (6) is $O(\sqrt{\ln B}\ln\ln B)=o(\ln B)$
since $p^{s-1}\le 2^{-1/2}$ for large $B$. Take $M$ large
enough to absorb the polynomial losses and the required
precision. This proves both simultaneous bounds.

If a block is $r'$ copies of a shorter parity word with
$r'\ge2$, its ordinary carry and its determinant share
the integer factor
$$
 \sum_{i=0}^{r'-1}2^{il/r'}3^{(r'-1-i)k/r'}\ge 2^{l/2}.
$$
Use the affine composition on the repeated word and the
difference of powers for the determinant. This proves
primitivity at the stated lengths even on the edited row.

## 4. Comparing the selected tests

Here use the assumed Subspace Theorem. At
$n=\lfloor B/3\rfloor$ both rows have stayed above $K$
and avoided the edit because $X/2^n>K$. In particular
$E$ is a deterministic reading of the ordinary sites and
counts at $n$. Also $j<n$ for large $B$. The prefix through
$t\le j$ is fixed as an affine branch by $U$, and
$J_{a,u}$ and $F$ are known from $E$ for selected blocks.
Thus all determinant and correction data are fixed given
the record. Since $k\ge1$, every selected $D$ is prime to
six. The prefix has slope $2^{-t}3^{J_{a,t}}$ invertible
modulo $D$, so each divisor condition in (1) gives exactly
one root class.

Fix $\max(\rho,1/4)<\rho'<1$. For odd $q$ with
$\ln q\le B^{\rho'}$, any subset $S$ of classes, and fixed
record values $w,e$, we use
$$
 \Pr(E=e,\ x\bmod q\in S\mid U=w)
 =\frac{|S|}{q}\big(\Pr(E=e\mid U=w)+O_D(B^{-D})\big)            \tag{7}
$$
for every fixed error exponent $D>0$ (here a precision,
not a determinant). Apply
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|L15409, Erasing an odd residue class]]
to $x,x+1$ with a fixed exponent strictly between $\rho'$
and one. This covers $j$ and $\log_2 q$ relative to $n$.
On full intervals of $2^{2n}$ integers the change in the
endpoint law from prescribing a single class conditional
on $U=w$ is $O_D(B^{-D})$. Its relative counting error
is $O(q2^{j-2n})$. Partition the octave into these intervals
and a remainder. Given the prefix, the remainder has mass
$O(2^{2n}/X)$, negligible even multiplied by $q$. Summing
the estimates for the classes gives (7), uniform in the
fixed records. In particular the modulus and classes can
be chosen separately for each $(w,e)$.

For such a pair the common modulus has log size
$O(B^c\ln B)$ by the number and lengths of blocks. In
each test for each prime keep only powers at most $B^m$
for a new large fixed $m$. Changing a result requires a
hit at the first omitted power for some test. Given $U=w$,
the fraction hitting any specified root at any such power
is $O(B^{-m}+2^j/X)$ by direct counting, even dropping
the requirement $E=e$ after fixing the root. For a uniform
residue it is at most $B^{-m}$. There are at most
$O(B^c(\ln B)^2)$ tests of first omitted powers, and only
polynomially many $e$. Choose $m$ large enough to pay
$O(B^{-A})$ in total, averaging the prefixes with their
actual probabilities.

Keep the residue for all remaining powers of primes
$p\le B^{1/4}$ as a single coordinate by the Chinese
remainder theorem. Its modulus has log size
$O_m(B^{1/4}\ln B)$. For each larger retained prime mark
a hit when a root of any participating test is matched
modulo $p$. On a hit keep the residue modulo the largest
retained power there. These data determine every capped
test. For a uniform common residue the prime coordinates
are independent and the sum of the hit probabilities $b_p$
satisfies
$$
 \mu=\sum_p b_p\le L\ln B
         \sum_{B^{1/4}<p\le B^m}1/p=O_{m,L}(\ln B).
$$
Indeed $\sum_{p\le Y}\lfloor Y/p\rfloor\ln p\le Y\ln Y$
by factoring the integers through $Y$, and the floor is
at least $Y/(2p)$. Use $\ln p>(\ln B)/4$ in the indicated
range. Overlapping roots only reduce $b_p$.

For a test function $f$ bounded in absolute value by one,
hold the small coordinate fixed and denote its value with
only the subset $I$ of the present marks retained by $f(I)$.
For the full hit set $H$, inclusion and exclusion gives
$$
 f(H)=\sum_{S\subseteq H}\sum_{I\subseteq S}
       (-1)^{|S|-|I|} f(I).
$$
Keep terms $|S|<r=\lceil C_3\ln B\rceil$ with $C_3$ fixed
large. For each such subset the inner coefficient is
bounded by $2^{|S|}$. It depends only on the small
coordinate and those marked residues. Jointly they cost
log modulus $O_m(B^{1/4}\ln B+r\ln B)$, within (7) even
at size $r$. Sum (7) over residue cells with the prescribed
hits. Their total uniform mass is $\prod_{p\in S}b_p$.
Hence for the retained expansion the comparison error
with $E=e$ imposed and $U=w$ fixed is
$O_D(B^{-D})\prod_p(1+2b_p)\le O_D(B^{-D})\exp(2\mu)$.

If $h=|H|\ge r$ the absolute truncation error is at most
$2\cdot3^r\binom hr$ since
$\binom hj\le\binom hr\binom rj$ for $j\le r$. For $h<r$
there is no error. In both experiments the expectation
of $\binom hr$ with the record condition retained is at
most $2\mu^r/r!$, by (7) at size $r$ and the uniform
product rule. Since $r!\ge(r/\exp(1))^r$, take $C_3$
large and then $D$ large to beat any prescribed fixed
inverse power, including the cost of summing over $e$.
Averaging over $w$ proves the total variation estimate.
The model uses the same residue for all tests throughout.

## 5. Two full words

By Section 1, except at cost $O(B^{-A})$, both entries
are recorded with counts at most $9B/2<N-3$. The two
full words in (2) can therefore be selected from $E$ on
these records. Their lengths are at most $B+2N+2$. Indeed
$2^t y_{a,t}$ stays fixed on even steps and increases by
a factor at most four on odd ones, also for the edit.
At the first time with count $N$ use $y_{a,t}\ge1$.
Thus both dates are below $B^c$ for large $B$ and the
two determinants $D_0,D_1$ have $\ln(D_0D_1)=O(B)$.

Apply Section 4 with $j=0$ and fixed $\rho=1/2$, $L=1$,
selecting nothing on the discarded records. In the model
the probability that both tests give one is
$$
 \prod_{p\mid D_0D_1}(1-r_p/p),
$$
where $r_p$ counts distinct roots at $p$ among participating
tests. Since $p\ge5$ and $r_p\le2$, the negative logarithm
is $O(\sum_{p\mid D_0D_1}1/p)$. Primes above $B^3$ cost
$O(B^{-2})$ and those below cost $O(\ln\ln B)$ by Section 3.
This gives the required inverse power of $\ln B$ uniformly.
Keep $S$ when averaging over $E$ and subtract the two
absolute errors to get (2).

For example let $L_{a,i}$ be the floor of the binary
logarithm of $2^t y_{a,t}$ when $J_{a,t}=i$. The choice
of such $t$ does not matter by constancy on even steps.
Write $V_i$ for the increment from $i$ to $i+1$ of
$L_{1,i}-L_{0,i}$. On the retained records $E$ determines
the sign of $V_{N-3}V_{N-1}$ by evolving from each
recorded site at the next odd departures. Thus if a given
sign occurs with probability at least a fixed multiple of
$B^{-1/2}$, (2)
with $A=2$ still leaves an inverse power of $\ln B$ of
those pairs with both tests equal to one. This supplies
no estimate on the sign probability itself.
