---
name: theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_proof
desc: |
  At three a single prime power gives two independent bases.
  At primes of the difference the crossed heights cancel
  a logarithm. Separate the small primes before summing.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_proof

***

We prove [[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_index|L15912]]
with the inputs listed there. In parts 1 and 2, $S\ge3$ and
$D$ is prime to six, congruent to five or seven modulo eight.
Thus $D>1$ and every prime factor is at least five.
The [[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/_index|rational logarithm enclosures]]
justify the numerical comparisons below.

## 1. A single prime power

We use the rational case of
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud and Laurent, Theorem 3]].
For an odd prime $l\ge3$, take distinct primes $a,b$ different
from $l$, and positive integral exponents $i,j$. These bases are
multiplicatively independent units at $l$, with field parameter
and residue degree both one. Put $g$ equal to the least common
multiple of their orders modulo $l$. For $A\ge\ln\max(a,l)$ and
$B\ge\ln\max(b,l)$ the bound with $v_l(l)=1$ is
$$
 v_l(a^i-b^j)\le
 \frac{24lgAB}{(l-1)(\ln l)^4}
 \max\left\{\ln\big((i/B+j/A)\ln l\big)+0.4,\ 10\ln l\right\}^2.
 \tag{1}
$$
The constant ten is absorbed since $\ln l>1$.

For $D=p^e$, use $2^S-p^e=3^k$ and $l=3$. Here $g=2$,
$A=\ln 3$, and $B=\ln p$. Write $t=k/\ln p$. Since
$e\ln p<S\ln2$ and $S<2k$,
$$
 (S/B+e/A)\ln3<2t\ln6<4t.
$$
After division by $\ln p$, (1) gives
$$
 t\le\frac{72}{(\ln3)^3}
       \max\{\ln(4t)+0.4,10\ln3\}^2.
$$
At $t=6600$ the first entry is smaller than the second, and
$7200/\ln3<6600$. For $t\ge6600$ each squared entry divided by
$t$ decreases, since $\ln(4t)+0.4>2$. Thus $t<6600$ and the
constant entry wins throughout the remaining range. Hence
$t\le7200/\ln3$ and
$$
 e<2t\ln2\le14400\ln2/\ln3<9086.
$$
The residue of $D$ modulo eight excludes even $e$.

## 2. All prime factors

Let $k\ge1028$, $B_0=\ln(3k)+0.4$, and $z=\exp(B_0/10)$.
At $l=p\mid D$ take $a=2,b=3$, $i=S,j=k$, $A=B=\ln p$.
The crossed expression inside the logarithm is $S+k<3k$, so
$$
 v_p(D)\ln p\le\frac{24p g_p}{(p-1)\ln p}
                    \max\{B_0,10\ln p\}^2. \tag{2}
$$
To sum this, put $\Lambda=S\ln2-k\ln3$. By
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
$D=3^k(e^\Lambda-1)>3^k\Lambda>3^k2^{-53}k^{-79/19}$.
Consequently
$$
 \frac{\ln D}{k}>\ln3-\frac{53\ln2+(79/19)\ln k}{k}.
$$
The right side increases. At $k=1028,10946,2000000$ it exceeds
$1.030,1.091,1.0985$, respectively.

Let $E$ be the contribution to $\ln D$ from $p\le z$. Since
$g_p\le p-1$ it costs at most $24 B_0^2\sum_{5\le p\le z}p/\ln p$.
Below $z=5$ this is zero. Otherwise $k=z^{10}/(3e^{0.4})>2000000$
since $e^{0.4}<1.5$.

For $5\le z<7$ only five can contribute. Hence
$$
 E/k\le 24 B_0^2\frac{5}{k\ln5}.
$$
The upper bound decreases with $k$ since $B_0>2$. At $2000000$ use
$B_0<16.1$ and $\ln5>1.6$ to get less than $0.010$.
At $10^7$ use $B_0<18$ to get less than $0.0025$.

For $z\ge7$ the odd integers from five through $z$ have sum
$\lfloor(z+1)/2\rfloor^2-4\le z^2/3$ by completing the square.
Thus
$$
 E/k < \frac{24\cdot100\cdot4.5}{3\cdot1.6}
           \frac{(\ln z)^2}{z^8}
 \le 2250\frac{(\ln7)^2}{7^8}<0.002.
$$
Here $(\ln z)^2/z^8$ decreases and $\ln7<2$.

In all ranges $\ln D-E>ck$. For $p>z$, (2) costs at most
$2400 p g_p\ln p/(p-1)\le2400 p\ln p$.
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's upper bound]]
gives $\vartheta(P)=\sum_{p\le P}\ln p<1.001P$. Thus
$$
 ck<2400\sum_{p\mid D} p\ln p
 \le 2400\min\{P\vartheta(P),R\ln R,wP\ln P\}.
$$
Here $p\le R$ for each prime factor and the sum of their
logarithms is $\ln R$. If $g_p\le C p^b$, use $p/(p-1)\le5/4$ before summing instead.
This gives $ck<3000 C P^b\vartheta(P)<3003 C P^{1+b}$.

## 3. Cycle ranges

On positive integers or positive rationals of odd denominator,
$T$ halves even inputs and sends odd inputs to $(3x+1)/2$.
Parity is that of the reduced numerator. A cycle has an odd
site, since repeated halving cannot return a positive number.
Multiplication over one lap gives, with $X$ its least odd site,
$$
 \Lambda=\sum_{x\ {\rm odd\ in\ lap}}\ln(1+1/(3x))
          \in(0,k/(3X)). \tag{3}
$$
For a nontrivial integral cycle $X>1$, so $2^S$ is a product of
$k$ factors $3+1/x$ strictly between three and four.
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
gives $k\ge10\,781\,274$. Apply part 2 with
$1.095\cdot47^2>2402.4$ and $1.095\cdot2195>2400$.

If $X>2^{68}$ then (3) puts $(S,k)$ in the positive window
of [[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(iii)]]
at that floor, so $k\ge72\,057\,431\,991$. This exceeds both
$(47\cdot5700)^2$ and $2195\cdot2\,000\,000\cdot15$.
Use $\ln(2\,000\,000)<15$ and monotonicity of $R\ln R$.
For the separate lower bound on $k$ in (c), replace $5700$ by
$45\,000\,000$, $2\,000\,000$ by $64\,000\,000\,000\,000$,
and $15$ by $32$ in these comparisons. The latter lower bound
on $k$ is not inferred from the floor on $X$.

## 4. Why the additional height assumption would suffice

Use (H) only in this part. For any listed word with $D>0$,
composing $x\mapsto(3x+1)/2^{a_i}$ gives $(3^k x+N)/2^S$.
Its unique fixed point is $N/D$. Cutting at each other letter
gives the analogous formula there by uniqueness. Each value is
positive with numerator and denominator odd since only the first
summand of the rotated numerator is odd. Thus the formal steps
are genuine odd returns. Reduced denominators divide the preceding
odd denominator since dividing by the prescribed power of two
clears exactly the factors of two. Around the lap they all equal $q$.

Rotate to the minimum $X$. Equation (3) and L14700(a), even for
$S\ge2k$, give $X<2^{53}k^{98/19}/3$. Hence (H) implies
$$
 (4k)^{13}\le q\max(1,X)<q\,2^{53}k^{98/19}.
$$
This proves (d)'s lower bound. A least lap always has a primitive
gap word. Otherwise a shorter repeated affine map and its power
have the same unique fixed point, since the positive slope of
the shorter map differs from one.

If $q\le V$ for fixed $V\ge1$, then $k$ is bounded, including the
range below $k_0$. Also $x\ge1/V$ throughout, so
$S\le k\log_2(3+V)$ by the product identity. Only finitely many
lists remain and each fixes one value. For a fixed positive odd
offset $b$, dividing integer sites by $b$ preserves parity and
conjugates the shortcut with odd branch $(3x+b)/2$ to $T$ on
rationals of denominator dividing $b$. This proves finiteness
for each such offset. At offset one on positive integer cycles
$q=1$ contradicts the bound at every $k\ge10\,781\,274$ where
(H) applies. This last deduction needs no valuation estimate.
