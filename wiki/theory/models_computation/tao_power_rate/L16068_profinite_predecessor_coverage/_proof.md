---
name: theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/_proof
desc: |
  Vary the number of initial doublings before a fixed sequence
  of odd preimages. The valuation loss permits a whole fibre
  while keeping finite clocks fixed. A commutator translates
  the remaining residue with zero clock change.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/_index|L16068]] by
finite congruences. Multiplication by a nonzero integer on
$\widehat{\mathbb Z}$ is injective, with image the multiples
of that integer. In particular $O(w)$ is well-defined exactly
under the condition on the card, and is then odd.

## 1. The finite test and its failure

A backward word through its last $O$ is a succession of blocks
$$
 B_a(w)=O(D^{a-1}w)=(2^a w-d)/q,\qquad a\ge1 .
$$
Given $w\bmod q^b$ with $b\ge1$, each block can be tested and,
if legal, its result read modulo $q^{b-1}$. For a word of
$\kappa+1$ blocks it suffices to try each $a$ from one through
$\operatorname{ord}_{q^{\kappa+1}}(2)$, since replacing any
$a$ by a congruent exponent changes none of these tests.
In particular a first block exists exactly for
$y\bmod q\in d\langle2\rangle$. Outside these classes only
doublings are possible. This proves the assertion for $u=1$.

On failure every path to $y$ has at most $\kappa$ odd departures.
For lengths $h<n$ each word specifies at most one predecessor.
For lengths $h\ge n$ its first $n$ letters determine the
predecessor modulo $2^n$, since on the binary coordinate both
inverse operations multiply differences by twice a unit.
Thus the number of classes is bounded by
$$
 \sum_{h=0}^n\sum_{j=0}^\kappa\binom hj
       =\sum_{j=0}^\kappa\binom{n+1}{j+1}.
$$
The short paths require their own terms, as the parity after
a hit is unrestricted by this count. These same clopen classes
cover the closure. Their total measure tends to zero.

## 2. Freedom after the first divisions

Suppose the test succeeds. Let $R=\prod_{p\mid q}\mathbb Z_p$.
Throughout, specifying residues in $R$ to any finite precision
means taking actual finite backward words. We do not need a
single infinite word. For $p\mid q$ put
$\alpha_p=v_p(q)$ and $\nu_p=v_p(u)$. For $t\ge1$,
$$
 v_p(2^{et}-1)=\alpha_p+\nu_p+v_p(t).
$$
Indeed, for $v_p(z)\ge1$ the binomial expansion of
$(1+z)^b-1$ has valuation $v_p(z)$ for $p\nmid b$, and has
valuation $v_p(z)+1$ for $b=p$ since $p$ is odd.
Put $L=e q^\kappa/u$. Then
$$
 v_p(2^{Lt}-1)=(\kappa+1)\alpha_p+v_p(t).                         \tag{1}
$$
For any $r\ge1$ the nonnegative powers of $2^{Lr}$ therefore
fill to arbitrary precision
$$
 1+q^{\kappa+1} rR .
$$
In detail, modulo $p^b$ their order is
$p^{\max(0,b-(\kappa+1)\alpha_p-v_p(r))}$, which is the size of
the indicated subgroup there. The orders for distinct primes
are coprime, so the same exponent can be selected at all primes
by the Chinese remainder theorem.

Use the first $\kappa$ blocks of a successful word and call
their composite $W$, allowing the identity. Since another
block is possible, $W(y)\bmod q\in d\langle2\rangle$, and $y$
is a unit in $R$. Put $w_*=d/(2-q)\in R$, a fixed point of
$O$ with $w_*\equiv d/2\bmod q$. Choose $b\ge0$ with
$D^b W(y)\equiv w_*\bmod q$. If $A$ is the sum of the
exponents of the blocks in $W$, the family
$$
 w(t)=D^b W(D^{Lt}y)
     =D^b W(y)+2^{A+b}y\,(2^{Lt}-1)/q^\kappa,\qquad t\ge0,
$$
is legal. The initial variation is divisible by $q^{\kappa+1}$,
so it preserves each of the $\kappa$ tests. By (1) the values
$w(t)$ fill $w_*+qR$ to arbitrary precision. For fixed $t_0$
the values $w(t_0+rt)$ similarly fill $w(t_0)+qrR$, since the
extra multiplier $2^{Lt_0}$ is a unit.

## 3. One full fibre with the clocks fixed

Take any odd modulus $m$ prime to $q$, including $m=1$, and a
finite quotient $\pi:\mathbb Z^2\to G$. A label is a pair
$(v,c)$ in $\mathbb Z/m\mathbb Z\times G$ giving the current
predecessor modulo $m$ and the image of the counts on its path
to $y$. A fibre at this label is *full* if for every $B\ge1$
every residue modulo $q^B$ occurs with this label.

Choose $r\ge1$ with $2^r\equiv1\bmod m$ and $\pi(r,0)=0$.
Choose $j\ge1$ so large that $q^jR\subseteq qrR$. Select $t_0$
with $w(t_0)\equiv w_*\bmod q^j$. In the subfamily
$w(t_0+rt)$ the label is fixed. The extra $Lrt$ doublings
keep both entries fixed, and the subsequent word is the same.
The subfamily covers $w_*+q^jR$ to arbitrary precision.

For any $\tau\in R$ choose from it a point congruent to
$$
 w_*+(q/2)^j(\tau-w_*)\pmod{q^{j+B}} .
$$
This point allows $j$ successive operations $O$, because each
step multiplies the difference from $w_*$ by $2/q$. The last
point is $\tau\bmod q^B$. The $j$ steps act identically on the
labels for all these choices. Hence the final label has a full
fibre.

## 4. Exactly the permitted labels

The label maps for the two inverse operations are permutations
$$
 D'(v,c)=(2v,c+\pi(1,0)),\qquad
 O'(v,c)=((2v-d)/q,c+\pi(1,1)).
$$
They preserve fullness in the forward direction of these
operations. For $D'$ take the desired preimage modulo $q^B$
by halving. For $O'$ take $(q\tau+d)/2\bmod q^{B+1}$, which
ensures legality and the desired output. The permutations
generate a group even using only nonnegative words, since the
label set is finite. The full label in Section 3 was obtained
by a word from $(y\bmod m,0)$, so the entire group orbit of this
initial label has full fibres. No other label is possible.

Put $H=\gcd(m,d)$. The commutator
$D'O'(D')^{-1}(O')^{-1}$ translates the first entry by
$-d/q$ modulo $m$ while fixing the second. Its powers give
all translations by multiples of $H$. Modulo $H$ a group word
with signed total number of steps $i$ and signed number of
odd steps $j$ carries $y$ to $2^i q^{-j}y$ and adds $\pi(i,j)$
to the second entry. Every pair of integers occurs by using
$i-j$ powers of $D'$ and $j$ powers of $O'$ in the group.
Thus precisely the labels of the stated form occur. Their
fibres are full at every precision.

## 5. Remaining factors of the modulus

Write $M=2^a M_q m$, with $M_q$ supported on primes of $q$ and
$m$ prime to $2q$. Here $a$ is an exponent. We have
$\gcd(M,d)=\gcd(m,d)=H$. Let $z$ be an integer representative
of the desired starting class. Follow its first $a$ steps, of
which $k$ are odd, to $v=T^a z$. If $(i,j)$ witnesses the
congruence on the card, then
$$
 2^{i-a}y\equiv q^{j-k}v\pmod H ,
$$
since $2^a v\equiv q^k z\bmod H$. Use Sections 3 and 4 to
reach a predecessor $v'$ congruent to $v$ modulo $m q^B$ with
clock $\pi(i-a,j-k)$, taking $B$ large enough that
$M_q q^k\mid q^B$. Now
$$
 x=z+2^a(v'-v)/q^k
$$
is profinite integral and congruent to $z$ modulo $M$.
It has the same first $a$ parities as $z$ since their difference
is divisible by $2^a$. On this word the slope is $q^k/2^a$,
so $T^a x=v'$, giving the required total clock. Necessity follows
by multiplying the branch congruences modulo $H$ on the actual
path. With clocks discarded, if a prime divides $H$ then all
starts have the same divisibility by this prime as $y$.
This proves the all-class criterion on success.

## 6. The converse at unit targets

Suppose every unit target covers every modulus coprime to $d$.
Then $\langle2\rangle$ must be the full unit group modulo $q$.
Otherwise choose a unit outside $d\langle2\rangle$, whose
predecessors miss $d\bmod q$. A cyclic unit group forces
$q=p^k$ for an odd prime $p$, since two distinct prime factors
would give at least four square roots of one by independent
sign choices. For $k\ge2$, reduction already gives a primitive
root modulo $p^2$.

For $k=1$ suppose two generates modulo $p$ but not modulo $p^2$.
Its order modulo $p^2$ is then $p-1$ since that order is a
multiple of $p-1$ dividing $p(p-1)$. From $y=d$ a first odd
inverse block must have exponent divisible by $p-1$ and gives
$d(2^a-1)/p$, divisible by $p$. Thereafter only doubling is
possible. The unit predecessors modulo $p^2$ are therefore
among the $p-1$ classes of $2^i d$. This contradicts coverage.

Conversely if two generates modulo $p^2$, it has order $p-1$
modulo $p$ and $v_p(2^{p-1}-1)=1$. The binomial calculation
of Section 2 gives order $(p-1)p^{k-1}$ modulo $p^k$, with
$v_p(2^{(p-1)p^{k-1}}-1)=k$. Thus $u=1$ and every unit target
passes the test. Section 5 gives the required coverage.
