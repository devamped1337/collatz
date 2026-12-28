---
name: theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_proof
desc: |
  The rank construction has room for more active positions
  when one fixes the distances before estimating the code.
  A sharper integral estimate reduces the number of positions
  needed. Both ranges begin at the finite exclusion.
tags: []
sources: []
created: 2026-12-26T08:59:01Z
updated: 2026-12-26T08:59:01Z
---

# theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/_proof

***

We prove [L15499](_index.md) using
[the bound on words at fixed distances](code.md)
and [the bound for the logarithms](height.md).
Here $\log=\log_2$, $\theta=\log3$, and $\beta=1/65536$.
The rows use the corresponding rows A and B of (1).

| Row | Forbidden $X/M\le R$ | Phase cutoff $v$ | Exponent $D$ | Constant $e$ |
| --- | --- | --- | --- | --- |
| A | 3.12725 | 0.64490 | $98/19$ | 53 |
| B | 3.139 | 0.65031 | $5.1268$ | 61 |

## Height and full period

Suppose $q\le K^\beta$ and $X\le RM$. Let $a/u$ be
the mean of $v_2(3y+1)$ in lowest terms. Write
$H=\log K$, $B=\log u$. Multiplying the step ratios gives
$$
 0<\Delta=K(a/u-\theta)<K/(3M\ln2).
$$
If $u=1$, the mean is at least two, so $4\le3+1/M$
and $M\le1$. Distinct positive numerators give $K\le Rq$,
which fails for $K\ge4$. For $K=2,3$ we have $q=1$,
forcing the fixed site one. For $2\le u\le2^{2^{24}}$,
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(c1)]]
excludes $X/M\le3.83525$. The least lap is primitive,
since the affine map for a repeated shorter word has
positive slope different from one and cannot have a
nonfixed periodic point.

Thus $H\ge B>2^{24}$. Use
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
in row A and [(2)](height.md) in row B. They give
$$
      2^{-e}u^{1-D}<(a-u\theta)\ln2<\frac u{3M},
      \qquad 3M<2^e u^D.
$$
Set $t=\lceil\log_3(6qX+1)\rceil$. Hence
$\theta t<DB+\log q+66$ and $t<4H$. Also
$M\ge K/(Rq)\ge K^{1-\beta}/R$ from the numerators.

Use the [[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_proof|preliminary count and rank construction of L15485]].
We check the conditions for both new rows here.
The count groups starts by $\lfloor8\log(y/M)\rfloor$,
giving $K\le16\cdot2^t$ whenever $R<2^{7/4}$ and
$t/(3M\ln2)<1/8$. Both hold since the latter expression
is bounded by $4RH2^{-(1-\beta)H}/(3\ln2)$, decreasing
from below $1/8$ at $H=2^{24}$. Thus $H\le t+4$ and
$$
 (\theta-\beta)t<DB+67,\qquad
 \log M>(\theta-\beta)H-5\theta-5>1.5H .
$$
For the second bound use
$2^{\theta(t-1)}<6qX+1\le(6R+1)qM<32qM$.
In particular $\Delta<10^{-10}$.

## The code

In the rank proof keep the left end
$-\lceil10^{-6}u\rceil$ and all offsets from zero to
$\lfloor10^{-7}u\rfloor$. For $p=a/u-1$ we have
$$
 \begin{gathered}
 0.5849625<p<0.584963,\qquad
 0<v-p<2p-1-10^{-7},\qquad 2p-1+v-p<1-p,\\
 2^{1+v-1.1\cdot10^{-6}}>R,\qquad
 2^{1-1.1\cdot10^{-6}}/R>1/2.
 \end{gathered}
$$
These inequalities preserve the normalization in (5)
of L15485, the three groups of active phases, and the
induction from the largest offset with odd coefficient.
Indeed the normalized tolls are one or two, equal to
two for phases at least $v$, and the offset span is
shorter than $(2p-1-(v-p))u$. The even toll sums
on phases below $2p-1$ therefore still force unit tolls
through all offsets when the phase is below $v-p$. This
makes the second toll sum vanish in the longest group. At every rank the translation by an offset is
a bijection between the compatible indices. Thus the
proof gives uniqueness for sums of three normalized sites
including repeated offsets, without assuming $u=K$.

As in L15485 take a starting rank minimizing the number
$N$ of active positions in $t$ successive steps, and
keep one word per offset. A sum of three words recovers
the sum of the three terminal normalized sites modulo
$3^t$, hence exactly since it lies between one and
$6qX<3^t$. Thus the words have unique triple sums.
Put $b=\log(\lfloor10^{-7}u\rfloor+1)$ and
$V=v+10^{-8}$. Averaging gives
$$
                 B-24<b\le N\le(v+1/u)t<Vt.
$$
Mark pairs beginning at phases in $[0,v-p)$ when both
positions are in the window. The toll recurrence forbids
$10$, and the second phases are in $[p,v)$, so the pairs
are disjoint. By (7) of L15485 their count $P$ satisfies
$$
                  pt-1<N-P<pt+2 ,
$$
including a possible unpaired last position.

## The contradiction

We have $t>(B-24)/V>25\,700\,000$ and
$b>(\theta-\beta)t/D-38$. In particular
$$
 \begin{aligned}
 n&=N-2P>(2p-V)t-2>10^7,\\
 P&<(V-p)t+1<0.13n,\\
 0.416n+0.91P&=0.416(N-P)+0.494P<0.28t+2 .
 \end{aligned}
$$
Since $(\theta-\beta)/D>0.30$, this yields
$0.416n+0.91P+10\log(n+1)<b\le n+2P<2n$.

Write $\ell_2=2.18408$, $\ell_3=2.43587$. For $k=2,3$,
$\ell_k>a_k$ and $|2a_k-\ell_k|<1$, so
$$
 \begin{aligned}
 a_k n+\ell_k P
   &=(\ell_k-a_k)N+(2a_k-\ell_k)(N-P)\\
   &\le\big((\ell_k-a_k)V+(2a_k-\ell_k)p\big)t+2\\
   &<\left(\frac{k(\theta-\beta)}{D}-0.00004\right)t+2.
 \end{aligned}
$$
The [interval checks](evidence/_index.md) use the worse
endpoint for $p$ in each expression. Either alternative
of (1) would therefore give
$$
                    0.00004t<720+6\log(t+1).
$$
The reverse strict inequality holds at $25\,700\,000$,
and the left side increases faster thereafter.
This proves both rows.

Finally any nontrivial positive integer cycle of the
shortcut map gives a least lap of its odd sites with
$q=1$. A single odd site would satisfy $(2^A-3)M=1$
for integer period $A$, forcing the cycle $\{1,2\}$.
Thus row B gives the stated integer result.
