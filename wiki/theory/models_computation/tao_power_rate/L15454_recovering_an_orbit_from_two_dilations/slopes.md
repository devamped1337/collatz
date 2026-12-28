---
name: theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/slopes
desc: |
  Control the variance in the multipliers by separating their
  characters according to conductor. The largest product instead
  comes from slopes agreeing through nearly all their binary digits.
  The same maximum formula holds for repeated splits of a finite list.
tags: []
sources: []
created: 2026-12-26T08:21:23Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/slopes

***

We prove the typical and maximal estimates of
[[theory/models_computation/tao_power_rate/L15454_recovering_an_orbit_from_two_dilations/_index|the dilation test]]. All experiments
here use fair bits. We use (1)–(9) of
[the joint survival proof](joint_survival.md) and
(15)–(25) of [the main proof](_proof.md).

## 1. The distance given a prefix

Assume first that $a$ misses one. Fix $h\ge0$, and for
odd $u$ and $s\ge1$ set
$$
 \begin{aligned}
 D_{h,s}(u)&=D_{h+s}(2^h u),\\
 P_{h,s}(u)&=\lim_{v\to\infty}\mathbb E_{u'}
     [|D_v(2^h u')|\mid u'\equiv u\bmod 2^s],\\
 V_{h,s}&=D_{h,s}-\xi_h,\qquad Z_{h,s}=P_{h,s}-d_h .
 \end{aligned}
$$
Here $u'$ is Haar odd. Each prefix leaves an integral
affine pair as in (19), possibly merged. Thus the limit
exists by (20). The two centered arrays are martingales
in the successive bits. For $P$ this follows by averaging
two child limits at each finite level. In particular
$P_{h,s}\ge|D_{h,s}|$, and both $V,Z$ have mean zero.

We need
$$
 \begin{aligned}
  \|V_{h,s}\|_2+\|Z_{h,s}\|_2&\ll_a\sqrt s,\\
  \|Z_{h,s}-V_{h,s}\|_2&\ll_{a,K}1\quad(s\le K(1+h)).
 \end{aligned}                                                 \tag{27}
$$
Write $N=|I|/(1+3^d)$ for the normalized intercept of
the current pair. Its square root has bounded mean uniformly
in $h,s$. To see this, start at (19) with upper site
$3^{d_0}$ times the lower plus $I_0$. Over $l=s-1$ more
steps let $j_1,j_2$ count odd departures of the original
upper and lower rows. Their current ratio of slopes is
$z=3^{d_0+j_1-j_2}$. Dividing the absolute intercept by
$1+z$ works even if $z<1$, since reversing the rows divides
both quantities by $z$. The contribution from $I_0$ is
at most
$$
              2^{-l}3^{j_2}|I_0|3^{-d_0}.
$$
Here $|I_0|3^{-d_0}$ is bounded by Section 2 of the main
proof. Each additional offset contributes at most its
own magnitude. The expected square root of a one-step
multiplier is $(1+\sqrt3)/(2\sqrt2)<1$ for either row.
The offsets start at zero with additions at most $1/2$,
so the square root bound follows by a geometric sum.

By (20), $0\le P_{h,s}-|D_{h,s}|\ll\sqrt{\ln(2+N)}$
has bounded second moment. Also $\mathbb E V_{h,s}^2\le s$
by bounded martingale increments. Since absolute value
is Lipschitz, the first line of (27) follows by centering.
When $s\le K(1+h)$, (22) gives a positive initial gap
of order $h$ for large $h$. The chance of a negative gap
is $O_{a,K}(e^{-c_{a,K}h})$ by the bounded step tail,
and the gap is deterministically $O_K(1+h)$ in modulus.
Thus the negative part has bounded second moment.
Centering $P-D$ gives the second line.

## 2. Individual character estimates

Use normalized counting measure on the odd units modulo
$2^s$ and write $\widehat f(\chi)=\mathbb E f\overline\chi$.
For a character of exact conductor $2^s$, $s\ge2$,
there are absolute $\delta_0>0$ and an integer $K_0$ with
$$
 \begin{aligned}
 |\widehat V_{h,s}(\chi)|&\ll 2^{-\delta_0s},\\
 |\widehat Z_{h,s}(\chi)|&\ll_a 2^{-\delta_0s}
                    \qquad(s\ge K_0(1+h)).
 \end{aligned}                                                 \tag{28}
$$
The same coefficient at any finer depth equals its value
at the conductor by the martingale property.

Put $k=\lceil s/2\rceil$, $l=s-k$, $u=b+2^k v$ with
$1\le b<2^k$ odd and $v$ uniform modulo $2^l$. Then
$$
     \chi(u)=\chi(b)\exp(2\pi i q b^{-1}v/2^l)
$$
for a common odd $q$. Indeed $w\mapsto1+2^kw$ sends
addition to multiplication modulo $2^s$, and $\chi$
is nontrivial at $1+2^{s-1}$. At time $h+k$ each row
has the form $3^A v+B$. For a given row $A$ ranges over
at most $k+1$ consecutive values. To compute the coefficient
of $V$, all earlier counts integrate to zero in $v$.
The added count in a row is $J_l(3^A v+B)$. The modulus
of its contribution for fixed $b$ is the modulus of
the additive coefficient of $J_l$ at
$q b^{-1}3^{-A}\bmod 2^l$. For fixed $A$ the multiplicity
of these frequencies as $b$ varies is at most two.
By Parseval the sum of squared moduli over $b$ is at most
$2(k+1)l^2$. Cauchy–Schwarz after averaging in $b$ gives
$O(l\sqrt{k+1}\,2^{-k/2})$ for each row.

For $Z$ discard the $b$ classes at depth $h+k$ with
$|D_{h,k}|>s/16$ or $N>2^{s/16}$. Their probability is
exponentially small in $s$ by the bounded step tail
and the square root bound, taking $K_0$ large since
$|\xi_h|\le1+h$. Their cost is still exponentially
small since $P_{h,s}\ll_a 1+h+s$. For this deterministic
bound use (20) and lift a residue by its least nonnegative
representative. The sites then have size $2^{O_a(1+h+s)}$.

In the remaining classes choose the lower row $y=3^A v+B$.
The higher is $3^d y+I$ for one of at most
$O((1+s)2^{s/5})$ states, since
$d\le s/16$ and $|I|\le(1+3^d)2^{s/16}$.
At fixed state the terminal distance $P_{h,s}$ is a single
function of $y\bmod 2^l$. Indeed this residue fixes the
following $l$ bits of both rows and hence the new gap and
relative intercept, independently of the lift. For each
occurring state the function is bounded on the entire
residue ring by the preceding bound, since $v\mapsto y$
is a permutation. The same Parseval calculation now sums
over states, choices of lower row, and $A$. After the square
root the cost is $O_a((1+s)^3 2^{s/10-k/2})$. This gives
(28) after decreasing $\delta_0$.

## 3. Averaging products over one unit

For independent Haar odd $c_1,\ldots,c_j$, $j\ge2$, we have
$$
 \left\|\mathbb E_u\prod_{i=1}^j Z_{h,s}(c_i u)\right\|_{L^2(c)}
                               \le (C_a\sqrt j)^j .             \tag{29}
$$
The squared norm is
$$
            \sum_{\chi_1\cdots\chi_j=1}
                 \prod_i|\widehat Z_{h,s}(\chi_i)|^2
$$
by averaging first over $u$ and then using orthogonality
in each $c_i$. At maximal conductor $2^l$ with
$l\ge K_0(1+h)$, choose one maximal index. Its character
is fixed by all others, so its squared factor is
$O_a(2^{-2\delta_0 l})$ by (28). For every other index
the squared masses through depth $l$ sum to $O_a(l)$
by (27) and the martingale identity. The total cost is
at most
$$
           C_a j\sum_{l\ge1} 2^{-2\delta_0 l}(C_a l)^{j-1}
                                \le(C'_a j)^j .
$$
For example compare with a shifted gamma integral.
This calculation works for any prescribed character
product. With $V$ in place of $Z$ it works at all
conductors by (28), since the constant coefficient is zero.

For the other terms project first to depth
$l_0=\min(s,K_0(1+h))$, allowing the boundary conductor
again in an upper bound. Expand each $Z$ there as
$V+(Z-V)$ and use the triangle inequality for the norms
of the averaged products. In a term with $k$ copies of
$V$, fix the characters on the other indices. The squared
sum on these $k$ indices has a prescribed product and is
at most $(C k)^k$ by the preceding argument, with bound
one if $k=0$. The remaining squared masses sum separately
to bounded constants by (27). Absorb the $2^j$ terms into
the constant of (29).

## 4. Typical tuples

For independent odd units $c_i$ at depth $t$ put
$$
    B_t(c)=\sum_{h<t}w_h\mathbb E_u
                         \prod_{i=1}^r P_{h,t-h}(c_i u).
$$
At fixed $r$, $\mathbb E_c B_t=\sum_{h<t}w_h d_h^r\to M_r$
and $\mathbb E_c|B_t-A_t^{|\cdot|}|\to0$. Indeed each
product with $P$ dominates the corresponding absolute gap
product. For fixed $h$ the expected difference is
$d_h^r-(\mathbb E_u|D_t(2^h u)|)^r$, by independence for
fixed $u$. This tends to zero, dominated after weighting
by $w_h d_h^r$. The omitted term is $2^{-t}|b_t|^r$.

Expand $P=d_h+Z$. Each term with one $Z$ vanishes on
averaging over $u$. Terms on distinct subsets of indices
are orthogonal in $c$ even after summation over $h$.
Indeed an index present in just one subset gives zero
on averaging over its own $c_i$. By the triangle inequality
over $h$ and (29),
$$
     \operatorname{Var}_c B_t
          \le\sum_{j=2}^r\binom rj(C_a^2 j)^j M_{r-j}^2 .
$$
For a miss $M_r^{1/r}\gg_a r$ by retaining $h=r$ in
(25) and using (22). Also $M_{r-j}\le M_r^{1-j/r}$
by Hölder. Dividing by $M_r^2$ gives
$\sum_{j=2}^r(C'_a/r)^j=O_a(r^{-2})$ as an upper bound.

Now use $t=t(C)$ from Section 3 of the main proof.
The actual slope law is within $o(1)$ in total variation
of the independent law on these residues. The two mean
absolute errors just proved and in (24) vanish at each
fixed $r$. Applying Chebyshev with threshold
$\epsilon M_r/2$ to $B_t$ proves
$$
   \limsup_{C\to\infty}
    \Pr_c\big(|W_r(c)/M_r-1|\ge\epsilon\big)
                  \ll_a\epsilon^{-2} r^{-2}
$$
for large $r$. No second moment comparison of the original
limits is used. For a visitor put $C_a=\max(1,\sup_h d_h)$.
Markov's inequality and (25) give limsup probability at
most $2^{-r}$ for $W_r(c)>(2C_a)^r$.

## 5. The largest product

Here $a$ can be any positive integer. We give the maximum
also for a repeated split. Start with one fixed finite list
$3^{a_j}u+b_j$ with nonnegative integral exponents and
integral shifts, and a specified nonconstant binary word.
Write $F_t(u)$ for its one-group width on the adjusted
counts in [the mark argument](marks.md), Section 3, and
$d_w=\lim_t\mathbb E F_t(U)$. Repeat the list at $u=c_i U$
for each of $r$ distinct multipliers. Write $W_{r,w}(c)$
for the limit of the expected product of widths. These
limits use only the fair argument of that section. The
word can be complemented independently in each group.
For an ordinary pair, $F_t=|D_t|$ and $d_w=M_1$.

For a single pair with any fixed exponents and shifts,
write $D_t$ here for its signed adjusted gap and
$d=\lim_t\mathbb E|D_t|$. From (1),
$$
       t^{-(r-1)/2}\mathbb E |D_t|^r
                \longrightarrow \frac{2\Gamma(1+r/2)}{\sqrt\pi}d .
                                                               \tag{30}
$$
Indeed the ordered coefficients sum to $2d$. Integrating
$z(z/2)^r$ against $e^{-z^2/4}/(2\sqrt\pi)$ on $z>0$
gives $\Gamma(1+r/2)/\sqrt\pi$. The survivor radius bound
with $p=1,j=r$ gives uniform integrability of this test
under the scaled laws. It also gives the bound $O(R)$
for the scaled moment in (30) at $t\ge R^2$ under (2).

For the one-group width condition at any fixed earlier
date $s$. A merger across colors forces zero forever.
With exactly the two color blocks present use (30) on
any opposite pair. On the remaining event there are at
least three blocks and no forbidden merger, so it costs
$O(s^{-3/2})$ by (3) on triples. A fixed opposite pair
bounds the width. Its restart has (2) with $R=O(1+s)$
on every prefix, by direct lifting. Thus the limsup
cost in (30) is $O(s^{-1/2})$. For $r=1$ the same
bound identifies the total limiting distance on the
two-block prefixes with $d_w$ up to $O(s^{-1/2})$.
Letting $s$ grow proves (30) with $F_t,d_w$.

Take $t=\lfloor\log_2 C\rfloor-\lceil\log_2(6r)\rceil$.
Select one fixed opposite pair in each group. For their
product $P_t$ the comparison (7) is uniform by Section 5
of the joint proof. Its $G_t$ with $p=r,j=1$ satisfies
$$
 G_t\le\sum_i\mathbb E\big[\mathbf1_{S_{i,t}}
             (t^{r/2}+t^{-1/2}R_{i,t}^{r+1})\big]
                              \ll t^{(r-1)/2}
$$
where $S_{i,t},R_{i,t}$ use only pair $i$. Each summand
is $t^{(r-1)/2}$ times its one-pair bound with $j=r$,
independent of the odd multiplier by Haar invariance.
Thus the limit of the pair product mean differs from
the date $t$ mean by $o(t^{(r-1)/2})$, also under any
weight bounded by one and known at $t$.

Apply this with the indicator that in each group exactly
the two desired blocks are present at $t$. On that event
the products of widths and selected gaps agree forever.
On the unresolved event $E$, with no forbidden merger
and at least three blocks in some group, the widths are
bounded by the selected gaps at every later date. By
the triple bound, Hölder, and (30) at order $2r$,
$$
 \mathbb E[\mathbf1_E P_t]
 \le\Pr(E)^{1/2}(\mathbb E P_t^2)^{1/2}
            \ll t^{-3/4}t^{r/2-1/4}=t^{r/2-1}.
$$
Use (7) again with weight $\mathbf1_E$. We obtain uniformly
$$
     W_{r,w}(c)=\mathbb E_U\prod_i F_t(c_iU)
                                      +o(t^{(r-1)/2}).
$$
Hölder bounds the finite mean by $\mathbb E F_t(U)^r$.
Equality holds for $c_i=1+6(i-1)2^t$, $1\le i\le r$.
These are admissible and give identical inputs modulo $2^t$.
This proves
$$
 \max_c W_{r,w}(c)=
 \left(\frac{2\Gamma(1+r/2)}{\sqrt\pi}d_w+o(1)\right)
                      (\log_2 C)^{(r-1)/2}.
$$

A split isolating one plain translate in a list of distinct
translates has $d_w>0$. Prescribe the common input modulo
$2^h$ to make that translate zero on a chosen integral lift.
Every other translate there is a fixed nonzero integer $y$.
It cannot hit zero and $J_h(y)\ge(h-\log_2|y|)/2$, since
odd steps at most double absolute value. At the restart
the count width is thus $\gg h$, with parameters in (2)
for $R=O(h)$. Select the row of least count among the
others. Its expected signed gap from the isolated
row stays at least $h/2-O(1)$. The expected amount by which
any other row drops below the selected one is $O(\sqrt h)$,
by (20) and its nonnegative initial difference, since the
intercepts have log size $O(h)$. Subtract the sum of these
deficits to bound the expected width below at all later
dates. Thus the positivity needs no mark hypothesis.
For the three translates $m-1,m,m+1$ with word $010$,
$d_w$ is independent of $m$ by translation invariance of
the one-group input.

## 6. A pair separated modulo four

Even different residues modulo four can give growth.
Take $a=2$, $r=2$, $c_1=1$, $c_2=3+2^t$ for $t\ge 10$.
Both slopes are prime to six and $D_t(c_2U)=D_t(3U)$.
With $U=5+2^{10}v$, direct iteration at date ten gives

| Input | Site | Odd count |
| --- | --- | --- |
| $U+1$ | $3^4v+1$ | $4$ |
| $U+2$ | $3^5v+2$ | $5$ |
| $3U+1$ | $3^4v+1$ | $3$ |
| $3U+2$ | $3^5v+2$ | $4$ |

The two signed gaps then agree through date $t$. In
the lower site $x=3^4v+1$ the upper is $3x-1$ with
one more odd departure. Its distance is at least one
by the initial signed gap. Thus (30) at order two
on this prefix alone contributes $\gg\sqrt t$ to the
absolute product. The uniform comparison at this $t$
with $C=3+2^t$ gives $W_2(c)\gg\sqrt t$.
