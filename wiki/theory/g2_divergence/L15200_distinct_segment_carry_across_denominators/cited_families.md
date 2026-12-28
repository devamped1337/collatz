---
name: theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/cited_families
desc: |
  The carry on the rational cycles of L13061 outgrows every fixed power
  of the logarithm of their height, and on the cycles of L725 it is
  above (ln H)^2/700. Both readings use results of those claims. They
  are comparisons and not part of the proof of the statement.
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/cited_families

***

This page reads two families of rational cycles from other claims as
segments of distinct states, in the notation of
[the claim](_index.md). It supports the comparison with earlier results
on the card. The [proof](_proof.md) of the claim does not use it.
Display (0.1) and Sections 3, 4 and 6, as cited here, are those of the
proof. What is used from those sections holds for every word of $n$
letters O and E with $K$ letters O and $2^n>3^K$. The cycle of the word
follows it (Section 3). If one phase has a reduced denominator prime to
6, all phases have that denominator (Section 4). If the word is
primitive, its $n$ phases are distinct (Section 6).

## The family of L13061

The cycles in the proof of
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061, which shows that the period of a rational cycle is bounded by no fixed power of the logarithm of its height]],
have a carry that exceeds every fixed power of $\ln H$ too. That claim
writes a cycle as a list of blocks, whose odd steps are followed by
the numbers of divisions $22$, $122$ or $1122$. Its words are made of
$n$ macros, each with 41 blocks, 17 of them equal to $1122$, and with
140 odd steps and 222 divisions in all. With $r=17n$ the number of
blocks $1122$, (0.1) gives for one lap
$$
 C=n\ln\frac{2^{222}}{3^{140}}>\frac{0.07}{17}\,r .
$$

**The states are distinct.** In the cyclic list of divisions each block
ends in $22$, so the number of letters 2 between two runs of letters 1
is even, and the ends of the blocks are the places at an even distance
after a run of letters 1, up to the next such run. So a rotation that
fixes the list carries blocks to blocks. The list of blocks is
primitive, so the rotation is trivial, and so is every rotation that
fixes the word in O and E, since it carries letters O to letters O.
The phases are distinct by the argument of Sections 3 and 6.

**The height.** The proof of L13061 has $14<z<58$ for the block states
$z=(x-1)/18$, with one denominator $d$ prime to 6. So $x$ has the
denominator $d$ as well, and by Section 4 all phases have it. At the
start of a block $y=x+1<1046$. A block has at most four odd steps, and
$(y+1)/2\le y$ at $y\ge1$, so every phase is below
$(3/2)^4\cdot1046<5296$ and $H<5296\,d$. The number $Y$ of L13061 is
$17a+5d$, with $a/d>11$ its least block state, so $Y>192\,d$ and
$H<28\,Y$. As $\ln28<4$, $\ln2<0.7$ and $\log_2Y>7$, this gives
$\ln H<0.7\log_2Y+4<2\log_2Y$. L13061 gives, for every $C_0>0$ and
$p>0$, a cycle of this kind with $r>C_0(\log_2Y)^p$. So
$C/(\ln H)^p$ is unbounded on these laps for every $p>0$. That
claim states no rate; one can be read off displays (5) and (6) of its
proof by letting the number of progressions grow.

## The family of L725

The words of
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725, which gives their primitivity and a bound for their denominators]],
have $C>(\ln H)^2/700$. Write $m\ge8$ for the parameter of that claim
and $d'=2m(m+1)$. Its word has $3d'$ odd steps, each followed by
divisions by 2 that number $A=5d'$ in all, in $d'$ blocks
$(2,1,2+b_{j+1}-b_j)$ with $b_j\in\{0,1\}$. After $i$ odd steps and
their divisions, $E_i$ in number, the next step sends $x$ to
$(3x+1)/2^{e_i}$, so one lap sends $x$ to
$(3^{3d'}x+\rho)/2^A$ with $\rho=\sum_i2^{E_i}3^{3d'-1-i}$. Its fixed
point is $\rho/\Delta$ with $\Delta=2^A-3^{3d'}$, and L725 has
$\Delta>0$. So the start is the positive number $\rho/\Delta$. Its
reduced denominator is the $q_w$ of L725, where
$295\,q_w<2^{10(2m+1)}$, and $q_w$ is prime to 6 as a divisor of
$\Delta$. Written in O and E the word has $A$ letters and is still
primitive, since a rotation that fixes it carries letters O to letters
O and so rotates the sequence of divisions. So the $A$ phases are
distinct by the argument of Sections 3 and 6, and, as in Section 4,
all have the denominator $q_w$. Read the cycle from a state after an
even one. Let $x_j$ be the phase at the start of block $j$. The block
gives
$x_{j+1}=(27x_j+29)/2^{5+b_{j+1}-b_j}$, so $u_j=2^{b_j}x_j$ satisfies
$u_{j+1}=(27u_j+29\cdot2^{b_j})/32\le(27u_j+58)/32$. At the largest
$u_j$ this gives $x_j\le u_j\le58/5$. The largest phases inside the
block are then at most $\tfrac12(3\cdot11.6+1)=17.9$, after the second
odd step $\tfrac12(3\cdot8.95+1)=13.925$, and after the third
$\tfrac12(3\cdot13.925+1)<22$. So $H<22q_w<2^{10(2m+1)}$ and
$\ln H<7(2m+1)$, while (0.1) gives
$C=d'\ln(32/27)>0.32\,m(m+1)$, because
$\ln(1+u)\ge u-u^2/2>0.16$ at $u=5/27$. Hence
$$
 \frac{(\ln H)^2}{700}<\frac{49(2m+1)^2}{700}
 =0.28\,m(m+1)+0.07<0.32\,m(m+1)<C .
$$

The
[[theory/g2_divergence/L15200_distinct_segment_carry_across_denominators/evidence/_index|exact evidence]]
follows one cycle of L13061 with two classes, and cycles of L725 at
small parameters, and checks these bounds on them.
