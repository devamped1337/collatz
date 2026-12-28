---
name: theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/windows
desc: |
  Bound middle digits of powers by differencing or Korobov's
  sum estimate. Test the next parity block at each running
  minimum of the multiplier, where the accumulated offset is small.
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/windows

***

This proves [L15493(b) and (c)](_index.md). Use the card’s notation,
$e(x)=\exp(2\pi i x)$, and the identities of
[the descent proof](_proof.md) §1.
Only §3 uses the external hypothesis.

## 1. A pointwise bound on middle digits

For every odd $u>0$, integer $0\le t\le H$, and residue $v$ modulo
$M=2^{2L}$ we need
$$
 \Pr_{n\in I}\left(
  \left\lfloor u q^n/2^t\right\rfloor\equiv v\bmod M
 \right)\ll M^{-1}.
 \tag{1}
$$
Write $m=t+2L$. For $m\le A$ each residue of $u q^n$ modulo $2^m$
occurs at most $1+N2^{2-m}$ times by the order of $q$. The event
allows $2^t$ residues, proving (1) in this range for large $N$.

For $m>A$ the fractional part of $u q^n/2^m$ must lie in an
interval of length $1/M$. The kernel
$$
 K_M(x)=M^{-1}\left|\sum_{j=0}^{M-1}e(jx)\right|^2
$$
centered at its midpoint is at least $4M/\pi^2$ on this interval
by the sine formula. Its Fourier coefficients have magnitude at
most one, vanish at frequencies of magnitude at least $M$, and
equal one at zero. For $0<|j|<M$, cancel the power of two in
$j$ to leave an odd multiplier and denominator $2^d$ with
$A-2L<d\le H+2L$.

Let $B(d)$ be the supremum of
$$
 \left|N^{-1}\sum_{n\in I}e(u q^n/2^d)\right|
$$
over all such intervals $I$ and odd multipliers $u$. It suffices
that
$$
 B(d)\ll 2^{-3L}\qquad(A-2L<d\le H+2L),
 \tag{2}
$$
since the mean of the translated kernel is then at most
$1+O(M2^{-3L})$. The next two sections give (2) in the respective
ranges.

## 2. Elementary differencing

Take the first choice in (b). For $4\le d\le A/2$, complete
periods sum to zero. Indeed the half-period multiplier is
$1+2^{d-1}$ modulo $2^d$ by (2) of the descent proof, so paired
phases differ by a half. The remainder gives $B(d)\le2^{-A/2}$.

For $d>A/2$ put $a_0=\lfloor A/4\rfloor$ and $Q=2^{\lfloor A/8\rfloor}$.
Average the sum over shifts $2^{a_0}j$, $0\le j<Q$, changing the
normalized sum by at most $2^{a_0+1}Q/N$. Apply Cauchy–Schwarz in
$n$ to bound the squared magnitude of the shifted average by the
mean over $n$ of the squared magnitude of the inner average over $j$.
Expanding, the diagonal costs $1/Q$. For $j\ne j'$ the difference
of the two shifted powers contains the factor
$q^{2^{a_0}|j-j'|}-1$ times an odd multiplier times $q^n$.
By repeated squaring the reduced denominator exponent is
$$
 d'=d-a_0-2-v_2(|j-j'|),\qquad
 A/8-2<d'\le d-A/4.
$$
Thus for large $A$
$$
 B(d)\le 2^{a_0+1}Q/N+
 \left(1/Q+\max_{4\le d'\le d-A/4}B(d')\right)^{1/2}.
$$
Each explicit error $1/Q$ and $2^{a_0+1}Q/N$ is at most
$2^{-A/10}$. Starting with $4\le d\le A/2$ and enlarging the
upper limit by $A/4$ at each stage, induction gives
$B(d)\le4\cdot2^{-A/(10\cdot 2^j)}$ after $j$ stages,
since $1+\sqrt5<4$. With $J=\lceil4(H+2L)/A\rceil$ stages this
covers the range of (2), and $2^J\ll A^{1/8}$. The resulting
exponent is at least a positive constant times $A^{7/8}$, which
exceeds $3L$ eventually.

## 3. Longer ranges under Korobov's estimate

Assume
[[../library/korobov_1972_sbornik/theorem_4|Korobov's Theorem 4]].
Use the second choice in (b) or the choice in (c). Split $I$ into
blocks of $P=\lfloor\sqrt N\rfloor$ consecutive terms and a remainder
of length $<P$. In each full block absorb its starting power into
the odd multiplier. The theorem uses the prime two, base $q$, and
prime power $2^d$. Its parameter $\tau_0$ equals one. Its
$\beta$ is $v_2(q^2-1)=3$ for $q\equiv3\bmod8$ and $v_2(q-1)=2$
for $q\equiv5\bmod8$. Since $L=o(A)$, $H/A\to\infty$, and
$A/3\le\log P\le A/2$, for large $A$ we have
$$
 d>A-2L>36,\qquad
 \tfrac32<\rho=d/\log P<d/24,\qquad \rho\le6H/A .
$$
Consequently
$$
 B(d)\le 3P^{-1/(3\cdot10^6\rho^2)}+P/N .
$$
The binary logarithmic saving from the power of $P$ is at least
$A^3/(324\cdot10^6 H^2)>3L$ in both cases. The remainder is
$o(2^{-3L})$, proving (2).

## 4. Testing all candidate blocks

Consider $L$ independent fair letters, and put $m=L-k+1$. Let
$V$ be the total variation distance of the empirical $k$-word
law from uniform. In a sample of $s$ disjoint words the expected
distance is at most $\tfrac12\sqrt{2^k/s}$ by bounding the mean
absolute error of each frequency by its standard deviation.
Partition the $m$ positions by their residues modulo $k$. Each
part consists of disjoint words. Convexity, followed by
$\sum\sqrt s\le\sqrt{km}$ over the part sizes, gives
$\mathbb E V\le E/2$.

Changing a letter affects at most $k$ words, so changes $V$ by
at most $k/m$. Reveal the letters one by one. Each increment in
the conditional mean of $V$ takes two opposite values of
magnitude at most $k/(2m)$ with equal probabilities given the
past. By $\cosh x\le\exp(x^2/2)$, for $\lambda>0$,
$$
 \mathbb E\exp(\lambda(V-\mathbb E V))
 \le\exp(\lambda^2 L k^2/(8m^2)).
$$
Optimizing the exponential tail bound gives
$\Pr(V>E/2+U)\le\exp(-2m^2U^2/(Lk^2))$.

Call a $2L$-letter word bad if any of its $L+1$ length-$L$
subintervals exceeds the threshold. By a union bound and the
parity bijection, the fraction of residues modulo $M$ having
bad words is at most
$$
 (L+1)\exp(-2m^2U^2/(Lk^2)).
$$
Test the residue of every integer
$$
 \left\lfloor r3^j q^n/2^t\right\rfloor+c,
 \qquad 0\le t,j\le H,\qquad |c|\le H+R+2
 \tag{3}
$$
for every selected $r$. By (1), the probability of a bad word in
each test is at most an absolute constant times that fraction.
Here $3^j$ comes from the shortcut map even when $q\ne3$.
The number of tests is at most $R(H+1)^2(2H+2R+5)$, with logarithm
$O(\sqrt L+\log A)$.

In (b) the exponent $2m^2U^2/(Lk^2)$ is at least a positive
constant times $L^{3/4}/k^2$. This dominates $\sqrt L+\log A$
and $L^{3/5}$ by a factor tending to infinity. Thus at most
$N2^{-L^{3/5}}$ exponents fail any test. In (c) this exponent
is at least $2\sqrt{L\log A}$, again dominating $\sqrt L+\log A$
by a factor tending to infinity. This gives the claimed
exceptional count in (c).

## 5. From the tests to the orbit

Fix a retained $n$, a selected $r$, and $|b|\le R$ with
$x=x_n>0$. Write $\lambda_i=3^{J_i(x)}2^{-i}$ and call $t$ a
record when $\lambda_t=\min_{0\le i\le t}\lambda_i$. Date zero
is a record. At any record $t\le H$, (1) of the descent proof gives
$$
 T^t x= r3^{J_t(x)}q^n2^{-t}+\lambda_t b
       +\sum_{\substack{0\le i<t\\ T^i x\ \mathrm{odd}}}
            \frac{\lambda_t}{3\lambda_i}.
$$
The second term has magnitude at most $R$ and the last sum
lies in $[0,t/3]$. Thus $T^t x$ equals one of the integers (3),
since taking the floor in the first term costs less than one.
The choice of record can depend on the orbit because the tests
have already covered every possible choice.

In each passing length-$L$ subinterval the proportion of ones
is $1/2+O(E+U+k/L)$. Apply the word law to the first letter
and restore at most $k-1$ omitted letters. In (b),
$k2^k/L\ll(\log L)L^{-\delta}$, and in (c) $k=1$, so in both
cases the proportion is eventually below $p$. In particular
$\lambda_{t+L}<\lambda_t$ after every record $t\le H$. There
must be another record within $L$ steps, possibly before the end
of that interval.

For any $i\le H$ the last record at or before $i$ is therefore
less than $L$ steps earlier. Its tested $2L$ letters cover all
$L$ letters starting at $i$. This proves the empirical law.
Take disjoint blocks of length $L$ with a final remainder to
get the bound on $J_i$. Finally, for $n\ge N$ every site up
to $H$ is at least $(3^N-R)2^{-H}$. Summing the logarithmic
corrections as in §2 of the descent proof gives
$\log(T^i x/x)=\theta J_i-i+o(1)$ uniformly through $H$.
This proves the last bound.
