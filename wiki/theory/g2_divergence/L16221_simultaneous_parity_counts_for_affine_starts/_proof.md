---
name: theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_proof
desc: |
  Under the biased law for one slope, exclude distant
  competitors by a likelihood ratio and nearby competitors
  by a count of residues within short blocks.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_proof

[[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_index|..]]

***

For [[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_index|L16221]]
reveal the bits of $Z$ from the low end. Given the first
$t$ bits write $Z=Z_0+2^t V$, with $0\le Z_0<2^t$. Then
$$
 T^t z_v=d_v+a v3^{k_v} V,\qquad k_v=J_t(z_v),
$$
where $d_v$ is the value at $V=0$. This follows by induction,
since at every step the next parity changes with the new bit
and the earlier parities stay fixed. In particular the parity
word of each slope separately consists of independent fair
bits. At any one step every pair either agrees for both
choices of the next input bit or disagrees for both.

## The competing words

Write $M_v(t)=3^{J_t(z_v)}2^{-t}$ and put $P_v$ equal
to the law with density $M_v(n)$ relative to the uniform law.
Its density through $t$ bits is $M_v(t)$, since each new
factor is $1/2$ or $3/2$ with equal probability. Under $P_v$
the parity bits for $v$ are independent with probability
$3/4$ of one. At the mode $3n/4$ of this binomial law we
have $P_v(E_v)\ge1/(n+1)$. On $E_v$ the density is exactly
$M$, so the two laws conditioned on $E_v$ agree.

For a second slope $w$, let $D_t$ be the number of unequal
parity positions in the two words through depth $t$. Under
$P_v$ the process
$$
 \sqrt{M_w(t)/M_v(t)}\,(2/\sqrt3)^{D_t}
$$
has conditional mean equal to its preceding value. Indeed
at agreement nothing changes, and at disagreement the mean
factor from the square root is
$(3/4)/\sqrt3+\sqrt3/4=\sqrt3/2$. Thus the probability
under $P_v$ that some $w$ has $M_w(n)\ge M_v(n)$ and
$D_n\ge6b$ is at most
$$
                  2^b(\sqrt3/2)^{6b}=(27/32)^b.
$$

## Multiplicities inside a block

Split the first $600b$ steps into 200 blocks of length
$3b$. Fix one block, starting after $t$ steps. Given the
past, a word of $3b$ parities is equivalent to the residue
of the current site modulo $2^{3b}$. Indeed each new bit
of the site changes the next parity and no preceding one.

Call a collision of two equal block words bad if the two
slopes $a u3^{k_u}$ and $a w3^{k_w}$ at the beginning of
the block differ modulo $B$. For a pair whose difference
has valuation $h<b$ the fair conditional probability of
a collision is at most $2^{h-3b}$, by solving the linear
congruence in $V$. For each $u,h$ and each possible $k_w$
the congruence of slopes modulo $2^h$ leaves at most
$2^{b-h}$ choices of $w$ in $[B,2B)$. Hence under the
uniform law the conditional probability of any bad collision
is at most
$$
 \sum_{h=0}^{b-1} B(n+1)2^{b-h}2^{h-3b}
                           = b(n+1)2^{-b}.
$$
The conditional second moment of the density for this
block under the fair law is $(5/4)^{3b}$, since the
single-step second moment is $5/4$. Cauchy--Schwarz
therefore bounds the conditional probability of a bad
collision under $P_v$ by
$$
            \sqrt{b(n+1)(125/128)^b}.
$$
This bound is uniform in the past. Sum over all 200 blocks.

In the absence of bad collisions each block word occurs
at most $n+1$ times. Its slopes are all congruent modulo
$B$, and at a fixed past odd count this congruence fixes
the multiplier in $[B,2B)$ because $a3^{k_w}$ is odd.

## The list of equal counts

Outside the two exceptional events every slope matching
the final count for $v$ differs from its word in fewer
than $6b$ places. In some block at most a hundredth of
the bits differ. The number of words that close to the
given block is at most $2^{3bH_2(1/100)}\le2^{b/4}$,
where $H_2$ is binary entropy. To see the first bound,
assign independent probability $1/100$ to a change
at each position. Each word in the ball has probability
at least $2^{-3bH_2(1/100)}$. For the second,
$100^{300}<2^{25}99^{297}$.

Thus the list has at most $200(n+1)2^{b/4}$ members.
Conditioning on $E_v$ costs a factor of at most $n+1$
in the two exceptional probabilities, leaving exponential
decay. Sum the uniform probabilities of $E_v$ with the
list bound imposed, and divide by the list bound. This
gives the stated lower estimate.
