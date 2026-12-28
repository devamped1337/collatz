---
name: theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers
desc: |
  Sum linked powers of two in the odd-minus-even count
  through a dyadic threshold. A short initial range has
  a signed asymptotic below the square root scale under
  a convergent denominator condition. It gives no sign
  at the center. A separate negative partial sum leaves
  the full sign undecided at fixed scaled height.
tags: []
sources: []
id: L15894
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, J_t the number
  of odd departures before t, Z_t(x)=2^t T^t(x)/3^J_t(x),
  kappa=lim_(W to infinity) #{x:lim_t Z_t(x)<=W}/W,
  theta=log_2 3, gamma=1-theta/2, beta=2 gamma/theta.
  Then 0<=kappa<1. Put U(x)=(3x+2^v_2(x))/2 and
  s_j(y)=sum_(U^j(x)=y)(-1)^(x+1). For integers m,b>=0,
  n=m+b, X=2^n/3^m, 0<=R<=n integral let F(R) be
  [floor(X) odd] minus the sum of s_(m-d)(2^(b+d-r) u)
  over integers 1<=d<=m, 1<=r<=min(R,b+d) with
  u=floor(2^r/3^d) odd and 2^r mod 3^d < 3^(d-1).
  Then F(n)=sum_(U^m(x)<=2^b)(-1)^(x+1). As m tends
  to infinity with a=(m-b)/sqrt m bounded,
  F(n)/X=(1-kappa)exp(-a^2/4)/(2 sqrt(pi m))+o(m^(-1/2)).
  Uniformly for bounded a and c=R/sqrt m,
  F(R)/X=(1-kappa)(exp(-a^2/4)-exp(-(a-beta c)^2/4))
  /(2 sqrt(pi m))+o(m^(-1/2)). For bounded a, R>=1,
  R=o(sqrt m) and R q(R)/sqrt m tending to infinity,
  q(R) the largest convergent denominator of theta at
  most R, F(R)/X=-(1-kappa) beta a exp(-a^2/4) R
  /(4 sqrt(pi) m)+o(R/m). Separately as Y tends to
  infinity with Y<=X<2Y, m>=log_2(2Y)/gamma and
  p=floor((log_2 Y)/gamma), uniformly F(n-p)/X=
  -(1-kappa+o(1))/sqrt(2 pi p) and F(n)/X=o(p^(-1/2)).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13897, L14150, L15862, L15866]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/_proof|_proof]]: Express a partial sum as the difference of two unsigned
crossing counts. At a small starting height, sum late
crossings by disjoint intervals and a rational mesh.
The difference of the binomial kernels then resolves
a window shorter than the square root of the date.

[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence/_index|evidence/]]: Compare the signed deletions computed by inversion
with both the signed shortcut counts and the difference
of unsigned counts. Check three sign reversals.

***

**The first powers of two in a signed count can have the
opposite sign to the full count. A short range already
shows this reversal on one side of the center.**

## Statement

On positive integers put $T(2u)=u$, $T(2u+1)=3u+2$ and
let $J_t(x)$ count odd departures before time $t$. Write
$\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$,
and $\beta=2\gamma/\theta$. Put
$$
 \begin{aligned}
 Z_t(x)&=2^t3^{-J_t(x)}T^t x,\qquad Q(x)=\lim_t Z_t(x),\\
 \kappa&=\lim_{W\to\infty}W^{-1}\#\{x\ge1:Q(x)\le W\}.
 \end{aligned}
$$
Allow $Q(x)=\infty$. We have $0\le\kappa<1$.
For integers $m,b\ge0$ put $n=m+b$, $X=2^n/3^m$ and
$$
 U(x)=\frac{3x+2^{v_2(x)}}2,\qquad
 s_j(y)=\sum_{U^j(x)=y}(-1)^{x+1}.
$$
For $d\ge1$ divide $2^r=3^d u_d(r)+v_d(r)$ with
$0\le v_d(r)<3^d$. For integers $0\le R\le n$ set
$$
 F_{m,b}(R)=[\lfloor X\rfloor\text{ odd}]
  -\sum_{d=1}^m
   \sum_{\substack{1\le r\le\min(R,b+d)\\
             u_d(r)\ {\rm odd},\ v_d(r)<3^{d-1}}}
        s_{m-d}(2^{b+d-r}u_d(r)).
$$
Write $F(R)=F_{m,b}(R)$. The full sum is
$F(n)=\sum_{U^m(x)\le2^b}(-1)^{x+1}$.

**Central range.** As $m\to\infty$ write
$a=(m-b)/\sqrt m$, $c=R/\sqrt m$. The first estimate
holds uniformly for bounded $a$, the second for bounded
$a,c$.
$$
 \begin{aligned}
 \frac{F(n)}X&=\frac{1-\kappa}{2\sqrt{\pi m}}e^{-a^2/4}
                       +o(m^{-1/2}),\\
 \frac{F(R)}X&=\frac{1-\kappa}{2\sqrt{\pi m}}
          \left(e^{-a^2/4}-e^{-(a-\beta c)^2/4}\right)
                       +o(m^{-1/2}).
 \end{aligned}                                                     \tag{1}
$$

**Short range.** For $R\ge1$ let $q=q(R)$ be the largest
denominator of a continued fraction convergent to $\theta$
at most $R$. For bounded $a$, $R=o(\sqrt m)$, and
$Rq/\sqrt m\to\infty$,
$$
      \frac{F(R)}X=-\frac{(1-\kappa)\beta a}{4\sqrt\pi}
                     e^{-a^2/4}\frac Rm+o(R/m).                    \tag{2}
$$

**A fixed number of omitted powers at each scale.**
As $Y\to\infty$ take $Y\le X<2Y$, $m\ge\log(2Y)/\gamma$,
and $p=\lfloor(\log Y)/\gamma\rfloor$. Uniformly,
$$
 \frac{F(n-p)}X=-\frac{1-\kappa+o(1)}{\sqrt{2\pi p}},
 \qquad
 \frac{F(n)}X=o(p^{-1/2}).                                         \tag{3}
$$
Here $p$ depends on $Y$ alone, with no upper bound on $m$.

## What it says

At each $r$ the single residue $2^r\bmod 3^m$ supplies
both the remainder test and the quotient digits needed for
the signed count. The initial powers correspond to the last
shortcut steps. In (1) suppose $a\to a_0$ and $c\to c_0>0$.
For $a_0>0$ and $c_0<2a_0/\beta$ the partial sum is
eventually negative while the full sum is positive.
For $c_0>2a_0/\beta$ the partial sum is eventually
positive. This includes all $a_0\le0$.

In (2) the partial sum has the opposite sign to $a$ for
$|a|$ bounded away from zero. One may take
$R=\lfloor\sqrt{m/\ln m}\rfloor$. Indeed if $p'/q$ is
the indicated convergent, then
$3^{-q}\ll|q\theta-p'|<1/R$ by the distinct integers
$3^q,2^{p'}$ and the next denominator. Thus $q\gg\ln R$.
At a convergent denominator $R$ itself, the conditions
are $R^2=o(m)$ and $m=o(R^4)$.

## What it does not give

The error in (2) is additive. It determines no sign at
$a=0$ or in general as $a\to0$. It also leaves out
shorter windows failing the denominator condition.
In (3) restoring the last $p$ powers cancels the leading
term. Neither estimate decides the sign of the full count
at a fixed scaled cutoff.

## What was on file and what is new

The relative comparison of
[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|L15866 (4)]]
is unsigned. It gives the central fraction at one date.
Here we take the sign of the starting parity and retain a
specified range of powers. Subtracting the errors in (1)
would lose the entire main term of (2). The proof instead
takes a difference of two binomial kernels after bounding
the later crossings at small log heights.

**The search behind "new".** On 2026-12-27 the ledger, related claim
pages, and research and library indexes were searched for
linked powers, signed heights, completed heights, partial
reversals, and binary levels. The comparison is internal.
No outside literature search or priority claim is made.

## Standing

Proved, tier 0. The statement and argument come from
working notes on binary cut positions. A separate GPT-6
reader, independent of the writers and the card author,
checked the working argument, including the short range.
The card author (GPT-6) derived the proof here. The use
of the initial parity split also for the late estimate
in (3) is the card author's argument. The named inputs
were read for their stated roles and taken at their
recorded standing. No verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives positive mass at one and tightness of the site at
the tilted minimum.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
removes a residue condition at step one and modulus three
for a fixed remaining site and odd count.
The unconditional reciprocal sum of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives finite completed height for each escaping start.
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862]]
supplies existence of $\kappa$, and
[[theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/_index|L15866 (4)]]
supplies the unsigned transition only for bounded
standardized displacement. All five inputs are tier 0.

## How to verify

Check the strict upper endpoint in (4) of the
[proof](_proof.md), the factor of two in (9), and the
mass of the strip in (10). In (13) sum the disjoint
lengths before estimating the grid error. The
[[theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence/_index|finite tests]]
compare inversion with forward counts at every cutoff,
including three sign reversals.

## Roadmap

The sign of the full count when $Y$ is fixed in (3)
would require a bound after the cancellation.
