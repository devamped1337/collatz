---
name: theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_proof
desc: |
  Independent slot changes give a sum of fixed points of
  short words. Long runs locate the block boundaries or the
  two periods and bound the distance even after rotation.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_proof

***

We prove [[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|L15513]].
Use the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|fixed point and least period test of L15512]].

## Adding the changes

Take a block of length $L$ and weight $K$ with $s$ disjoint
slots. In slot $i$ prescribe a replacement with the same
length and weight as the substring it replaces. Choose
pairwise coprime integers $p_i\ge2$ with product $Q$.
Concatenate $Q$ blocks, making change $i$ in the blocks
numbered $0\bmod p_i$ from zero.

Write $x$ for the original block's fixed point, $x_i$ for
the fixed point when only change $i$ is used on this schedule,
and $x_W$ for the joint construction. Each replacement changes
the carry by an amount independent of the other replacements.
Indeed the starting position of its slot and the number of
ones strictly after the slot are fixed, and changing it does
not affect the weights of the other slots. The denominator
before reduction, $2^{LQ}-3^{KQ}$, is common to all these
words of full length. Since repetition keeps the fixed point,
$$
               x_W=(1-s)x+\sum_i x_i.
$$
The word for $x_i$ repeats every $p_i$ blocks. Also
$2^L-3^K$ divides $2^{Lp_i}-3^{Kp_i}$. It follows that
$$
 b(W)\mid\operatorname{lcm}_i |2^{Lp_i}-3^{Kp_i}|,
 \qquad \log b(W)\le L\log(3)\sum_i p_i .                       \tag{1}
$$
The argument covers both signs.

## Two run lengths for a mixed word

Put $h=k(B)$ and set $R_1=\ell+1$, $R_2=\ell+2$.
Use the block $B^m$ of length $L=m\ell$, with the last
$R_1+R_2$ copies divided in order into the two slots.
In slot $i$ replace $B^{R_i}$ by
$$
                        0\,1^{hR_i}\,0^{(\ell-h)R_i-1}.
$$
Both end letters are zero. Each new run of ones has length
greater than $\ell$, whereas every run in the unaltered
periodic word has length less than $\ell$. The two lengths
are distinct. Thus the starts of the runs of length $hR_i$
are precisely one residue class modulo $p_i L$ around the
circle. Any period preserves both sets of starts and is a
multiple of their two moduli. By coprimality the least period
is $Lp_1p_2$. The ratio of ones to total length stays $h/\ell$.

There are $p_1+p_2$ disjoint marked runs. Cutting for a
rotation can split at most one. In a single-letter alignment
to any power of $B$, each intact run requires a deletion or
substitution of a letter in it, or an insertion between two
of its letters. Otherwise it survives as a contiguous string
of ones in the target. These edits are distinct for distinct
runs, so $d_B\ge p_1+p_2-1$. Restoring the original slots by
substitutions costs at most
$\ell(R_1p_2+R_2p_1)$. These bounds give $d_B\asymp_B p_1$
and $n/d_B\asymp_B Lp_1$. Use (1) for the upper estimate
and the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|elementary lower bound of L15512]]
for the reverse estimate, since $d_B=o(n)$.
Also $d_B/\sqrt n\ll_B m^{-1/2}$. Consecutive integers
$p_1,p_1+1$ suffice.

## One long run for a constant word

Fix $B=0$ or $B=1$ and denote its opposite by $\bar B$.
Use $s$ slots, each normally $01$ and replaced by $10$.
Take the first $s$ odd primes as the $p_i$, with product
$Q$ and sum $J$. For $L\ge4s+10$ take the original block
$$
                 \bar B\,(01)^s\,\bar B\, B^{L-2s-2}.
$$
In every block the final run of $B$ is strictly longer than
all the other runs of $B$. Its two ends are fixed by the
opposite letters, including at the seam. Its starts force
any period to be a multiple of $L$. In block units that
period must preserve the active blocks of each slot, hence
be divisible by every $p_i$. Thus the word is primitive with
$$
                  n=LQ,\qquad d=(s+2)Q,\qquad
                  \log b\le (\log3)LJ.                           \tag{2}
$$
Let $s\to\infty$ and $L/s\to\infty$. The formula for the
fixed point gives the signs as the fraction of ones tends
to zero or one respectively.

For completeness, $p_i\ll i\log(2i)$ follows from the
central binomial coefficient. Every prime $p\le2a$ has
exponent at most $\lfloor\log_p(2a)\rfloor$ in
$\binom{2a}a$ by subtracting the factorial floor sums.
Consequently
$$
         \frac{4^a}{2a+1}\le\binom{2a}a\le(2a)^{\pi(2a)}.
$$
This gives $\pi(2a)\gg a/\log(2a)$, hence the bound on
$p_i$ by taking $a$ a sufficiently large multiple of
$i\log(2i)$ rounded up. In particular $J\ll s^2\log s$
and $\log Q\asymp s\log s$ as $s\to\infty$, using also
$p_i\ge i+1$. By (2),
$$
           \frac{d\log b}{n}\ll sJ
           \ll \frac{(\log d)^3}{(\log\log d)^2}.
$$
Take $L=\lceil sQ/J\rceil$. Then $L/s\to\infty$ and
$L\ge4s+10$ eventually. We have $\log n\asymp s\log s$,
$n\asymp sQ^2/J$, and
$$
      d+\log b\ll sQ\asymp\sqrt{nsJ}
                      \ll\frac{\sqrt n(\log n)^{3/2}}{\log\log n}.
$$
This gives both estimates on the same sequences.
