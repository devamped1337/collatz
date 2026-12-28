---
name: theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_proof
desc: |
  Given the last letter, the value of the past is an affine image
  of an independent copy of itself. Comparing entropies before and
  after the image gives the information about the letter.
tags: []
sources: []
created: 2026-12-24T10:41:11Z
updated: 2026-12-24T10:41:11Z
---

# theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_proof

***

This proves
[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_index|L14689]].
Logarithms are binary, $\theta=\log3$ and $0\log0=0$. Let
$(Y',V')$ be the pair formed from $b_2,b_3,\ldots$ in place of
$b_1,b_2,\ldots$. It has the law of $(Y,V)$, it is independent of
$b_1$, and
$$
 (Y,V)=g_{b_1}(Y',V'),\qquad g_0(x)=x/2,\quad g_1(x)=(3x+1)/2 .    \tag{0}
$$
This follows from the series, in which a first letter one multiplies
the later terms by $3/2$ and adds $1/2$.

The positions of the ones among fair bits have independent gaps of
mass $2^{-a}$, $a\ge1$. If $S_j$ is the position of the $j$-th one,
the series is $\sum_{j\ge1}3^{j-1}2^{-S_j}$. So $Y$ has the law of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].

## 1. The real place

By L13786, $Y$ has a density $f$ on $x>0$ with
$f(x)\asymp(1+x)^{-2}$. So $f$ is bounded and $|\log f(x)|$ is at
most a constant plus $2\log(1+x)$, and
$$
 h=-\int_0^\infty f\log f\,dx
$$
is a finite number. By (0) the law of $Y$ given $b_1=0$ has density
$f_0(x)=2f(2x)$, and given $b_1=1$ it has density
$f_1(x)=\tfrac23f((2x-1)/3)$. An affine map of slope $c>0$ adds
$\log c$ to the differential entropy. The entropies of $f_0$ and
$f_1$ are therefore $h-1$ and $h+\theta-1$. Since
$f=\tfrac12(f_0+f_1)$ almost everywhere and all three entropies are
finite,
$$
 I(b_1;Y)=\sum_e\tfrac12\int f_e\log\frac{f_e}f\,dx
         =h-\tfrac12(h-1)-\tfrac12(h+\theta-1)=1-\theta/2 .        \tag{1.1}
$$
Hence $H(b_1\mid Y)=\theta/2$.

## 2. More letters

Let $W$ be $Y$ or $V$, and let $W^{(i)}$ be the same value formed
from $b_{i+1},b_{i+2},\ldots$. By (0) applied $i-1$ times,
$W=g_{b_1}\circ\cdots\circ g_{b_{i-1}}(W^{(i-1)})$. The maps are
injective. So, given $b_1,\ldots,b_{i-1}$, the values $W$ and
$W^{(i-1)}$ determine each other. The pair $(b_i,W^{(i-1)})$ is
independent of $b_1,\ldots,b_{i-1}$ and has the law of $(b_1,W)$.
Thus
$$
 H(b_i\mid W,b_1,\ldots,b_{i-1})
   =H(b_i\mid W^{(i-1)},b_1,\ldots,b_{i-1})
   =H(b_1\mid W).
$$
The chain rule gives
$$
 H(b_1,\ldots,b_n\mid W)=n\,H(b_1\mid W).                          \tag{2.1}
$$
For $W=Y$ this and (1.1) prove (a).

## 3. The 3-adic share and the sum

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
codes a bit $a$ as $EO^a$. The number of letters $E$ before the
$j$-th $O$ is then $S_j$, so its root $Z$ is $V$. The fair bits are
stationary and ergodic with one $E$ per symbol, entropy rate $1$ and
frequency of ones $1/2$. Since $\theta<2$, that claim gives
$$
 \lim_{n\to\infty}\tfrac1nH(b_1,\ldots,b_n\mid V)=1-\theta/2 .
$$
By (2.1) the left side is $H(b_1\mid V)$. So
$I(b_1;V)=\theta/2$, and with (1.1) the two shares add up to $1$. By
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]] (b)
the bits are almost surely a function of $(Y,V)$, so
$I(b_1;(Y,V))=H(b_1)=1$. This proves (b).

## 4. Furstenberg entropy

Let $W$ be $Y$ or $V$ with law $\rho$. By (0) the law of $W$ given
$b_1=e$ is $g_e\rho$, and $\rho=\tfrac12(g_0\rho+g_1\rho)$. So
$$
 \sum_e\tfrac12\int\log\frac{dg_e\rho}{d\rho}\,dg_e\rho=I(b_1;W).
$$
The left side is the Furstenberg entropy of $\rho$. The slopes $1/2$
and $3/2$ have mean logarithm
$\tfrac12(-1)+\tfrac12(\theta-1)=\theta/2-1$, the negative of
$I(b_1;Y)$. The value for $V$ is $\theta/2$ by Section 3. By L14688
(d) the value for the joint law is $\log2=1$. This proves (c).
$\square$
