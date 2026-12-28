---
name: theory/g2_divergence/L16065_rational_followers_from_block_collisions
desc: |
  For k>=6, failure of the block collision test forces
  every collision onto one line of the follower lattice. Its
  generator has multiplier below 72k and lies in an explicit
  offset interval. A follower in that interval need not force
  failure.
tags: []
sources: []
id: L16065
statement: |
  Let k>=1, L=2k-1, D=9^k-8^k, lambda=9/8, kappa=8^L/D,
  and w binary of length L. Write C(v)=sum_(i<|v|) 9^(|v|-1-i) 8^i v_i,
  C_i=C(prefix of length i), sigma=C_L/9^L, A_j=C(length-k block
  starting at j) for 0<=j<k. A collision is nonzero integral b
  with |b_j|<=8 and D dividing b.A. Write J=sum_(j<k) b_j 8^(k-1-j) 9^j,
  H=sum |b_j| and N=sum_(j<k) b_j 8^(k-1-j) C_j+8^(k-1)b.A/D.
  F(w) means some collision has |J|>=9H. Gamma consists of integral
  pairs (q,a) giving integral Z_0=a, 8Z_(i+1)=9Z_i-qw_i through L.
  A follower is such a pair with q>=1. Use Xi=|a-q sigma|.
  (a) Each collision gives (J,N) in Gamma with J nonzero. Those
  with 16k|J|<D, if any, lie on a single line through zero.
  Its generator (q,a) in Gamma with q>0 satisfies q dividing J,
  sum b_j(Z_(j+k)-Z_j)=0 and |J| Xi<q kappa H for each such collision.
  The generator can have a common factor and even q.
  (b) If k>=6 and F(w) fails, such a generator exists and covers
  every collision, with 1<=q<72k, Xi<8k kappa and
  64(lambda^k-1)^2 Xi + 8qk+1 > 9^k q/(144k gcd(q,D)).
  In particular there is a follower in the window
  1<=q<72k, ell_k(q)<Xi<8k kappa, where
  ell_k(q)=(9^k/(144k)-8qk-1)/(64(lambda^k-1)^2).
  Window occupancy does not imply failure. For k>=10 every follower
  in the window has a/q outside [-2,1] and max(q,|a|)<8k kappa+72k.
  (c) Conversely any follower with q L_k<a<U_k forces failure,
  where L_k=1+(64/9)^k/72 and U_k=8^(2k)/(64D).
  (d) Fix j>=0 and use the free Thue-Morse block language B(j)
  and R_j of L16064. If for unbounded k all length-L factors of
  words in B(j) satisfy F, then no word there has an infinite
  integer follower starting above one. If for unbounded k all such
  factors have empty windows the exclusion holds on each fixed
  (1/d)Z with d positive odd. In either case every nonzero real xi
  has ||xi(9/8)^n||>R_j for some n>=0 by L16064, with distance
  to the nearest integer. [map: base 9/8 and shortcut T]
status: proved
tier: 0
depends_on: [L16064]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16065_rational_followers_from_block_collisions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16065_rational_followers_from_block_collisions/_proof|_proof]]: Map each collision to a pair of integers. A determinant forces
one line, and counting fibers of a map on the digit box gives
a lower bound for the offset of its lattice generator.

[[theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence/_index|evidence/]]: Exact short collision census, unreduced generator examples,
fiber counts, and agreement of entrance and terminal offset
tests on selected words.

***

**For $k\ge6$, if no collision reaches the prescribed size, one
integral pair with multiplier below $72k$ accounts for all
collisions and has an offset bounded on both sides.**

## Statement

Let $k\ge1$, $L=2k-1$, $D=9^k-8^k$, $\lambda=9/8$, and
$\kappa=8^L/D$. Take a binary word $w$ of length $L$, starting
at index zero. Put
$$
 C(v)=\sum_{i<|v|}9^{|v|-1-i}8^iv_i,\qquad
 C_i=C(w_0\cdots w_{i-1}),\quad C_0=0,\qquad \sigma=C_L/9^L .
$$
Let $A_j=C(w_j\cdots w_{j+k-1})$ for $0\le j<k$.
A **collision** is a nonzero $b\in\{-8,\ldots,8\}^k$ with
$D\mid b\cdot A$. Write
$$
 J(b)=\sum_{j<k}b_j8^{k-1-j}9^j,\quad H(b)=\sum_{j<k}|b_j|,
 \quad N(b)=\sum_{j<k}b_j8^{k-1-j}C_j+8^{k-1}\frac{b\cdot A}{D}.
$$
The test $F(w)$ asks for a collision with $|J(b)|\ge9H(b)$.

Let $\Gamma$ consist of the integral pairs $(q,a)$ for which
$$
 Z_0=a,\qquad 8Z_{i+1}=9Z_i-qw_i\quad(0\le i<L)
$$
gives integers through $Z_L$. A **follower** is a pair in
$\Gamma$ with $q\ge1$. Write $\Xi=|a-q\sigma|$ and call
$\max(q,|a|)$ the height of the pair.

**(a) Common line.** Every collision gives
$(J(b),N(b))\in\Gamma$ with $J(b)\ne0$. For the collisions
with $16k|J(b)|<D$, if any, these pairs lie on one line
through zero. Let $(q,a)$ generate the intersection of this
line with $\Gamma$, with $q>0$. Each of these collisions satisfies
$$
 q\mid J(b),\qquad
 \sum_{j<k}b_j(Z_{j+k}-Z_j)=0,\qquad
 |J(b)|\Xi<q\kappa H(b).
$$
The generator can have even $q$ and a common factor.

**(b) Failure forces an offset interval.** For $k\ge6$ if
$F(w)$ fails, the generator in (a) exists, **every** collision
satisfies its size condition $16k|J|<D$, and
$$
 1\le q<72k,\qquad \Xi<8k\kappa,\qquad
 64(\lambda^k-1)^2\Xi+8qk+1>\frac{9^k q}{144k\gcd(q,D)} .
$$
In particular there is a follower in the following window.
$$
 1\le q<72k,\qquad
 \ell_k(q)<\Xi<8k\kappa,\qquad
 \ell_k(q)=\frac{9^k/(144k)-8qk-1}{64(\lambda^k-1)^2}.
$$
For $k\ge10$ every follower in the window satisfies
$a/q\notin[-2,1]$ and $\max(q,|a|)<8k\kappa+72k$.
A follower in the window need not imply failure of $F(w)$.

**(c) A sufficient condition for failure.** For every $k\ge1$,
any follower with $qL_k<a<U_k$ forces failure, where
$$
 L_k=1+\frac{(64/9)^k}{72},\qquad U_k=\frac{8^{2k}}{64D}.
$$

**(d) Application.** Fix $j\ge0$. Use the block language
$\mathcal B_j$ and radius $R_j$ of
[[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|L16064, which identifies the corresponding power question]].
Here $\mathcal B_j$ consists of all one-sided infinite words
obtained by $j$ substitutions $0\mapsto01$, $1\mapsto10$ on
an arbitrary binary word. For each $k$ take all length-$L$
factors, at any position in any word of $\mathcal B_j$.

- If every such factor passes $F$ for an unbounded set of $k$,
  no word in $\mathcal B_j$ has an infinite integer follower
  $M_0>1$, $8M_{n+1}=9M_n-w_n$.
- If every such factor has an empty window for an unbounded
  set of $k$, the same exclusion holds for followers with all
  $M_n\in d^{-1}\mathbb Z$ for each fixed odd integer $d\ge1$.
- Under either hypothesis every nonzero real $\xi$ satisfies
  $\|\xi(9/8)^n\|>R_j$ for some $n\ge0$, with distance to the
  nearest integer.

## What it says

At $k\ge10$, a lower bound of $8k\kappa+72k$ on the least
height of any follower outside $[-2,1]$ certifies the test
for that word. At $k\ge6$ it suffices to check the window
directly. One can use just the terminal residue of the last
numerator modulo $9^L$, as shown in Section 3 of the proof.

## What it does not give

There is no proof here that the test holds for unbounded $k$
on any one of the stated languages. The empty-window hypothesis
would have consequences even on the lattice $\frac15\mathbb Z$.
The lower endpoint can be negative for small $k$. The generator
in (a) is minimal on its line in $\Gamma$. Reducing the fraction
$a/q$ can destroy the integrality of later numerators.

## What was on file and what is new

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773(b) gives the forcing interval for integer starts]],
and its part (c) applies the collision test to unrestricted words.
[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777(b) compares exterior rational height with compact certificates]].
The new direction here goes from a failed collision test to
a specific rational follower, controlling the generator by a
determinant and a count of fibers. This comparison uses those
claims and the ledger, without asserting outside priority.

## Standing

Author-recorded by GPT-6. A working argument gave the collision
map, common line, and offset interval. A separate source reader
examined those arguments and the restricted language comparison.
That reader's model and isolation are unconfirmed. The GPT-6
card author derived the proof here, including the count with
$\gcd(q,D)$ and the implication for each fixed lattice.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** [[theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/_index|L16064 supplies the notation and the integer follower to power equivalence]]
in (d). That equivalence is used as stated. All finite estimates
are proved directly, including the rational extension of the
interval in L13773(b). L13777 provides context only.

## How to verify

In the [proof](_proof.md) check that the generator is taken in
the follower lattice, count the possible residues at each fixed
first coordinate, and compare the two different intervals.
The [evidence](evidence/_index.md) checks the lattice identities,
the generator examples, and finite offset windows.

## Roadmap

The sufficient window condition leaves the uniform exclusion
of small rational followers unresolved. No implication from
the unrestricted two-block exclusion back to the collision
test is asserted.
