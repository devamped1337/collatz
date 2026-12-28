---
name: theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_proof
desc: |
  Select a short prefix by reflecting its Bernoulli cost below
  half density and by a centered count above half. Superpose
  coprime periods, sieve one free block, and exclude shorter
  returns by reducing exponents near the largest block period.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_proof

***

We prove [[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_index|L16090]]
by counting possible prefixes and constructing words whose reduced
denominators divide one prescribed integer. We derive the sieve
estimates used to force equality. Write $\log=\log_2$ and
$\theta=\log 3$.

## 1. Parities and marks

For a word $u$ write $|u|$ for length and $k_u$ for weight.
Composition of the indicated branches gives
$$
 T^{|u|}(x)=\frac{3^{k_u}x+N(u)}{2^{|u|}},\qquad
 N(uv)=3^{k_v}N(u)+2^{|u|}N(v)
$$
when the indicated bits occur. For the formal composition on a
whole word $w$ the unique fixed point is $N(w)/D$. Since $D$ is
odd, its first parity agrees with the first bit. One step gives
the fixed point for the rotation, proving every parity in turn.
All rotated numerators are positive since $k>0$. The sign is that
of $D$, and the denominator is constant since it cannot increase
on the orbit. In particular $G$ is invariant under rotation.
At fixed length and weight $N$ determines the word by parity,
subtracting the first contribution, and halving recursively.

A proper repetition has the same fixed point as its shorter base,
by uniqueness. A shorter return repeats the itinerary. Thus the
least word period equals the least orbit period, and each cycle
represented in a row gives at most $n$ marked words in it.

For $p=k/n$ let $M=\binom nk$. Then
$$
 2^{nh(p)}/\sqrt n\ll M\le 2^{nh(p)}.
 \tag{2}
$$
Indeed $k$ is a mode of the binomial law of parameter $p$ and
has probability $M2^{-nh(p)}$. By the variance bound $n/4$,
at least $3/4$ of the mass is within $\sqrt n$ of $k$.
At least $M/4$ words are primitive. To see this set
$m_0=\min(k,n-k)$. For each repetition count $j\ge2$ dividing
both $n,k$, the possible bases number at most $M^{1/j}$ since
$j$ independent choices concatenate to words of the same row.
There are at most $m_0-1$ such counts, and
$M\ge\binom{2m_0}{m_0}\ge 2^{m_0}$. Thus the discarded fraction
is at most $(m_0-1)2^{-m_0/2}\le3/4$, by checking through four
and taking successive ratios thereafter.

## 2. A common bound through half density

Fix $0<a\le1/2$ and an odd positive integer $B$. On each positive
cycle of density at most $a$ with $q\mid B$, extend the bits
periodically to all integer indices. Put $t=\lceil\log B\rceil+2$.
We will choose a site $x_i$ with $0<x_i<4$ at which the next
$t$ bits have few possibilities. This distinguishes the cycles.
Indeed if two such sites share the bits, Section 1 gives
$2^t\mid B(x_i-x'_{i'})$ by subtraction, since the common power
of three is odd and the endpoints also have denominators dividing
$B$. The absolute difference after scaling is less than
$4B\le2^t$. Equal sites belong to the same cycle.

For $a<1/2$ give the bit $w_i$ its cost $c_i$, adding costs
over words, and form the reflected sum $E_i$ by
$$
 c_i=-w_i\log a-(1-w_i)\log(1-a),\qquad
 E_i=\max_{j\ge0}\sum_{\ell=i-j}^{i-1}(c_\ell-1).
$$
The mean cost is at most $h(a)<1$ because cost increases with
odd density. Thus the maximum exists on a single lap, and
$$
 E_{i+1}=\max(0,E_i+c_i-1),\qquad
 f_i=c_i+E_i-E_{i+1}=\min(1,c_i+E_i).
$$
Some $E_i=0$ since otherwise the recurrence would accumulate
strictly negative drift over a lap. The mean of $f_i$ equals the
mean cost.

By averaging there is a window of $t$ bits with $f$-sum at most
$th(a)$. If it starts at positive $E$, move its start to the
next zero, keeping its length fixed. At each unit shift except
possibly the last, the dropped bit ends at positive $E$ and
costs one in $f$. The last costs at least zero and each added
bit costs at most one. Thus at the resulting start $i$,
$$
 E_i=0,\qquad \sum_{\ell=i}^{i+t-1} f_\ell\le th(a)+1 .
$$
This works also for windows longer than a lap.

Every past word ending just before $i$ has cost at most its
length, hence density at most $1/2$, since the cost per bit
at half is $-\tfrac12\log(a(1-a))>1$. For $a=1/2$ obtain this
same past bound by starting at a minimum of the cumulative sums
of bits minus the cycle's own density. In either case a term
added $j+1$ steps ago contributes at most
$2^{-1}(\sqrt3/2)^j$ to $x_i$. The initial term from $j$ steps
back tends to zero by periodicity and the same geometric decay.
Consequently
$$
 0<x_i\le\frac12\sum_{j\ge0}(\sqrt3/2)^j=2+\sqrt3<4 .
$$

For $a<1/2$ take the last zero $i+j$ of $E$ among the $t+1$
boundaries of the chosen window. The first $j$ values of $f$
sum to their ordinary cost by telescoping. Each remaining
value is one. Thus the window has some prefix $u$ with
$$
 c(u)+t-|u|\le th(a)+1 .                                    \tag{3}
$$
For $a=1/2$ each bit costs one and the empty prefix suffices.
To count windows take the
**first** prefix satisfying (3). These prefixes form a prefix-free
set because the test uses only that prefix and the common $a,t$.
Each admits at most
$2^{t-|u|}\le2^{th(a)+1}2^{-c(u)}$ completions. The factors
$2^{-c(u)}$ are probabilities of disjoint prefix events under
independent Bernoulli bits of mean $a$. Hence at most
$2^{th(a)+1}\le2^{1+3h(a)}B^{h(a)}$ cycles occur.

For $p\le1/2$ apply this to $a=p$, $B=|D|/d$, since $d\mid G$
is equivalent to $q\mid B$. Here $D>0$, $B\le2^n/d$, and
$H(p)=h(p)$. Allowing $n$ marks and using (2) and the primitive
fraction gives the first probability bound in (b).

## 3. Deletion above half density

Take $p>1/2$ and write $\lambda=\lambda(p)$. Rotate at a minimum
of the cumulative sums of bits minus $p$. Every prefix has density
at least $p$, every suffix at most $p$. Delete a suffix $v$ of
length
$$
 \ell=\max\left(0,\left\lfloor
          \frac{\log d-\log(n+1)}{\lambda}\right\rfloor\right)<n .
$$
For $\ell>0$ each term of $N(v)$ at position $j$ is at most
$2^j3^{p(\ell-1-j)}\le2^{\lambda(\ell-1)}$ by the bound on
the following suffix. Thus $N(v)<d$, also true when $\ell=0$.
The retained prefix tells us $k_v$ and, since $d\mid N(w)$
and $d$ is odd, fixes $N(v)$ modulo $d$. Section 1 recovers $v$
exactly.

Each retained prefix has mass at least $2^{-(n-\ell)h(p)}$ in
the Bernoulli law of parameter $p$. Thus there are at most
$$
 2^{(n-\ell)h(p)}
 \le 2(n+1)^{H(p)}2^{nh(p)}d^{-H(p)}
$$
cycles. Allowing marks as before and using $H(p)\le1$ proves
the remaining estimate in (b).

## 4. The denominator and its strip

Fix $0<a<1$. Choose integers $A\to\infty$ and $P$ with
$0\le a-P/A<1/A^2$. For rational $a$ use multiples of its
reduced pair, and otherwise use lower continued fraction
convergents. For the negative sequence at $\xi$ use upper
convergents, so $0<P/A-\xi<1/A^2$. Here $\xi$ is irrational
by unique factorization. Put $p=P/A$, $\lambda=\lambda(p)$,
and take a power of two $r$ between $(\log A)^2$ and
$2(\log A)^2$.

We need pairwise coprime odd prime powers $s_1,\ldots,s_j>1$
such that
$$
 f=\prod_i s_i,\qquad T_0/3<f\le T_0,\qquad
 T_0=\frac{A}{r\log\log A},\qquad
 \sum_i s_i=O((\log A)^2/\log\log A)=o(r).
 \tag{4}
$$
Multiply consecutive primes starting at five until the next
would take the product above $T_0$. Append the largest power
of three that fits, omitting it if one. The first omitted prime
is $O(\log T_0)$. Indeed $\binom{2m}{m}\ge4^m/(2m+1)$ divides
the least common multiple through $2m$, since the factorial
valuation formula contributes at most one per prime power.
Prime powers beyond the first contribute only
$O(\sqrt m\log m)$ to its log, by counting primes through
$\sqrt{2m}$ trivially. Thus the sum of logs of primes through
$x$ is $\gg x$ for large $x$, which gives the claimed bound by
taking $x$ just below the omitted prime. The appended power
is smaller than that prime. The number of primes used is
$O(\log T_0/\log\log T_0)$ since the product of $l$ distinct
primes exceeds $l!$ and $l!\ge(l/2)^{l/2}$ for $l\ge2$.
This proves (4).

Define
$$
 g=rf,\qquad n=gA,\qquad k=gP,\qquad
 X=2^A,\qquad Y=3^P,\qquad M_*=\max(X,Y)=2^{\lambda A},
$$
$$
 F_d=X^d-Y^d,\qquad H_d=F_d/F_1,\qquad
 Q=\prod_i H_{s_i},\qquad b=|F_r|Q .                           \tag{5}
$$
We have $g\asymp A/\log\log A$, so $|an-k|<g/A=o(1)$,
giving the specified roundings. The sign of $D=F_g$ is the
asserted one for all large $A$.

For $d>e$ we have $F_d-X^{d-e}F_e=Y^e F_{d-e}$.
Since $\gcd(Y,F_e)=1$, the Euclidean algorithm on the indices
gives $\gcd(F_d,F_e)=|F_{\gcd(d,e)}|$. For distinct indices
among $r,s_1,\ldots,s_j$ this gcd is $|F_1|$, so
$\gcd(H_d,H_e)=1$. Thus $b$ is the least
common multiple of the corresponding $|F_d|$, and $b\mid |D|$.
The geometric sum gives
$M_*^{d-1}\le H_d\le dM_*^{d-1}$. Using (4) and
$1\le |F_1|< M_*$ we obtain
$$
 \begin{aligned}
 \log b&=(1+o(1))\lambda Ar
       \asymp\sqrt{n\log\log n}\,(\log n)^2,\\
 \lambda(n-A)&\le\log |D|\le\lambda n .
 \end{aligned}                                                 \tag{6}
$$
In particular $A=o(\log b)$ and $\log b=o(n)$.

Suppose the hypotheses of (1) hold. Take $z$ nearest to $v/(rA)$
and put $l=v-zrA$, $t=u-zrP$. Then
$$
 |l|\le rA/2,\qquad |t-pl|\le(\log b)/10,\qquad
 2^l\equiv3^t\pmod{H_r}.
$$
Indeed $H_r\mid F_r$ and two and three are units modulo $H_r$.
After clearing negative exponents the absolute difference of
the integers is at most
$$
 2^{\lambda|l|+\theta|t-pl|}.
$$
For like signs the exponent needed is at most
$\max(|l|,\theta|t|)$, and for unlike signs it is at most
$|l|+\theta|t|$ with $|t|\le|t-pl|$. These estimates include
zero. By (6) the displayed bound is less than
$M_*^{r-1}\le H_r$ for large $A$, since $1/2+\theta/10<1$.
The difference vanishes and $l=t=0$ by unique factorization.

Now $z>0$ and $H_{s_i}$ divides both $F_{zr}$ and $F_{s_i}$.
If $s_i$ fails to divide $zr$, their gcd is less than
$M_*^{s_i/3}$, since a proper divisor of $s_i$ is at most
$s_i/3$. But $H_{s_i}\ge M_*^{s_i-1}$. Thus each $s_i\mid z$
since $\gcd(s_i,r)=1$, and $f\mid z$. This proves
(1). A shorter least period for any word of exact denominator
$b$ in this row would give a pair on the same ray violating (1).

## 5. Independent choices at a common denominator

Use $g$ consecutive blocks indexed from zero, each of length
$A$ and weight $P$.
Put $m=A-2j$ and $h_0=P-j$. Choose $r$ arbitrary prefixes
$U_0,\ldots,U_{r-1}$ of length $m$ and weight $h_0$.
We have $m\sim A$ and $h_0/m\to a$, so these prefixes exist
for large $A$. Block $t$ starts with $U_{t\bmod r}$. Its slot
$i$ after the prefix is $01$ when $s_i\mid t$ and $10$ otherwise,
for $1\le i\le j$.

The change in carry from $10$ to $01$ is one. Hence the
block carry is
$$
 N_t=3^jN(U_{t\bmod r})+C+\sum_{i:s_i\mid t}c_i,\qquad
 c_i=2^{m+2(i-1)}3^{j-i},\qquad C=\sum_i c_i.
$$
The block boundary recurrence $Xx_{t+1}=Yx_t+N_t$ is linear.
For a summand of period $d\mid g$ with values $a_t$, its
unique periodic solution starts at
$\sum_{t=0}^{d-1}X^tY^{d-1-t}a_t/F_d$ by iteration. Adding
these solutions gives the unique $g$-periodic solution since
$F_g\ne0$. Thus
$$
 x_0=\frac{\sum_{t=0}^{r-1}X^tY^{r-1-t}(3^jN(U_t)+C)}{F_r}
       +\sum_{i=1}^j\frac{c_iY^{s_i-1}}{F_{s_i}} .              \tag{7}
$$
In particular $Z=bx_0$ is integral.

At a prime dividing $H_{s_i}$ all terms in $Z$ except the
$i$th slot vanish. The remaining term is, up to sign,
$c_iY^{s_i-1}H_r\prod_{h\ne i}H_{s_h}$, a unit. This includes
primes shared with $F_1$. For the remaining primes
$$
 \mathcal P=\{q'\text{ prime}: q'\mid F_r,\ q'\nmid Q\},
$$
fix all prefixes except $U_0$. The slope of $Z$ in $N(U_0)$
is $\pm QY^{r-1}3^j$, a unit at every prime in $\mathcal P$.
Consequently each squarefree product of these primes tests
just one residue of $N(U_0)$ for divisibility of $Z$.

## 6. Sieving the free prefix

Take $U_0$ uniform among its allowed words. We prove, uniformly
in the other choices,
$$
 \Pr(\gcd(Z,b)=1)=(1+o(1))\prod_{q'\in\mathcal P}(1-1/q').
 \tag{8}
$$
We adapt the pair and short-prefix arguments in
[Hong, Section 2](https://doi.org/10.5281/zenodo.25438736),
who credits cassian_mahler for the pair method and cites
Lagarias for the short block. As in the
[[research/models_computation/tao_power_rate/exact_cycle_denominators|affine sieve]],
the modulus need not divide the free prefix's own return difference.
Here $\log b$ can be much larger than $m$.

Start with independent Bernoulli bits of mean $\rho=h_0/m$,
bounded away from zero and one in terms of $a$. Conditioning
on weight $h_0$ costs at most $m+1$ by the binomial mode.
For $d>1$ prime to six with $\ln d=O_a((\ln A)^3)$, we have
uniformly in $v$
$$
 \left|\Pr(N(U_0)\equiv v\bmod d)-1/d\right|
 \le (m+1)\exp(-c_a m/\ln(2d))
 \tag{9}
$$
for large $A$ and some $c_a>0$.

Indeed group the independent bits into consecutive pairs
starting at the left, exposing a leftover final bit first.
Given all pair sums, mixed pairs have independent fair
orientations. In a fixed nonzero Fourier mode $h\bmod d$,
the absolute factor from a mixed pair at $2i,2i+1$ is
$|\cos(\pi y_i/d)|$, since exchanging its two bits changes
the carry by $4^i$ times three to the number of later ones.
Here $y_i$ is the centered representative of $h4^i$ times
that power of three modulo $d$. None vanish.

Expose pair sums from right to left. The phase $y_i$ is known
before exposing the current sum $S_i$, and
$4y_{i-1}\equiv3^{S_i}y_i\bmod d$. When both magnitudes are
below $d/13$ this is integer equality, since $4+9=13$.
In any $1+\lceil\log_4 d\rceil$ consecutive pairs some phase
has magnitude at least $d/13$. Otherwise the first exposed
phase there is divisible by $4^{\lceil\log_4 d\rceil}$, by
iterating the equality and using coprimality with three.
This is impossible for a nonzero centered representative.

Stop in each such group at its first large phase. Its pair
is still fresh, so with probability $2\rho(1-\rho)$ the
absolute factor is at most $\cos(\pi/13)<1$. Other factors
are at most one. Conditional on everything to the right, the
expected product in a group is thus bounded away from one.
There are $\gg m/\ln(2d)$ disjoint complete groups. The
weight indicator depends only on the sums and the leftover
bit, so after averaging over orientations we may drop it in
the absolute upper bound. Iterating the contraction, dividing
by the weight probability, and applying Fourier inversion
gives (9).

There are $O(Ar)=O(A^2)$ primes in $\mathcal P$. Choose a
sufficiently large constant $K$ depending only on $a$. At
$q'>A^K$ expose the suffix after $l=\lfloor K\log_3 A\rfloor$
bits. Given this suffix and the total weight, divisibility of
$Z$ determines the first $l$ bits if possible. Indeed their
carry is fixed modulo $q'$ by concatenation, lies between zero
and $3^l-2^l<q'$ by comparison with the all-ones word, and
determines them at fixed weight. Before conditioning, the
joint probability of the weight and divisibility is at most
$\max(\rho,1-\rho)^l$. Take $K$ large enough that even after
multiplying by $m+1$ this is $O_a(A^{-10})$.

For primes through $A^K$ apply inclusion-exclusion truncated
at successive orders $J-1,J$, where $J=\lceil(\ln A)^2\rceil$.
The two truncations bound the avoidance probability on opposite
sides. Each uses $\exp(O_a((\ln A)^3))$ intersections at moduli
in the range of (9), so their total errors against independent
events of probabilities $1/q'$ are $o(A^{-10})$. Indeed
$m\sim A$ and the saving in the exponent is
$\gg_a A/(\ln A)^3$. The independent truncations differ by
at most
$$
 \frac{(\sum_{q'\in\mathcal P}1/q')^J}{J!}=o(A^{-10}),
$$
since the sum is $O(\ln A)$ by ordering the primes and
$J!\ge (J/e)^J$ by integration of $\ln x$. Adding back the
larger primes costs $O_a(A^{-8})$ by the union bound in both
models, taking $K\ge10$. The full independent product is at
least $1/(1+\#\mathcal P)$ by bounding prime number $i$ in
the list below by $i+1$. This proves (8).

## 7. Multiplicity and moments

Distinct tuples give distinct marked words since all $r$
prefixes occur at prescribed positions. By (8) at least a
constant times $A^{-2}$ of the tuples have exact denominator
$b$, and (1) makes all these words primitive. Dividing by at
most $n$ marks, their number $C_b$ of cycles satisfies
$$
 C_b\gg_a \frac{\binom{m}{h_0}^{r}}{nA^2}
      =2^{(h(a)+o(1))Ar}=b^{H(a)+o(1)}
$$
by (2) and (6). Conversely use $d=|D|/b$ in (b) and count
even all marked words with $q\mid b$. The logarithm of this
count is at most
$$
 nh(p)-H(p)\log(|D|/b)+O(\log n)
 \le H(p)\log b+O(A+\log n).
$$
By (6) the error is $o(\log b)$. This gives both counts in (a).

Finally $|D|<2^{\theta n}$ has $2^{o(n)}$ divisors. Primes
through $\sqrt n$ each have $O(n)$ exponent choices and the
sum of the exponents above $\sqrt n$ is $O(n/\log n)$.
For the latter use $e+1\le2^e$ at exponent $e$. Therefore
$$
 \mathbb E_{\rm prim}G^s
 \le\sum_{d\mid |D|}d^s\Pr_{\rm prim}(d\mid G)
 \le 2^{n\max(0,s\lambda(p)-h(p))+o(n)} .
$$
On each constructed sequence even one primitive word has
$\log G=\log(|D|/b)=\lambda(p)n-o(n)$ and probability at least
$2^{-nh(p)}$. Combining its contribution with the bound $G\ge1$
and using continuity proves (c).
