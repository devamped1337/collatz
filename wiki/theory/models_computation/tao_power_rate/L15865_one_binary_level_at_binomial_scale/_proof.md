---
name: theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_proof
desc: |
  Group by site and odd count before the tilted
  minimum. Compare the resulting entrance law with
  the binomial law at one atom and sum the positive
  contributions after the minimum.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/_index|L15865]].
First remove the count before the minimum. The count that
remains has nonnegative weights, even at an exact threshold.

## 1. Two uses of the tilted minimum

The affine iteration gives
$$
 0\le Z_t(x)-x=\sum_{\substack{i<t\\T^ix\ {\rm odd}}}
       2^i3^{-J_{i+1}(x)}<2^t.
$$
Each parity word of length $l$ occurs once in
$2^l\le x<2^{l+1}$. Inductively, shifting a start by $2^i$
preserves the first $i$ parities and changes the next site by
$3^{J_i}$, which flips the next parity. Thus, outside an
exponentially small fraction of this block, $J_l\le11l/20$
by the binomial tail. On those good starts, for large $l$,
$$
  2^{l/128}T^l x\le 2^{l/128-l}3^{11l/20}(x+2^l)<2^{-l/10}x,
$$
since $(11/20)\theta-1+1/128<-1/10$.
As $T^i x\ge 2^{-i}x$, this implies $h(x)>l/10$ and
$2^{(h(x)+1)/128}T^{h(x)}x<(2x-1)/3$.

The even predecessor $2x$ always stops at $1+h(x)$.
The odd predecessor $y=(2x-1)/3$ exists at $x\equiv2\bmod3$.
It stops at $1+h(x)$ if $2^{(h(x)+1)/128}T^{h(x)}x<y$
and otherwise at zero, including equality. Write $I(x)$ for
the indicator that this odd predecessor exists and stops at zero.
It vanishes on good starts in every large block. For the common
successor $x$, the heights at date $i+1$ are $2Z_i(x)$ and
$2Z_i(x)/3$, respectively.

Let $\chi(x)=3[x\equiv2\bmod3]-1$. By (2) of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]], on the complete block
of length $2^l$, with step one, modulus three, and observation
time $p\ge l/200$, we have for every $D>0$
$$
 \sum_{y,j}\left|\sum_{\substack{2^l\le x<2^{l+1}\\
                   T^p x=y,\ J_p(x)=j}}\chi(x)\right|
                 \ll_D 2^l(1+l)^{-D}.                           \tag{5}
$$
Indeed take the residue-two slice of the joint law and multiply
by $3\cdot2^l$. From this label one knows $(T^ix,J_i(x))$
and $Z_i(x)$ at every $i\ge p$. If $p\le l/10$, one also
knows $h(x)=p+h(T^p x)$ on good starts. Using this formula
on the whole block costs at most the exceptional fraction
when taking normalized sums with bounded multipliers.

## 2. Error before the minimum

Set $\mathcal B f(v)=(f(v-1)+f(v+\theta-1))/2$ and
$e_i=P_{i+1}-\mathcal B P_i$. With $U=3\cdot2^v/2$ the
even predecessors cancel, leaving
$$
 e_i(v)=\frac1{2U}\sum_{\substack{h(x)>i\\ Z_i(x)\le U}}
                    \big(\chi(x)-3I(x)\big).
                                                                    \tag{6}
$$
In particular the whole expression vanishes for
$v<i/128+1-\theta$, since $h(x)\le128\log x$ and $x\le U$.
We claim for every $D>0$
$$
 |e_i(v)|\ll_D(1+i+|v|)^{-D},\qquad
 |R_0(v)|\ll_D(1+|v|)^{-D}.                                      \tag{7}
$$
It suffices to save arbitrary powers of $\log U$ at large
$U$ in (6). The $I$ term saves a power of $U$ by the block
estimate of §1, splitting at $\sqrt U$. The same argument
for $h(x)=0$ and an error of at most one in rounding $2^v$
give the assertion for $R_0$ when $v\ge0$. Both counts defining
$R_0$ vanish below zero.

If $i<(\log U)/40$, replace the conditions in (6) by $x\le U$.
On blocks meeting $[\sqrt U,U]$, all good starts have $h(x)>i$
for large $U$. The other cutoff loses at most $2^i+1$ starts
since $Z_i-x<2^i$. The normalized cost saves a power of $U$,
and $\chi$ sums to $O(1)$ on the full interval.

Otherwise take the complete blocks meeting $[\sqrt U,U]$,
keeping the height cutoff. The omitted contribution is
$O(U^{-1/2})$ and the completion above $U$ adds no starts.
Use $p=\lfloor l/100\rfloor\le i$ and the replacement for
$h$ in §1. The resulting multiplier of $\chi$ is constant
on labels. Apply (5) and sum the block sizes, whose total
is $O(U)$ with $l\asymp\log U$. This proves (7).

For $b_t(j)=2^{-t}\binom tj$, zero off $0\le j\le t$,
$$
 \mathcal B^t f(v)=\sum_j b_t(j)f(v-t+\theta j),\qquad
 R_n=\mathcal B^n R_0+\sum_{i<n}\mathcal B^{n-1-i}e_i .          \tag{8}
$$
Here $B_n=\mathcal B^n B_0$. Any translate costs at most
twice the sum of the suprema of the absolute value over unit
intervals with integer endpoints, taken half open. Thus (7)
summed in $i$ gives the absolute sum in (1).

The central binomial bound and successive ratios give
$b_t(j)\ll_D (1+t)^{-1/2}(1+|j-t/2|/\sqrt{1+t})^{-D}$.
For $t=n-1-i\ge n/2$ set $w=v-t+\theta j$. Use
$|v-\gamma n|\le |w|+\theta|j-t/2|+1+i$. Multiplying by
$(1+|v-\gamma n|/\sqrt N)^D$ costs at most the product of
the corresponding powers in the binomial bound and (7).
Take exponent $D+4$ in (7), then sum $(1+i+|w|)^{-4}$
using the spacing $\theta$ and sum in $i$. The $R_0$ term
has the same bound. For $t<n/2$ and large $n$, $1+i\asymp N$
and $|v-\gamma n|\le |w|+O(N)$, so (7) alone suffices.
This gives the pointwise part of (1).

## 3. Summing through a common phase

Periodizing a term $\mathcal B^t f$ in (8) averages the
periodization of $f$ over $s+j\theta$ with weights $b_t(j)$.
This tends uniformly in $s$ to its integral for every bounded
Riemann integrable periodic test. On nonconstant characters
the multiplier is $((1+e^{2\pi i m\theta})/2)^t\to0$ by
irrationality. Trigonometric approximation and continuous
upper and lower bounds give the assertion for intervals
with any endpoint convention and then for the test.
Each function periodized here is locally piecewise continuous
before periodization by local finiteness of the thresholds.
Equation (7) gives uniform tails, also summable over $i$.
Thus the constant in (1) is
$$
 K=\int_{\mathbb R} R_0(v)\,dv+\sum_{i\ge0}\int_{\mathbb R}e_i(v)\,dv .
$$
For $k<0$ and $0\le s<1$, $P_n(k+s)=0$. The sum of
$B_n(k+s)$ there is exponentially small, by the binomial
tail since $1/\theta>1/2$ and only $O(1+n)$ terms can occur.

The first line of (2) is exact by counting $x\le Y$.
Moreover $\sum_{i<n}L_i(s)=\sum_{k\ge0}D_n(k+s)$, since
$Z_i$ increases weakly and the crossing interval contains its
left endpoint only. For fixed $n$ the counts in $D_n$ use
at most $2^n+1$ starts at each threshold. Finally,
$$
 \sum_{k\ge0}(1-B_n(k+s))=
    \mathbb E(\lceil n-\theta X_n-s\rceil)_+
    =\gamma n-s+\tfrac12+o(1).
$$
Dropping the positive part costs exponentially little.
The rounding error is zero at a tie and its mean tends to
$1/2$ uniformly by the same rotation average. These bounds
give convergence of the series defining $U_n$ for each $n$
and the second line of (2).
Subtract at $p+n$ and $p$ to obtain the last. The two uniform
errors tend to zero even for unbounded lengths.

## 4. The lattice correction at a single level

Throughout $|u|\le A\sqrt{n\ln n}$,
$$
 \begin{aligned}
 R_n(v)/G_n(v)&=R(\xi)+o_A(1),\\
 R(\xi)&=\sum_{\ell\in\mathbb Z}\left(
  R_0(\theta(\xi+\ell))+
   \sum_{i\ge0}e_i(\theta(\xi+\ell)+i+1)\right).
 \end{aligned}                                                    \tag{9}
$$
The series is absolutely convergent with uniform bounds
on a period by (7). In (8) keep only $i\le n^{1/12}$ and
function arguments of magnitude at most $n^{1/12}$, making
the argument cut also for $R_0$. The loss is smaller than
any inverse power by (7), even after division by $G_n(v)$,
whose reciprocal is polynomially bounded on this range.
All remaining integers $j=-\xi+O(n^{1/12})$ are in the
binomial support at the corresponding date $t=n+O(n^{1/12})$
for large $n$. Stirling's formula gives $b_t(j)/G_n(v)=1+o_A(1)$
uniformly, since $j-t/2=-u/\theta+O(n^{1/12})$.
The absolute sums in (7) on the spaced arguments allow this
replacement and restoration of the omitted terms in (9).

## 5. Entrance at the minimum

Use the nonnegative array and its signed differences
$$
 \begin{aligned}
 \beta_{t,j}(z)&=\sum_{\substack{h(x)=t,\ J_t(x)=j\\ T^t x=z}}
                        1/Z_t(x),\qquad M_{0,j}=\beta_{0,j},\\
 M_{t+1,j}&=\beta_{t+1,j}-(\beta_{t,j}+\beta_{t,j-1})/2 .
 \end{aligned}
$$
Extend both by zero outside $0\le j\le t$ at date $t$.
All sums for a given $t$ are absolutely convergent, since
$h(x)=t$ on blocks $l>10t$ requires an exception to §1
for large $l$, and $1/Z_t\le2^{-l}$. For every $D>0$,
$$
 \begin{aligned}
 \beta_{t,j}(z)&=\sum_{i\le t,k}b_{t-i}(j-k) M_{i,k}(z),\\
 E_D(z)&=\sum_{i,k}(1+i)^D |M_{i,k}(z)|,\qquad
               \sum_z(1+\log z)^D E_D(z)<\infty .
 \end{aligned}                                                   \tag{10}
$$
The first formula follows by iteration. For the second, the
even branch cancels. By §1 the odd branch contributes exactly
$$
 M_{t+1,j}(z)=\sum_{\substack{h(x)=t,\ T^t x=z\\J_t(x)=j-1}}
                   \frac{\chi(x)-3I(x)}{2Z_t(x)} .
$$
We have $t\le128(l+1)$ on a contributing block. The factor
$(1+\log z)^D$ costs $O_D((1+l+t)^D)$ since $T^t x\le2^t x$.
The blocks $l>10t$ thus give an exponentially small tail,
including convergence of all moments at $t=0$.
On remaining blocks $l\asymp t$ for large $t$. Take
$p=\lfloor l/100\rfloor$ in (5), discard $I$, and replace
$h(x)$ by $p+h(T^p x)$. The errors are exponentially small
per block even in absolute sum over $j,z$, by §1 and
$1/Z_t\le2^{-l}$. The weight and the output pair are constant
within each observed label. The triangle inequality followed
by (5) therefore saves every power of $1+l$ even after taking
absolute values separately for each output pair. Summing
with exponent large compared with $D$ proves (10).

Write $\bar\beta_t=\sum_j\beta_{t,j}$. Then
$\beta=\sum_{i,k}M_{i,k}$ is nonnegative, and
$\|\bar\beta_t-\beta\|_1\ll_D(1+t)^{-D}$ for every $D$.
Moreover
$$
            \sum_{j,z}|\beta_{t,j}(z)-b_t(j)\beta(z)|=o(1).     \tag{11}
$$
Indeed first truncate (10) at a fixed $i$ cutoff. For fixed
$i,k$, the first norm of $b_{t-i}(\cdot-k)-b_t$ tends to zero.
The latter law is an average of shifts of $b_{t-i}$ by at
most $i$, and a unit shift costs twice its maximum by
unimodality. The omitted differences cost at most twice
the absolute tail in (10).

## 6. The limit of the discounted masses

For $r\ge0$ put
$$
 K_r(z,s)=z\sum_{k\in\mathbb Z}2^{-k-s}[Z_r(z)\le2^{k+s}]
          =d_r(z)2^{1-\{s-\log Z_r(z)\}}.
$$
The multiplier is two at equality. On the group of date $t$,
count $j$, and site $z$ in §5 we have
$Z_{t+r}(x)=2^t3^{-j}Z_r(z)$. Hence
$$
 U_n(s)=\sum_{t=0}^n\sum_{j,z}
                 \beta_{t,j}(z)K_{n-t}(z,s+j\theta).            \tag{12}
$$
Indeed the original $Z_n(x)$ is at least one, so the sum
over all integer levels is valid before shifting the index
by $t$. The integral of $K_r$ over one period is $d_r(z)/\ln2$.
Since $d_r\le1$, replacing $\bar\beta_t$ by $\beta$ in the
integral costs $O(1)$ in total by §5. Thus
$$
           \int_0^1 U_n(s)\,ds=(\ln2)^{-1}\sum_{r=0}^n a_r+O(1).
$$
By [[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|L15862, §1 (5)]], the phase integral of
$L_i$ tends to $\gamma(1-\kappa)$. Integrate (2) and divide
by $n$ to obtain $n^{-1}\sum_{r=0}^n a_r\to c\kappa$.
The $a_r$ decrease weakly since each $d_r$ does.
This proves (3) without assuming any bound on $\Theta$.

## 7. Relative error in an entrance atom

For any fixed $A_0>0$, large enough $D$ depending on $A_0$,
and $|j-t/2|\le A_0\sqrt{t\ln t}$ at sufficiently large $t$,
$$
 \left|\frac{\beta_{t,j}(z)}{b_t(j)}-\beta(z)\right|
 \ll_{A_0}\sqrt{\frac{\ln t}t}\sqrt{\beta(z)E_D(z)}
              +\frac{\ln t}t E_D(z).                            \tag{13}
$$
To see the gain from positivity, set $b=j-t/2$ and
$V(z)=\sum_{i,k}(2k-i)M_{i,k}(z)$. With falling factorials,
for $i\le t^{1/12}$ and $0\le k\le i$,
$$
 \frac{b_{t-i}(j-k)}{b_t(j)}
 =\frac{2^i(j)_k(t-j)_{i-k}}{(t)_i}
 =1+\frac{2b}t(2k-i)+
   O_{A_0}\!\left(\frac{(1+i)^2}t(1+b^2/t)\right).
$$
In the numerator the normalized factors are $1\pm2b/t+O(i/t)$,
and the denominator contributes $1+O(i^2/t)$. Products of
two or more deviations cost $O((i|b|/t+i^2/t)^2)$.
For larger $i$ use $1/b_t(j)\ll_{A_0}t^{C(A_0)}$ by
Stirling. Their total cost, including the absent $i>t$ in
the constant and linear terms, is $O(E_D(z)/t)$ by taking
$D>12(C(A_0)+2)+2$ in (10). Thus the ratio in (13) before
subtracting $\beta(z)$ equals
$$
 \beta(z)+(2b/t)V(z)+O_{A_0}((1+b^2/t)E_D(z)/t).
$$
Test at $b$ nearest each of $\pm\sqrt t$ on the allowed
lattice. Nonnegativity gives
$|V(z)|\ll_{A_0}\sqrt t\,\beta(z)+E_D(z)/\sqrt t$ at every
large $t$. For positive $\beta(z)$ take $t$ comparable to
$E_D(z)/\beta(z)\ge1$, respecting the fixed lower cutoff.
For zero $\beta(z)$ let $t$ tend to infinity. Hence
$|V(z)|\ll_{A_0}\sqrt{\beta(z)E_D(z)}$, giving (13).

## 8. A positive contribution from each age

Put $t=n-r$ and $a=(v-t-\log Z_r(z))/\theta$.
The exact contribution of $r,z$ to $C_n(v)$ for $0\le r\le n$ is
$$
        d_r(z)\sum_{j:\ a+j\ge0}3^{-a-j}\beta_{t,j}(z).         \tag{14}
$$
Indeed $Z_n(x)\le2^v$ means $a+j\ge0$, and
$Z_t(x)/2^v=d_r(z)3^{-a-j}$. Since
$a=\xi-\log_3 T^rz+J_r(z)$, summing the geometric weights
over all integers $j\ge-a$ gives
$\psi(\xi-\log_3 T^rz)$ where $\psi(x)=\tfrac32\,3^{-\{x\}}$.
Its value at a tie is $3/2$.

For any fixed finite set of pairs $(r,z)$, their contribution
divided by $G_n(v)$ is, uniformly on $|u|\le A\sqrt{n\ln n}$,
$$
       \sum_{r,z} d_r(z)\beta(z)\psi(\xi-\log_3 T^rz)+o_A(1).
$$
Indeed truncate $a+j$ at $n^{1/12}$ at exponentially small
cost in that cutoff by (10), apply (13) and the Stirling
comparison of §4, and restore the geometric tail. Since
$\psi\ge1/2$, when $\Theta=\infty$ arbitrarily large finite
subtotals give divergence uniformly by positivity and (9).

## 9. The full sum on the shorter window

Suppose $-A\sqrt n\le u\le A\sqrt{n\ln n}$. Put
$$
 \begin{aligned}
 w&=\frac{\sqrt n}{1+u_+/\sqrt n},\qquad
 m=\lfloor w\rfloor,\qquad A_j=\sum_{r=0}^j a_r,\\
 H(r)&=\exp\!\left(-\frac{2((u+\gamma r)^2-u^2)}{\theta^2 n}\right),\\
 J(\xi)&=\sum_{r\ge0,z}H(r)\beta(z)d_r(z)\psi(\xi-\log_3 T^rz).
 \end{aligned}
$$
Without assuming $\Theta<\infty$ we obtain
$$
       F_n(v)/G_n(v)=R(\xi)+J(\xi)+O_A(n^{-1/3}A_m)+o_A(1).
                                                                    \tag{15}
$$
Here $H$ is bounded below by a positive constant on $[0,w]$
and is $O_A(\exp(-c_1 r/w))$ for some $c_1>0$. For
$u\ge\sqrt n$ use the linear term of the exponent and for
smaller $u$ use the quadratic term with $w\asymp\sqrt n$.
Thus $\sum H(r)\asymp_A w$ and
$\sum H(r)a_r\asymp_A A_m$ by monotonicity of $a_r$ on
consecutive blocks of length $m+1$.

In (14) keep
$$
 \log z,\quad -\log d_r(z),\quad a+j\le n^{1/12},\qquad
                      r\le A_1\sqrt{n\ln n}.                    \tag{16}
$$
The first three cuts cost less than any inverse power after
division by $G_n(v)$ by the log moments in (10), the discount,
and the geometric weight, respectively. Indeed each
$\bar\beta_t$ is dominated by $E_D$ and there are only $n+1$
ages. After these cuts
$$
             j-t/2=-(u+\gamma r)/\theta+O(n^{1/12}).
$$
For $r>A_1\sqrt{n\ln n}$ truncate the convolution (10) at
$i\le n^{1/12}$ using its arbitrary moments. Then the
binomial displacement $|j-k-(t-i)/2|$ is at least a constant
times $r$ for large enough $A_1$. Summing the binomial tail
costs $O(\exp(-c_2r^2/n))$ per age times the total absolute
mass in (10), for some $c_2>0$. Choose $A_1$ depending on
$A$ so this is negligible even summed and divided by $G_n(v)$.

On (16), $t\sim n$ and Stirling gives
$$
            b_t(j)/G_n(v)=H(r)(1+O_A(n^{-1/3})).
$$
Replacing the displacement costs $O_A(n^{-5/12}\sqrt{\ln n})$
in the exponent and changing $t$ to $n$ costs
$O_A(n^{-1/2}(\ln n)^{3/2})$. The fourth order remainder is
$O_A(n^{-1}\ln^2 n)$ and the prefactor ratio differs from one
by $O_A(\sqrt{\ln n/n})$. Use (13) with $A_0$ large enough
for (16). Summing its errors with weights $H(r)d_r(z)$
and using the bounded geometric sum and Cauchy–Schwarz costs
$$
 \ll_A \sqrt{\frac{\ln n}n}\sqrt{A_m w\sum_z E_D(z)}
                     +\frac{\ln n}n w\sum_z E_D(z).
$$
The first term is $O_A(n^{-1/4}\sqrt{A_m\ln n})$. This is
$o_A(1)$ for $A_m\le n^{1/4}$ and $O_A(n^{-1/3}A_m)$ otherwise.
The second term is $o_A(1)$. The relative Stirling error on
the main term costs $O_A(n^{-1/3}A_m)$. Restoring the cuts in
$J$ costs $o_A(1)$ by the same moment and geometric bounds
and the Gaussian decay of $H$ beyond $A_1\sqrt{n\ln n}$,
enlarging $A_1$ if necessary. Equations (9) and (14) give (15).

When $\Theta<\infty$ the error tends to zero. On each fixed
finite set of ages $H(r)\to1$ uniformly in the stated range,
and the remaining sum is dominated by a constant times the
tail of $\sum a_r$. Thus (4) holds with the bounded profile
$$
       F(\xi)=R(\xi)+\sum_{r\ge0,z}
                      \beta(z)d_r(z)\psi(\xi-\log_3 T^rz).
$$
Together with (3) and §8 this gives the single-level test.
