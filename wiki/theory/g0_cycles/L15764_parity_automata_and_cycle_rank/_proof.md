---
name: theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_proof
desc: |
  Remove the binary part of the period by appending digits.
  Count pure and mixed Fourier orders separately, then test
  both costs against the allowed fraction of odd departures.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_proof

***

We prove [[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_index|L15764]].
First use a periodic binary word with least period $N=2^a d$
and $K$ ones. The phase is arbitrary.

## States reached by positive indices

On the states reached by reading canonical positive indices,
identify two states at level $j$ if every common suffix of
length at least $j$ gives equal outputs. These partitions
coarsen. Each next partition is obtained by comparing the
classes of both successors in the current partition, since
appending either bit preserves canonical input. One equality
of successive partitions therefore freezes the process.

Indices different modulo $d$ are separated at every level.
Choose a suffix length $l\ge j$ with $2^l\ge N$. Appending
all suffixes compares a whole period against a translate
by $2^l$ times the index difference. Equality would make
that shift a multiple of $N$. At level $a$, indices equal
modulo $d$ do agree, so exactly $d$ classes remain.

If $a>0$, two positions at distance $N/2$ differ in output.
Choose a positive representative of the first position
large enough to write it as $2^{a-1}i+u$, $i>0$,
$0\le u<2^{a-1}$. Appending the $a-1$ digits of $u$ to
$i$ and $i+d$ separates them at level $a-1$. Thus each
of the first $a$ coarsenings is strict, giving at least
$d+a$ states, also valid for $a=0$.

## Orders forced by the reduced fraction

Assume $0<K<N$ throughout the rank argument.

The infinite rank equals the rank of the first $N$ rows
and columns by periodicity. It is unchanged over the
complex numbers by the minor criterion. Fourier inversion
writes this matrix as a Fourier matrix times the diagonal
of Fourier coefficients times its transpose. Thus the
rank counts nonzero coefficients. The constant
coefficient is present. A signed coding keeps all nonconstant
frequencies and keeps the constant when $2K\ne N$.

Let $P(X)=\sum_{j<N}v_jX^j$. The coefficients are evaluations
of $P$ at the $N$th roots of unity up to normalization and
choice of sign. By cyclotomic irreducibility, an order
$m\mid N$ contributes either all $\varphi(m)$ frequencies
or none. In the latter case $\Phi_m$ divides $P$.

Here is the irreducibility argument. The polynomial
$\Phi_m$ of the primitive roots is monic integral by
successively removing the lower orders from $X^m-1$.
Its monic irreducible factors over the rationals are
integral by Gauss's lemma. If a root $\zeta$ of one
factor $f$ has $\zeta^l$ in a different factor $g$ for
a prime $l\nmid m$, then $f$ divides $g(X^l)$. Modulo
$l$ this last polynomial is $g(X)^l$, so the reductions
of $f$ and $g$ share a factor. This contradicts the
squarefreeness of $X^m-1$ modulo $l$ by its derivative.
Iteration over the prime factors of each exponent coprime
to $m$ puts all primitive roots in $f$.

Fix $p^b\parallel n=N/\gcd(N,K)$ and $p^e\parallel N$.
Each absent order among $p,p^2,\ldots,p^e$ contributes
a factor $p$ to $K=P(1)$, since $\Phi_{p^j}(1)=p$.
Indeed the distinct missing polynomials are coprime over
the rationals and their product is monic, so the quotient
is integral. At most $v_p(K)=e-b$ orders are absent.
The cheapest $b$ cost $\sum_{j=1}^b\varphi(p^j)=p^b-1$.
With the constant this already proves the prime power case.

Now suppose $n$ has at least two prime divisors. For
each $p\mid n$ some present order is divisible by $p$
and another prime. Otherwise, in the Chinese remainder
coordinates modulo $p^e$ and $N/p^e$, the Fourier expansion
splits as $A(u)+B(v)$. Both functions are real by conjugate
symmetry, and each is nonconstant by the pure orders just
proved. Their ranges add to at least three distinct values
by taking minima and maxima independently. This contradicts
the binary alphabet.

Assign each odd $p\mid n$ to one such mixed order $m$.
Its cost $\varphi(m)$ is at least the product of the
assigned $p-1$, hence at least their sum since the factors
are at least two. The mixed orders are separate from all
pure orders. Adding the costs proves the first mixed order
estimate.

## A weighted count of mixed frequencies

For $0<K<N$ use $Q_p=p^b\parallel n$, $r_p=\varphi(Q_p)$,
$W$, $S$, $t$ and $c_p$ as in the statement. The constant
and the pure orders already give at least $W$ frequencies.
We count additional frequencies in two disjoint groups.

### Orders involving two primes of the chosen set

Call $p\in S$ coupled if some present order is divisible by
$Q_p$ and by another prime $q\in S$. Here one factor of
$q$ suffices, regardless of its exponent in $n$. Assign
each coupled $p$ to one such order $m$.

If only $p$ is assigned to $m$, its totient is at least
$r_p(q-1)\ge c_p$. For two assignments $p,q$ the totient
is at least $r_p r_q\ge c_p+c_q$. For $k\ge3$ assignments
the totient is at least the product of the $k$ values
$r_p$. Each is at least four. For each assigned $p$,
choose another assigned $q$. The product is at least
$4^{k-2}r_p r_q\ge k c_p$. Summing over the assignments
shows that $\varphi(m)$ covers their total weight.

### Primes with no such order

Use the Chinese remainder coordinates for the full prime
powers of $N$. Denote the coordinates for primes outside
$S$ collectively by $z$. For each uncoupled $p\in S$,
consider all Fourier terms whose character on the
$p$-coordinate has order at least $p^b$. These terms can
depend only on this coordinate and $z$. Every other term
sees the $p$-coordinate only modulo $p^{b-1}$.

Choose one present pure order $p^j$ with $j\ge b$, which
exists since at least $b$ pure orders are present. For
each character $\chi$ of exact order $p^j$ on this coordinate,
group all terms with that character as $\chi h_\chi(z)$.
The mean of $h_\chi$ is nonzero since the pure frequency
occurs. Let $A_p$ be the union of the supports of these
functions of $z$, with relative size $\alpha_p>0$.

The sets $A_p$ are pairwise disjoint. Indeed for $z\in A_p$
the sum of the terms of $p$-order at least $p^b$ varies
within some class modulo $p^{b-1}$. Otherwise the sum factors
through that reduction, contradicting the nonzero coefficient
of a character of order $p^j$. If $z$ also lies in $A_q$,
choose such a class independently for each of $p,q$ and
fix all other coordinates. On the product of those classes
the word is a constant plus two nonconstant functions, one
of each coordinate. Both are real by conjugate symmetry.
This again forces at least three values.

For a nonzero function $h$ supported on $A_p$, normalized
counting measure gives
$$
 |\widehat h(\xi)|^2\le\alpha_p\|h\|_2^2
$$
by Cauchy-Schwarz. By Parseval at least $1/\alpha_p$
Fourier coefficients are nonzero. Apply this to each
$h_\chi$. Removing its mean leaves at least
$1/\alpha_p-1$ mixed frequencies. They are distinct across
the characters and involve no other prime of $S$, so none
is counted twice or assigned in the first group.

Since $\varphi(p^j)\ge r_p$, the extra count for $p$ is
at least
$$
 r_p(1/\alpha_p-1)\ge c_p-t^2\alpha_p.
$$
For $c_p>0$ this follows from
$r_p/\alpha_p+t^2\alpha_p\ge2t\sqrt{r_p}$. For $c_p=0$
it follows from $\alpha_p\le1$. Summing over the uncoupled
primes costs at most $t^2$ by disjointness. Adding the
coupled weights and $W$, then using integrality, proves
the weighted bound.

## Restrictions from a lap

Two sites with the same next $l$ parities have difference
divisible by $2^l$, since their final difference is the
initial one times $3^k/2^l$ for a common odd count $k$.
Hence identical infinite parities force equal sites.
The least parity period is therefore the least cycle period.

On an extra cycle every site is at least $2^{40}$ by
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]].
Multiplying the ratios of successive sites gives
$$
 0<N\ln 2-K\ln 3
   =\sum_{x\ {\rm odd}}\ln(1+1/(3x))<K/(3\cdot2^{40}).
$$
In particular $2K>N$. Write
$$
 D=10^{20},\quad L=63092975357128333040,\quad
 U=63092975357145743710.
$$
Then
$$
 L/D<\frac{\ln 2}{\ln 3+1/(3\cdot2^{40})}
       <K/N<\frac{\ln 2}{\ln 3}<U/D .
$$
To check the outside inequalities use
$2\sum_{j=0}^{49}t^{2j+1}/(2j+1)$ with $t=1/3,1/2$
for the two logarithms. Their positive tails are less
than $3t^{101}$ by geometric summation.

For any denominator $m$, all possible numerators range from
$\lfloor mL/D\rfloor+1$ to $\lfloor(mU-1)/D\rfloor$.
The [[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/_index|integer searches]]
test this interval. For $m=N=2^a d$, $d$ odd and $a+d\le41$,
only $(a,d)=(36,5)$ admits a numerator. This proves the
41-state bound.

## A finite search for the rank

Use the reduced denominator $m=n$. It exceeds one since
$0<K<N$. If the rank is at most 456, then $Q_p\le456$
for every $p\mid n$ by the pure count $W$. First choose
$S$ to consist of the primes dividing $n$ above 10 and
take $t=14$. For these primes use
$$
 c_p=\max(0,\min(10r_p-50,\lfloor28\sqrt{r_p}\rfloor-r_p)).
$$
Set $c_p=0$ elsewhere. Since $r_p\ge10$ on $S$, the
single and pair constraints follow from $q-1\ge10$ and
$(r_p-10)(r_q-10)\ge0$, respectively. Thus
$$
 \sum_{p\mid n}(Q_p-1+c_p)\le456-1+14^2=651.
$$
List all prime powers through 456 in increasing order
of this cost, breaking ties by prime and power. Starting
with one, successively append later entries within budget
whose primes do not already divide the product. Every
permitted product occurs exactly once by unique factorization
and nonnegative costs. Of 1,037,944 products, 43 admit a
coprime numerator in the interval, one apiece.

For each such denominator choose the primes above $A$
in $n$ as $S$, using $(A,t)=(4,12)$ and $(10,15)$ in
turn. Start each $c_p$ at the greatest multiple of $1/100$
allowed by its square root bound. First impose every cap
$c_p\le r_p(q-1)$ for $q\ne p$ in $S$. Then, visiting
$p$ in increasing order of $(r_p,p)$, decrease $c_p$ if
needed to enforce $c_p\le r_p r_q-c_q$ for every such $q$.
These right sides are nonnegative by the first caps on
$c_q$, since $p-1\le r_p$. Later decreases preserve all
earlier inequalities. Round up only after summing.

The first choice gives at least 456 for 39 fractions.
Taking the larger bound for each fraction gives at least
456 for all 43. This proves the rank assertion for both
codings.
