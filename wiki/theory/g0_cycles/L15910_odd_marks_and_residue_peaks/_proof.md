---
name: theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_proof
desc: |
  A signed Laurent integral separates the logarithms. Estimate the
  full count by a binomial coefficient and test divisibility by
  rotating the cut through odd sites.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_proof

***

We prove the [statement](_index.md) directly. All finite comparisons
below have exact loops in the [program](evidence/main.py).

## 1. Clearing denominators

We first derive the bound $L(n)=\operatorname{lcm}(1,\ldots,n)<3^n$.
Set $s_1=2$, $s_{i+1}=1+\prod_{j=1}^i s_j$. Thus
$s_{i+1}-1=s_i(s_i-1)$ and
$\sum_{i=1}^j 1/s_i=1-1/(s_{j+1}-1)$ by induction.
For $s_j\le n<s_{j+1}$ put $B=s_{j+1}-1$ and
$r=n-\sum_{i\le j}\lfloor n/s_i\rfloor$. Then
$r=n/B+\sum_{i\le j}\{n/s_i\}$ is a positive integer below $j+1$.

For every prime power $p^a\le n$ put $u=\lfloor n/p^a\rfloor$.
Its contribution to the factorial valuation of
$V=n!/\prod_{i\le j}\lfloor n/s_i\rfloor!$ is
$u-\sum_{i\le j}\lfloor u/s_i\rfloor\ge u/B>0$.
Counting the powers proves $L(n)\mid V$. Take the term of
$(\sum_{i\le j}1/s_i+1/B)^n=1$ with exponents
$\lfloor n/s_i\rfloor$ and $r$. Its coefficient is $V/r!$.
Since $B<n^2$,
$$
 L(n)\le V\le r!B^r\prod_{i\le j}s_i^{n/s_i}
 < j^j n^{2j}(74/25)^n.
$$
Indeed from $s_6=3263443$ onward each $\ln s_i/s_i$ drops
by a factor greater than two, since $s_i(s_i-1)<s_{i+1}<s_i^2$.
The sum through index five plus twice the sixth term is below
$\ln(74/25)$.

Check $L(n)<3^n$ directly through 8000. With $c=13/1000$
we have $\ln(75/74)>c$. For $8000\le n<s_6$ the overhead
$j\ln j+2j\ln n$ is at most $5\ln5+10\ln n$, below $cn$
at 8000 and of derivative less than $c$ thereafter.
For $n\ge s_6$, squaring from $s_4-1=42$ gives
$s_j-1\ge 2^{2^{j-2}}$, so $j<\log_2 n<2\ln n$.
The overhead is below $6(\ln n)^2$, which at $s_6$ is
below $cn$ with derivative below $c$ and decreasing thereafter.

## 2. Two logarithms

Write $\Lambda=a\ln2-h\ln3\ne0$ by unique factorization,
with $1\le h\le a\le2h$. For
$M=19800000$ and $\rho=3^{12}/M$, use
$$
 f(t)=\frac{(t-2)^6(t-3)^9(t-4)^6(5t-12)^2}{t^{11}}
 =(t-7+12/t)^6(t^2-7t+16-12/t)^3(5-12/t)^2 .
$$
On $[2,4]$ we have $M|f(t)|<1$. For $b=4000$ and
$2b\le j<4b$, multiply the maximum absolute endpoint value
of each numerator factor on $[j/b,(j+1)/b]$, with multiplicity,
then divide by $(j/b)^{11}$ and multiply by $M$.
The largest upper bound occurs at $j=8807$ and is below $9978/10000$.

Take $m$ the first positive odd integer with $6h\rho^m\le1/2$.
Let $\epsilon=0$ for $\Lambda<0$, and $1$ otherwise.
Put $g=t^\epsilon f^m$, $c_0=[t^0]g$, and
$$
 I=(a-2h)\int_2^3 g(t)\frac{dt}{t}
   +(a-h)\int_3^4 g(t)\frac{dt}{t}.
$$
The constant contributes $c_0\Lambda$. Each other monomial is
an integer multiple of $t^i$ or $(12/t)^i$, $1\le i\le12m+1$,
by the factorization. Their integrals have denominators dividing
$i$ since each endpoint divides 12. Hence
$L(12m+1)(I-c_0\Lambda)$ is integral.

The signs of $g$ away from its zeros are negative then positive,
and the weights have those weak signs without vanishing together.
Thus $I>0$. In the numerator raised to power $m$, the coefficient
of degree $u$ has sign $(-1)^{23m-u}$ since all roots are positive.
Taking $u=11m-\epsilon$ gives $c_0\Lambda<0$. Consequently the
integer is at least one. The absolute weights sum to $h$ and
both interval logarithms are below $1/2$, so
$L(12m+1)I<6h\rho^m\le1/2$.

At $z=14/5$ put $F=|f(-z)|$. Summing absolute coefficients
at $z$ bounds $|c_0|<zF^m$. Direct rational comparison gives
$(3^{12}F)^2<\rho^{-25}$. Minimality of $m$ yields
$\rho^{-m}<12\rho^{-2}h$ by testing $m-2$ if $m\ge3$,
and directly if $m=1$. Thus
$$
 |\Lambda|>\frac{1}{6z(3^{12}F)^m}
 >\frac{1}{17(12\rho^{-2}h)^{25/2}}. \tag{1}
$$

## 3. The ratio over the entire envelope

Use $x_{2j}=5+6j$, $x_{2j+1}=7+6j$. Each multiplier
$3+1/x_i$ is at most $16/5<2^{17/10}$. Thus
$\alpha<S/k<17/10$. Pairing consecutive terms, counting
an incomplete pair in full, gives for $\delta=S-k\alpha$
$$
 0<\delta\ln2\le\sum_{i<k}\ln(1+1/(3x_i))
 <\frac{2}{15}+\frac19\ln(1+3k/5). \tag{2}
$$
Indeed the pair at $j$ contributes less than $2/(3(5+6j))$.
Keep the first and integrate the decreasing bound from zero to
$k/2$ for the others. These estimates use only the envelope.
Conversely the product of the correction factors tends to
infinity by harmonic divergence, so every large $k$ has an
eligible $S=\lceil k\alpha\rceil$.

Let $C=12\rho^{-2}$. By (1),
$D>3^k\delta\ln2>3^k/(17(Ck)^{25/2})$.
In particular a residue class modulo $Q$ of unrestricted
integer numerators reaches $D/\gcd(Q,D)$ residues modulo $D$
by the additive order of $Q$, proving the stated index estimate.

For $k\ge3$, (2) and $(271/100)^2<8$ give
$(271/100)^\delta<e^{1/5}k^{1/6}<(5/4)k^{1/6}$.
Keep the term of degree $k$ in $(1+t)^S$ at $t=171/100$.
Using $A=(k/S)\binom Sk$, $(271/100)^\alpha/(513/100)<947/1000$,
and $85/(4\alpha)<14$ gives
$$
 \frac{A}{kD}
 <14 C^{25/2} k^{35/3}(947/1000)^k. \tag{3}
$$
This decreases from 250 since $35/750<\ln(1000/947)$.
At 4100 its sixth power is strictly below $(6/13)^6$.
For each $2\le k\le4100$ the program multiplies the factors
$(3x_i+1)/x_i$, starts $S$ at the bit length of $3^k$,
and increments until $2^S$ exceeds that product.
Of the 4723 pairs, $(5,8)$ gives $A=35,D=13$ and every
other pair satisfies $13A<6kD$ by integer comparison.
At $(5,8)$ coprimality precludes repetitions, and deleting the
five single runs leaves 30. This proves both maxima.

## 4. Counts and logarithmic losses

For $H(u)=u\log_2 u-(u-1)\log_2(u-1)$, write
$\gamma=H(\alpha)$ and $b=H'(\alpha)=\log_2(\alpha/(\alpha-1))$.
The program encloses $\alpha$ between $15849625007/10^{10}$
and $15849625008/10^{10}$. Monotonicity of $H$ gives
$1505643/10^6<\gamma<1505644/10^6$, whence
$\alpha-\gamma>793/10000$, $20\gamma<19\alpha$, and
the same slope interval gives $1<b<3/2$.

Summing the trapezoid rule for $\ln x$ on unit intervals
gives $\ln(n!)=(n+1/2)\ln n-n+O(1)$ since the errors
are bounded by a constant times the summable $j^{-2}$
on $[j,j+1]$. Apply this to $A$ and use bounded $H''$
on $[\alpha,17/10]$ and (2) to obtain
$$
 \log_2 A=kH(S/k)-\tfrac12\log_2 k+O(1)
 =\gamma k+b\delta-\tfrac12\log_2 k+O(1).
$$
A repeated word consists of $d\ge2$ copies with $d\mid\gcd(k,S)$.
For each $d$ there are at most $2^{S/d}$ choices by binary
encoding, putting ones at the partial sums before each gap.
The $k$ single runs and at most $k2^{S/2}$ repeats are
exponentially negligible since $\gamma>17/20$.
This gives the same expansion for the retained count $P$.

For $\delta\le1$, use the lower bound on $D$ from Section 3.
For $\delta>1$, $\log_2 D>S-1$ and
$(b-1)\delta\le(\log_2 k)/18+O(1)$ by (2).
Subtracting $\log_2 A$ now gives the two claimed lower bounds.
Since $\log_2 D<S$, the leading linear coefficient is exact.

## 5. Odd marks and the zero class

Write $N_i$ for the numerator from the cut at odd site $i$.
Direct reindexing gives $2^{a_i}N_{i+1}=3N_i+D$.
All numerators are odd, and $D$ is coprime to six. Hence
$\gcd(N_i,|D|)$ is constant, and when $D>0$ a zero at one
cut gives a positive integer cycle $N_i/D$ with precisely
the specified valuations. Primitivity forces distinct odd
states, since a repeated state would repeat the gap itinerary.
Conversely unrolling a least lap gives $Dx_i'=N_i$ for its
odd states $x_i'$, so a shorter period of the gaps would
repeat a state. A nontrivial lap has no one, and its odd
states avoid multiples of three by the incoming equation.
Multiplying the step ratios and sorting these states thus
bounds $2^S$ above by the product in the envelope, and below
strictly by $3^k$. The only positive integral one-site return
satisfies $(2^S-3)x=1$, giving $S=2,x=1$.

A single run has a rotation with first $k-1$ gaps one.
There $N=3^k-2^k$, so $D\mid N$ implies
$D\mid 2^{S-k}-1$ by adding $D$ and canceling $2^k$.
But $D>2^{S-k}-1$ for $k\ge2$ in the envelope.
For $2\le k\le282$ check the least $S$ with $D>0$,
since $D-2^{S-k}$ increases with $S$. For $k\ge282$
failure would imply
$$
 \ln(2^S/3^k)<\ln(1+1/(2^k-1))<1/(2^k-1).
$$
This contradicts (1), since $(2^{282}-1)^2>17^2(282C)^{25}$
and $(283/282)^{25}<4$.

Every remaining integral lap therefore contributes precisely
$k$ distinct marked words to the zero bin. All $S$ binary
cuts of its necklace would qualify, but only $k$ start
at ones. This argument gives no such ratio between counts
in individual nonzero classes. Reduction to a divisor
merges bins, proving the equivalence for the two peak tests.

To check the finite table, fix a one at position zero.
Append each further one at a strictly larger position $i<S$,
replacing the running numerator $n$ by $3n+2^i$.
Count cyclic transitions from one to zero, including the
wrap. Check that no shift $S/d$ fixes the bits for
$d>1$ dividing $\gcd(k,S)$. This tests primitivity because
a period repeats both the length and the weight, and a
rotation preserving the bits sends ones to ones. Count each
survivor once at its residue. The [evidence](evidence/_index.md)
also tests examples at proper divisors. For the equation
$2^{a_i}y_{i+1}=3y_i+c$ with odd $c$ and $cD>0$, the
positive values $cN_i/D$ have denominators dividing $Q$
exactly when $N_i$ vanishes modulo $|D|/\gcd(|D|,|c|Q)$.
This gives the comparison moduli, without imposing an
exact reduced denominator.

## 6. Moment tests

Each integer count $z\ge0$ satisfies $z^r\ge z$ for $r\ge1$.
Consequently using $\sum z^r<k^r$ requires $r>\log_k P$
when $P>0$, which grows as $\gamma k/\log_2 k+O(1)$.
Character orthogonality, subtracting the constant frequency,
gives
$$
 \frac1M\sum_{t=1}^{M-1}|F_M(t)|^2
 =\sum_j Z_M(j)^2-P^2/M\ge P(1-P/M).
$$
Divide this lower bound by any positive cap on the nonconstant
magnitudes to lower bound the normalized sum of magnitudes.
At $M=D$ the count estimates give $P/M\to0$. At $M=P+1$
the displayed lower bound alone is less than one.
In contrast, in an independent uniform allocation of the
$P$ words to $D$ classes the probability of a class of
size at least 20 is at most $\binom P{20}D^{-19}$,
tending to zero since $20\gamma<19\alpha$. This uses
independence and gives no bound for the actual residues.

Outside the envelope let $k\ge3$ be odd and $S=k+2$.
The retained words have gaps two at $i<j$ and ones
elsewhere. They are primitive by coprimality. Summing
the three geometric segments gives
$$
 N+D=2^{i+1}3^{k-i-1}+2^{j+2}3^{k-j-1}.
$$
The valuation at two recovers $i+1$, and after subtraction
it recovers $j+2$. The range from $(k-2,k-1)$ to $(0,1)$
has span $14\cdot3^{k-2}-7\cdot2^{k-1}<2|D|$ for
$k\ge7$ since $(3/2)^7>81/8$. Different odd numerators
cannot then agree modulo the odd $|D|$. Direct enumeration
covers $k=3,5$. Thus here the second raw moment is
$\binom k2<k^2$.
