---
name: theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/entry_bound
desc: |
  Sum conditional digit errors over all observation times
  for each gap list before summing over counts. This gives
  one numerical constant for the centered entries at every
  depth.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/entry_bound

***

For the [[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|finite programs]]
we need the following estimate. Let $0\le f\le1$ with
$|f(x)-f(Tx)|\le1/(3x)$. For $q=3^r$ and $1\le i\le q$,
$$
 \left|\lim_{R\to\infty}\sum_{x\le R}
       \frac{f(x)}x(q{\bf1}_{x\equiv i\bmod q}-1)
                   -q\frac{f(i)}i\right|\le10^6(1+r).           \tag{1}
$$
We give the fair-gap calculation from `paper/parts/p07_machinery/ternary_digits.tex`,
`eng_digit_split_budget`, `lem_digit_iteration`, and
`lem_index_digit` with explicit bounds. The sum over times
uses the exact weight of a gap list.

## 1. One conditional digit

Use logarithms to base two in this section. Take independent
gaps with $\Pr(g_i=l)=2^{-l}$ for $l\ge1$ and put
$$
 s_j=g_1+\cdots+g_j,\qquad
 Y_j=\sum_{i=1}^j3^{i-1}2^{-s_i}.
$$
For $h\ge1$ condition on $s_j$ and the residue of $Y_j$
modulo $3^{h-1}$. If $p$ is the conditional law of digit
$h$, counting from the lowest, define
$$
 I_h(j)=\mathbb E|p_0+\omega p_1+\omega^2p_2|^2,\qquad
                         \omega=\exp(2\pi{\rm i}/3).
$$
The squared modulus equals $(3/2)\sum_b(p_b-1/3)^2$.
Consequently the expected sum of absolute differences from
uniform is at most $\sqrt{2I_h(j)}$. The squared modulus is
at most $3\ln2$ times the entropy deficit $\log 3-H(p)$
in bits, by Taylor expansion of $x\log x$ at $1/3$ using
second derivative at least $1/\ln2$.

For $1\le u<\min(h,j)$ we have
$$
                    I_h(j)\le I_h(u)I_{h-u}(j-u).                \tag{2}
$$
Indeed $Y_j=Y_u+3^u2^{-s_u}Y'_{j-u}$ with the prime for the
independent second list. Condition on both durations and both
residues through digits $h-1$ and $h-u-1$ respectively. This
determines the original conditioning data and the carry.
The next digit is the sum of two independent conditional digits
up to that carry and a unit multiplying the second digit.
The squared character therefore factors. The two squared
moduli depend on separate lists since multiplication by a
unit preserves the modulus. Returning to the coarser
conditioning can only reduce its mean square by convexity.

For integers $w\ge1$ we claim
$$
                 \sum_{h\le12w} I_h(10w)\le80+5\log w.           \tag{3}
$$
Set $j=10w$, $s=s_j$, $\theta=\log3$,
$N=\max(12w,\lceil s/\theta\rceil)$, and
$C=\lfloor 2^sY_j/3^N\rfloor$. The data $s,C$ and the
lowest $N$ digits determine the integer $2^sY_j$ by division
with remainder. They recover the gaps. In
$\sum_{i=1}^j3^{i-1}2^{s-s_i}$ the binary valuation gives
the smallest remaining exponent, beginning with $s-s_j=0$.
Subtract the corresponding known summand and repeat.

We have $C\le Y_j$ and
$$
 \mathbb E\sqrt{Y_j}
 \le\sum_{i\ge1}3^{(i-1)/2}(2\sqrt2-1)^{-i}
 =(2\sqrt2-1-\sqrt3)^{-1}<11 .
$$
For any nonnegative integer variable $Z$, comparison with
probabilities proportional to $(1+l)^{-2}$ gives
$H(Z)\le1+2\mathbb E\log(1+Z)$ by Jensen's inequality,
since the normalizing sum is below two. With $\mathbb E s=20w$
and $1+C\le(1+\sqrt C)^2$ we obtain
$$
        H(s,C)\le2+2\log(1+20w)+4\log12\le28+2\log w.
$$
Also $\operatorname{Var}(s)=20w$, $\theta<8/5$, and
$L=20w-12\theta w\ge4w/5$. Using $(v-L)_+\le v^2/(4L)$,
$$
 \mathbb E(\theta N-s)\le\theta+\mathbb E(12\theta w-s)_+
                  \le\theta+20w/(4L)<8 .
$$

The entropy of the gap list is $\mathbb E s=20w$, since
its probability is $2^{-s}$. The entropy of the $N$ digits
conditional on $s$ is at least $20w-H(s,C)$ by recovery.
Given $s$, $N$ is fixed. Sum the successive conditional
entropy deficits up to $N$, then average. The result is at
most $H(s,C)+\mathbb E(\theta N-s)$ and it includes the
deficits of the first $12w$ positions. Multiply by $3\ln2$
and use $\ln2<7/10$ to get (3).

## 2. Summing over digit positions

Fix an excess $a\ge1$ and set $F_l=I_l(l-a)$ for $l>a$.
It decreases weakly by (2) with $u=1$. If $w>a$, then for
$11w<l\le12w$,
$$
 F_{12w}\le F_l\le I_l(10w) F_{l-10w}\le I_l(10w)F_w.
$$
Averaging and applying (3) gives
$F_{12w}\le(80+5\log_2 w)F_w/w$.

Write $D^*_{j,a}$ for the conditional sum of absolute
differences of digit $h=j+a$ from uniform given the duration
and lower digits. Put $D_{j,a}=\mathbb E D^*_{j,a}$.
Take $h\ge2^{16}$ with $w=\lfloor h/1728\rfloor>a$.
Use the last inequality at $w,12w,144w$, with
$w\ge(35/36)h/1728$ and $F_w\le1$. Thus
$$
 D_{j,a}\le\sqrt{2F_h}
   \le 2600(80+5\log_2 h)^{3/2} h^{-3/2}.
$$
Indeed the coefficient before rounding up is bounded by
$\sqrt2\cdot1728(36/35)^{3/2}$.
Put $J=2^{16}+1728r$. For $1\le a\le r$ summing over
$2^k\le h<2^{k+1}$ gives
$$
 \sum_{j\ge J}D_{j,a}
 \le\sum_{k\ge16}2600(85+5k)^{3/2}2^{-k/2}<100000.               \tag{4}
$$
The first term is below $22000$ and the ratio is below $3/4$.

## 3. The digit of an index

Take $0\le v<r$, $m=3^v$, and $x=mu+i$ on $2^t$ consecutive
indices $u$ starting at $u_0$, with $x>0$. Each parity word
occurs once by the binary bijection and oddness of $m$.
Let $j$ count its ones and $y=T^t x$. We bound the sum of
absolute differences between the joint law of
$(u\bmod3,y,j)$ and the product of a uniform trit with the
law of $(y,j)$.

The probability of $j<t/3$ is at most
$(3\cdot2^{1/3}/4)^t$ by averaging $2^{-j}$.
For a word with $j\ge t/3$ the endpoint is
$3^j2^{-t}x+Y_j$, using positions of ones from the end as
the cumulative gaps. The restricted law at count $j$ uses
the fair gap law weighted by
$$
             W_{t,j}=2^{s_j-t}{\bf1}_{s_j\le t}.
$$
Indeed the gap list has probability $2^{-s_j}$ and the
initial zeros supply the remaining factor. This is an
unnormalized law of total mass $\binom tj2^{-t}$.

Lift the residue $3^j2^{-t}i+Y_j$ modulo $3^{j+v}$ to the
unique integer $\widetilde y$ in
$$
       3^j2^{-t}(mu_0+i)+[0,3^{j+v}).
$$
It equals $y$ unless the offset has passed the right
endpoint. Since $0\le Y_j\le(3/2)^j-1$, such indices satisfy
$1-(u-u_0)/2^t\le2^{-j}\le2^{-t/3}$. Across all high counts
these have probability at most $2^{-t/3}+2^{-t}$.

The corresponding index
$$
       \widetilde u=
        \frac{2^t(\widetilde y-Y_j)-3^j i}{3^{j+v}}
$$
is integral on the support of the weight and equals $u$
when the lift is correct. The duration and lower $j+v$
digits determine the lift and weight. Given these data,
the next digit changes $\widetilde u\bmod3$ by a permutation
since its coefficient is $-2^t$. Thus the required distance
is bounded by
$$
 e_{t,v}=2(3\cdot2^{1/3}/4)^t+4(2^{-t/3}+2^{-t})
        +\sum_{t/3\le j\le t}\mathbb E[W_{t,j}D^*_{j,v+1}].
$$
The factor four restores the true pair in both the joint
law and the marginal. For each list $\sum_{t\ge j}W_{t,j}=2$.
Hence by (4),
$$
                       \sum_{t\ge3J}e_{t,v}\le200001.            \tag{5}
$$
Indeed these counts satisfy $j\ge J$, and the first two
terms together sum to less than one, by comparison with
$2(19/20)^t+8(4/5)^t$ for $t\ge100$.

## 4. Summing the harmonic weights

Through $2^{6J}$ remove $qf(i)/i$ in (1). Each of the two
nonnegative sums left, over later terms in the class and
over all sites for the centering, is bounded by $1+6J\ln2$
by the harmonic sum. This bounds their absolute difference.

For $X=2^k$, $k\ge6J$, take $t=\lfloor k/2\rfloor$.
Telescope $q{\bf1}_{x\equiv i\bmod q}-1$ over $v=0,\ldots,r-1$.
The term at $m=3^v$ is
$$
       m{\bf1}_{x\equiv i\bmod m}
                    (3{\bf1}_{x\equiv i\bmod3m}-1).
$$
On an initial subinterval of $(X,2X]$ write $x=mu+i$ in
the indicated progression. Its length in indices is at most
$X/m+1$. On a block of $2^t$ indices, the average
of $(3{\bf1}_{3\mid u}-1)f(T^t x)$ has absolute value
at most $3e_{t,v}/2$. Indeed use three times the test
$\mathbf1_{3\mid u} f(y)$ taking values in $[0,1]$ against
the difference of the two laws.
Replacing $f(T^t x)$ by $f(x)$ costs at most $2^t/(3X)$ per
value before multiplying by the trit factor of size at most
two.

Since $X+m\le(11/10)X$, summing full blocks and counting
the last incomplete block of fewer than $2^t$ indices
bounds the absolute sum including $m$, divided by $X$, by
$$
                       (33/20)e_{t,v}+3m2^t/X.
$$
Partial summation gives the same bound for the absolute
value of the sum with weight $1/x$. Each $t$ occurs twice
as $k$ runs from $6J$ onwards. The sum of $3m2^t/X$ is
$9m2^{-3J}<1$. Thus (5) bounds the cost per trit by
$(33/10)200001+1<660005$. The bounds hold on every partial
interval and are summable, so the limit exists. Adding the
initial cost gives
$$
           1+6J\ln2+660005r\le10^6(1+r),
$$
proving (1).
