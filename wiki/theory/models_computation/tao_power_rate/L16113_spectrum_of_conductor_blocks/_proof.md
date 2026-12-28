---
name: theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_proof
desc: |
  Closed permutations give the polynomial support.
  A nontrivial commutator excludes equality for an eigenvector.
  Rectangles of powers of two and three give the full annulus
  on the orthogonal sum.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_proof

***

For [[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_index|L16113]]
use the two weighted permutations directly. Both $P$ and $Q$
are unitary since multiplication by two and by three permutes
the indices and every phase has modulus one.

## 1. Determinants

First expand $\det(I-zL_e)$ by permutations and expand each
chosen entry into its individual summands. A term taking $n$
nonidentity summands and $k$ choices of $Q$ is a signed
monomial $z^n u^k$ times a phase. Around each permutation
cycle the index returns. If the corresponding counts are
$a,b$, then $3^b r/2^a=r$, hence $2^a\equiv3^b\pmod e$.
Multiplying these congruences gives the asserted support.
Loops that choose a branch instead of the identity count
as steps.

The phase in each term is $\chi(j/e)$ for some $j$ mod $e$.
For a fixed monomial, the signed number of terms at $j$
is unchanged on multiplying $j$ by any unit mod $e$.
Indeed relabel every index by that unit. This conjugates
the permutations and multiplies the phase arguments by
the same unit. Units act transitively on arguments of
given order $b\mid e$, since a unit modulo $b$ lifts
to a unit modulo $e$ by avoiding the primes missing from
$b$. The sum of the phases of exact order $b$ is integral.
Summing over orders dividing $b$ gives one for $b=1$
and zero otherwise by a geometric sum, so induction over
divisors proves integrality. This gives (a)'s coefficient
claim.

The permutation $P$ is a product of $d/o$ cycles of length
$o$. This gives $p_e(z,0)$ and $\det P=(-1)^{d-d/o}$.
For $R=P^{-1}Q$,
$$
 R d_r=\chi(r/2)d_{3r}.
$$
Its permutation has $d/m$ cycles of length $m$. The phase
product around each is
$\chi((r/2)(3^m-1)/2)=1$ because the integer $(3^m-1)/2$
is a multiple of $e$. Thus on a cycle $R$ is a plain cyclic
shift after changing basis phases. Its contribution to
$\det(I+uR)$ is $1-(-u)^m$. The formula follows from
$L_e=P(I+uR)$.

## 2. Strict radius and powers

The preceding change of basis gives a fixed unit vector
of $R$, so $\|I+uR\|=1+u$ when $u>0$. If an eigenvalue of
$L_e$ has that modulus with unit eigenvector $v$, equality
in the triangle inequality gives $Pv=Qv$, both equal to
a common unit multiple of $v$. But
$$
 PQ=QP\Theta,\qquad \Theta d_r=\chi(r/4)d_r,
$$
by direct multiplication. Since $PQv=QPv$, this forces
$\Theta v=v$. There is no such unit vector for $e>1$.
Finite dimensionality proves the strict bound.

Start with $d_{2^n/e}$. After $j<n$ choices of branches the
index is $2^{n-j}3^b/e$, where $b$ counts the $Q$ choices so
far. Another $Q$ adds $2^{n-j-1}3^b/e$ to the phase argument.
The total addition is nonnegative and at most
$$
 \frac{1}{e}\sum_{j=0}^{n-1}2^{n-1-j}3^j
   =\frac{3^n-2^n}{e}<\frac18 .
$$
The $n+1$ final indices $3^k/e$ are distinct. Each coefficient
has real part at least $\binom nk u^k/\sqrt2$. Sum the
squares and apply Cauchy–Schwarz to obtain (b).

## 3. Large conductors

The direct sums of $P,Q$ are unitary. Hence $L-\lambda I$
is invertible for $|\lambda|>1+u$ by a geometric series.
If $|\lambda|<|1-u|$, factor out $P$ when $u<1$ or $uQ$
when $u>1$. The remainder after the identity has norm
at most $u+|\lambda|$ or $(1+|\lambda|)/u$, respectively,
less than one. This excludes both complementary regions.

For $|\lambda|$ between the two radii take unit complex
numbers $x,y$ with $\lambda=x(1+u/y)$. The modulus of
$1+u/y$ covers the full interval and $x$ rotates its
argument. If that number is zero any $x$ works.

For integers $N\ge1$ take $e=6^{2N+2}+1$. All the indices
$$
 r_{a,b}=2^a3^b/e,\qquad 0\le a\le N,\quad 0\le b\le N,
$$
are distinct modulo one by unique factorization and the
choice of $e$. All have order $e$. Set
$$
 v=\sum_{a=1}^N\sum_{b=0}^{N-1} x^a y^b d_{r_{a,b}},
 \qquad \|v\|=N .
$$
On this rectangle $P$ shifts $(a,b)$ to $(a-1,b)$,
and $Q$ shifts to $(a-1,b+1)$ with phase $\chi(r_{a-1,b})$.
Let $Q_0$ be this second shift with phases removed.
The error $\|(Q-Q_0)v\|$ is at most $2\pi(6^N/e)N$
since the targets are distinct. The supports of $Pv$ and
$xv$ agree except on two columns, and coefficients agree
on the intersection. For $Q_0v$ and $(x/y)v$ the intersection
has $(N-1)^2$ sites and again the coefficients agree there.
Consequently
$$
 \frac{\|(L_e-\lambda I)v\|}{N}
 \le \frac{\sqrt{2N}+u\sqrt{4N-2}}{N}
       +2\pi u\,6^N/e\ \longrightarrow\ 0 .
$$
This realizes every point of the annulus with the claimed
supports. An invertible operator is bounded below, completing
both identifications.
