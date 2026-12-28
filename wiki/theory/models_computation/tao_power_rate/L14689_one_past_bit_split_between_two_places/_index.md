---
name: theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places
desc: |
  The real value of the past of the shortcut map reveals exactly
  1-(log_2 3)/2 bits per past letter. The 3-adic value reveals
  (log_2 3)/2 bits, so the two shares add up to the whole bit.
tags: []
sources: []
id: L14689
statement: |
  Take fair independent bits b_1,b_2,..., k_i=b_1+...+b_i, and
  let Y,V be the real and 3-adic values of
  sum_(i>=1) b_i 3^(k_i-1)/2^i. Entropy H and mutual
  information I are in bits. Put theta=log_2 3.
  (a) For every n>=1, H(b_1..b_n | Y)=(theta/2)n.
  So I(b_1;Y)=1-theta/2.
  (b) I(b_1;V)=theta/2, by L15023. So the two shares add up:
  I(b_1;Y)+I(b_1;V)=1=I(b_1;(Y,V)), where the last value is
  that of L14688 (b).
  (c) With g_0(x)=x/2, g_1(x)=(3x+1)/2 chosen with probability
  1/2 each, the Furstenberg entropy in bits of the law of Y on
  R is 1-theta/2. This is the negative of the mean binary
  logarithm of the slope. The value for the law of V on Q_3 is
  theta/2. They add up to the value 1 for the joint law.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L14688, L15023]
created: 2026-12-24T10:41:11Z
updated: 2026-12-25T05:42:07Z
---

# theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_proof|_proof]]: Given the last letter, the value of the past is an affine image
of an independent copy of itself. Comparing entropies before and
after the image gives the information about the letter.

[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence/_index|evidence/]]: The entropy identity at the real place for step densities, and
the approach of the 3-adic share to its value.

***

**Each past letter of the shortcut map is worth one bit. The real
value of the past reveals $1-\tfrac12\log_23$ of it. The 3-adic
value reveals the other $\tfrac12\log_23$.**

## Statement

Take fair independent bits $b_1,b_2,\ldots$ and put
$k_i=b_1+\cdots+b_i$. Let $Y$ and $V$ be the values in $\mathbb R$
and in $\mathbb Z_3$ of
$$
 \sum_{i\ge1}b_i\,3^{k_i-1}2^{-i}.                                  \tag{1}
$$
Here $b_1$ is the most recent letter of the past. Entropy $H$ and
mutual information $I$ are in bits, and $\theta=\log_23$.

* **(a)** For every $n\ge1$,
  $$
   H(b_1,\ldots,b_n\mid Y)=(\theta/2)\,n .                          \tag{2}
  $$
  Hence $I(b_1;Y)=1-\theta/2$.
* **(b)** The 3-adic value has $I(b_1;V)=\theta/2$ by L15023, and
  the pair determines the letter by L14688 (b). So the two shares
  add up to the whole bit:
  $$
   I(b_1;Y)+I(b_1;V)=1=I(b_1;(Y,V)) .                               \tag{3}
  $$
* **(c)** Let $g_0(x)=x/2$ and $g_1(x)=(3x+1)/2$ be chosen with
  probability $1/2$ each. The Furstenberg entropy in bits of the law
  of $Y$ on $\mathbb R$ is $1-\theta/2$. This is minus the mean of
  $\log_2$ of the slope. With the value $\theta/2$ for the law of
  $V$ on $\mathbb Q_3$ it adds up to $1$, the value for the joint law
  in L14688 (d).

## What it says

Numerically $1-\theta/2=0.2075...$ and $\theta/2=0.7924...$. A
reader who knows only the real value of the past still lacks
$0.7924...$ bits for each past letter. A reader who knows only the
3-adic value lacks $0.2075...$ bits. The amounts missing add up to
one bit, and a reader with both values lacks nothing, by
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]].

The two amounts revealed are the mean contraction rates of the two
branches at the two places. The slope of a branch is $1/2$ or $3/2$.
The mean of $\log_2$ of its real absolute value is
$\theta/2-1$, and that of its 3-adic absolute value is $-\theta/2$.

## What it does not give

The average entropies in (a) do not describe the decision at one
given value. No statement is made about the real value read to
finitely many digits. The statement is about the fair law on pasts,
and it says nothing about the orbit of a single integer.

## What was on file and what is new

**The 3-adic share.** It is on file.
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
gives the rate of $H(b_1,\ldots,b_n\mid V)$ for every stationary law
of the bits as the mean of $(h-\theta p)_+$ over ergodic components,
with $h$ the entropy rate and $p$ the frequency of ones. The fair law
has $h=1$ and $p=1/2$, so the rate is $1-\theta/2$.
[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|L15046]],
with the collision growth in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]] (a),
gives it for the gap $g$ before the first one, in the form
$H(g\mid V)=\ln\tfrac43$ in natural units. So do
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_proof|equations (1), (2) and (12) in the proof of L1174]].
Reading the letters up to the first one takes two letters on
average, so this is twice $H(b_1\mid V)$.
[[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_index|L14556]] (2)
has the same rate for finite orbits. For a uniform start through
$2^m$ and $t\le m/(1-\theta/2)$, the exact integer site after $t$
steps leaves $(1-\theta/2)t+o(m)$ bits of the $t$ parities before it.
[[theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_index|L15093]] gives the entropy of that site up to $o(\log m)$. The start and
the pair of the site and its $t$ preceding parities determine each
other. So for fixed $\epsilon>0$ and $t\le(1-\epsilon)m/(1-\theta/2)$
what is left is $(1-\theta/2)t-\tfrac12\log_2(1+t)+o(\log m)$ bits.

**Finite 3-adic depth.** This is on file as well, and no clause
states it. Let $R_k(v)=3^k\Pr(V\equiv v\bmod3^k)$, let $m$ be Haar
probability on $\mathbb Z_3$ and $D_k=\int R_k\log_2R_k\,dm$. L15046
gives the increment $D_k-D_{k-1}$ as the excess of
$H(g\mid V\bmod3^k)$ over $\log_2\tfrac43$, and the identity
$H(g\mid V\bmod3^k)=2H(b_1\mid V\bmod3^k)$ is in its proof. So
$$
 H(b_1\mid V\bmod3^k)=1-\tfrac{\theta}2+\tfrac12(D_k-D_{k-1}).
$$
The excess over the limit sums to half the limit of $D_k$. By the
convergence in $L^{3/2}$ in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]] (b)
this limit is $\int R\log_2R\,dm$ with $R$ the density of $V$.
L1174 bounds the excess by $O_A(k^{-A})$ for every $A>0$.
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|L14048]]
gives finite relative entropy of the ternary limit for geometric
gaps of mean between $20/11$ and $19/4$, which covers the mean two of
the fair law. The library's card for
[[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|Leen (2026)]]
reports the same from that preprint's abstract. The preprint was not
read.

**Both places.**
[[theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_index|L14097]]
treats both places together at finite precision and finds an error
of order $1/U$ on the first letter from $U$ digits at each place.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
recovers a whole inverse path from its real limit alone, for a law
on the inverse paths at one positive integer. Those paths are a null
set of fair pasts, and for a fair past (2) shows that the real value
alone does not determine the letters.
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]]
gives the entropy of ternary digits of offsets at a fixed count of
ones and duration, under the Subspace Theorem. Under the same theorem
[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]] gives the entropy that remains for a word with a fixed count of
ones when its numerator modulo a power of three and its letters on a
bounded number of intervals are known. Neither uses the real value. The
research page
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|on the information of the offset law]]
bounds the information of the ternary digits.

New to the corpus are the share of the real value in (a), the fact
that the two shares add up to the whole bit, and the entropy at the
real place in (c). The step from (a) and the inputs to (b) is one
line.

**The search behind "new".** On 2026-12-24 the ledger
(`wiki/lemmas.md`), the theory and research pages, the library and
the parts of the paper, with the claims through L15049, were searched
for: conditional entropy, mutual information, relative entropy,
differential entropy, Furstenberg entropy, entropy increment,
Lyapunov exponent, entropy dimension, past letter, past bit, the
entropies $H(b_1\mid\cdot)$, $H(a_1\mid\cdot)$ and $H(g\mid\cdot)$,
the constants $1-\tfrac12\log_23$ and $1-\theta/2$ in their several
spellings, $2/\sqrt3$ and $\log(4/3)$, the decimals 0.2075, 0.7924
and 0.7925, and $R\log R$. The constant $1-\theta/2$ is on many pages
as the mean drift of the logarithm. The hits that bear on the
statement are the pages named above and the paper's theorem on the
entropy of the ternary record, which proves L15023. No page gives the
information that the real value carries about a fair past. The same
holds for the claims L15050 to L15093 (2026-12-25). No search of the
literature was made.

## Standing

Proved, tier 0, author-recorded. No review under
`docs/verification.md` is filed, and no Lean declaration covers the
claim.

- **The source.** The statement for one letter, the entropies in (c)
  and an argument for both are from a working text by a session of
  Claude Opus (versions 5.5 and 5.6). In that argument the real half
  assumed that $Y$ has a density whose logarithm is integrable.
- **Its reader.** A second reader, a separate session of Claude Opus
  (versions 5.5 and 5.6) in a fresh context, was charged to refute
  the working text and checked that argument.
- **Derived here.** The card's author, a further separate session of
  Claude Opus (versions 5.5 and 5.6), took no part in the working
  text or in its check. It derived the proof on the
  [[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_proof|proof page]],
  which also covers longer words. L13786 supplies the density, so the
  assumption of the working text does not appear there.
- **Read again before filing.** A further separate session of Claude
  Opus (versions 5.5 and 5.6), in a fresh context, rederived the
  steps at the real place, for longer words and in (c), and ran the
  3-adic part and the sample in the evidence, before the card was
  filed. That reading did not cover the use of L15023 in Section 3 of
  the proof or the test on step densities in the evidence. A separate
  session of Claude Opus (version 5.6), which wrote neither part,
  checked both. Neither reading is a review under the verification
  rules, and neither confers a tier.
- **Independence.** Every reader is a language model in its own
  context, and none is a human reader. The writer of the working
  text, the card's author and the readers are of one model family,
  in separate contexts.
- **Read once and not derived.** The proofs of L13786, L14688 and
  L15023 are not derived again here.

All three inputs are at tier 0. No published theorem is assumed
beyond those that the inputs use.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the density of $Y$ and its size $(1+x)^{-2}$, which makes
its differential entropy finite. It carries (a) and the real part of
(c).
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
supplies the 3-adic share.
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]] (b)
supplies the last equality of (3), and its clause (d) the entropy of
the joint law. Clause (a) uses neither of these two.

## How to verify

In the [proof](_proof.md) check the change of variables for the two
real branches, then that the words of Section 2 leave an independent
copy of the pair behind. The
[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence/_index|evidence program]]
tests the real identity on step densities and computes the approach
to the 3-adic share.

## Roadmap

Prove an identity at finite precision for the real value, read to
dyadic cells, beside the one that L15046 gives at 3-adic depth.
Evaluate or enclose $\int R\log_2R\,dm$.
