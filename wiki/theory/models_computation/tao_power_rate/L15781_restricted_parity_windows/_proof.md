---
name: theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_proof
desc: |
  A binary prefix and one odd step give an admissible
  class for strict arrivals. Place a common endpoint
  inside the scaled interval and test a list determined
  before the remaining bits are used.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_index|the simultaneous limit]].
Only the lower construction uses the prescribed residue
theorem. Write $\gamma=1-\theta/2>0$. Strict concavity of
$f$, positivity at $1/2$, and negativity at $1/\theta$
give $1/2<p_*<1/\theta$. The derivative of $c$ is
$\gamma/(1-\theta p)^2>0$, so $\psi$ is continuous on $K$.

## 1. Counts at the first contraction

Work first with uniform low bits of $X$. All probability
estimates use events on at most $n$ bits. The rest of $X$
can depend on those bits. For $x=X+d$, $0\le d<2^h$, put
$L_i(x)=i-\theta J_i(x)$. The affine formula is
$$
 \begin{aligned}
 T^t x&=2^{-L_t}X+B_t,\\
 B_t&=2^{-L_t}d+U_t,\qquad
 U_t=\frac13\sum_{\substack{0\le i<t\\ T^i x\ {\rm odd}}}
                  2^{L_i-L_t}.
 \end{aligned}                                                   \tag{2}
$$
An odd step adds $1/2$, then the subsequent slopes multiply
this by $2^{L_{i+1}-L_t}$. This gives (2).

At each step, once the preceding parities are known, the
next parity is fair. Indeed after $t$ steps the slope in
the unread quotient is the odd number $3^{J_t}$. Thus the
next bit determines the parity bijectively. This argument
also applies conditionally to any one row selected by the
first $t$ bits.

Stop at the first $t$ with $L_t\ge h$. Then
$h\le L_t<h+1$, since each increment is at most one.
Take $A>1/(1-\theta p_*)$ fixed. With probability tending
to one every row stops by $m_0=\lfloor Ah\rfloor$. Indeed
a row missing this cut has odd fraction greater than
$(1-h/m_0)/\theta$, tending to $p_A=(1-1/A)/\theta>p_*$.
The binomial upper tail costs at most
$2^{-Ah(1-H_2(p_A))+o(h)}$ per row, by summing the
entropy bound on binomial coefficients. This suffices since
$A(1-H_2(p_A))>A(1-\theta p_A)=1$.

For a possible stop $(t,j)$ with $j=J_t$, (2) gives
$0\le B_t\le1+t/3$. Given $X\bmod 2^t$, all rows at this
stop have the same slope in the unread quotient. Their
distinct offsets differ by at least one since their sites
are integers. Equal offsets give the same future and count.
Select one shift for each offset by the first $t$ bits,
say the least such shift. Over all $(t,j)$ through $m_0$
there are $O_A(h^3)$ tests. For each representative the
next $n-t$ parities give a binomial count. The probability
of a deviation from half that duration exceeding $h^{7/8}$
is at most $2\exp(-2h^{7/4}/n)$. Here and below this bound
for a sum of fair bits follows by applying Markov to the
exponential, using $\cosh(v/2)\le\exp(v^2/8)$, and optimizing
$v$ for each sign. Condition separately at each $t$ before
summing the bounds. Thus with probability tending to one
all rows satisfy
$$
 Z(x)=\frac{j-t/2}{h}+O(h^{-1/8})
     =\frac{\gamma t/h-1}{\theta}+O(h^{-1/8})                    \tag{3}
$$
at their stops.

The expected number at $(t,j)$ is at most
$2^{h-t}\binom tj$. Markov's inequality with factor
$2^{\sqrt h}$ for each pair shows that on the same type
of event all stop counts are bounded by
$$
                  2^{h-t(1-H_2(j/t))+\sqrt h}.                  \tag{4}
$$
For a nonempty pair along any subsequence with $j/t\to p$,
the stop inequality gives $t/h\to1/(1-\theta p)$ since
$1\le t/h\le A$. The exponent in (4) divided by $h$ tends to
$f(p)/(1-\theta p)$. This is nonnegative by nonemptiness,
so $0\le p\le p_*$. If the pair contributes a point in
the test, (3) gives $c(p)\in\overline I$. Taking a maximizing
contributing pair and a convergent subsequence therefore
bounds the limiting upper exponent by $\sup_{I\cap K}\psi$.
Closure does not alter the supremum by the interior assumption.
Summing polynomially many pairs costs $o(h)$ in the logarithm.
This upper bound on the full count works for every restriction.

## 2. Placing many starts at the same intermediate site

Fix $0<p<p_*$ with $c(p)$ interior to $I$, and
$\epsilon>0$. Take $\lambda=r_h+\sqrt h$ and put
$$
 t=\left\lfloor\frac{h-\lambda}{1-\theta p}\right\rfloor,
 \qquad j=\lfloor pt\rfloor,\qquad
 b=t-\theta j=h-\lambda+O(1).
$$
Take $0<\sigma<1-\theta p$. We will place starts with
$J_t=j$ and $T^t x=y$ for a unit $y$ chosen for each $W$.
A unit here is a positive odd integer prime to three.

Write $M=2^u M_0$ with $M_0$ odd. Let $a_2$ be the least
nonnegative residue of $a$ modulo $2^u$. Write
$$
 x=2^u v+a_2,\qquad T^u x=3^l v+z,\qquad
 l=J_u(a_2),\quad z=T^u a_2,
$$
using $T(0)=0$. These identities hold even for signed
integer lifts by the same parity calculation. The remaining
congruence is $v\equiv v_0\bmod M_0$, with
$2^u v_0+a_2\equiv a\bmod M_0$. Require one more odd step.
For its output $w$ prescribe
$$
 2w\equiv 3(3^l v_0+z)+1\pmod {M'},\qquad
 M'=3^{l+1}M_0.                                                  \tag{5}
$$
This is one class prime to three, and $M'$ is an odd
multiple of three. In fact, writing the difference in (5)
as $M'k$ recovers $v=v_0+M_0k$. Then $3^lv+z=(2w-1)/3$
is odd. This reconstructs a distinct $x$ for every $w$
and requires no inversion of three modulo $M_0$.

Use [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505(2)]]
from $w$ to $y$ at duration $t'=t-u-1$, count $j'=j-l-1$,
and strictness $\sigma$. Uniformly $u\le s_h=o(h)$,
$l\le u$, $\log M'=o(h)$, and $p'=j'/t'\to p$.
Thus all ratios eventually lie in a fixed compact interval
inside $(0,\min(p_*,(1-\sigma)/\theta))$. For fixed $\eta>0$
use a sufficiently large fixed gap cap in that result.
The modulus is eventually below its exponential allowance.
For every unit $y$ there are at least
$$
   2^{t'(f(p')-\eta)}/M'\ \ge\ 2^{h(\psi(c(p))-\epsilon)}
                                                                    \tag{6}
$$
such unit starts $w$ for large $h$, choosing
$\eta<\epsilon(1-\theta p)/2$.

For $u+1\le i<t$ the strict arrival and nonnegative
additions give
$$
       y\ge2^{L_i-b}T^ix>2^{L_i-b+\sigma(t-i)}y .
$$
Hence $L_i<b-\sigma(t-i)$. For $0\le i\le u$ we have
$L_i\le u$. The contribution of these early indices in (2)
is at most $(u+1)2^{u-b}/3=o(1)$. Uniformly for large $h$,
$$
             0\le U_t\le C_\sigma
                =1+\frac13\sum_{k\ge1}2^{-\sigma k}.
$$
Represent $W$ by a half-open interval with integer ends.
Its scaled interval $2^{-b}W$ has length at least
$2^{\lambda-r_h-O(1)}$. Choose a unit $y$ more than
$C_\sigma+2$ from both ends, possible since gaps between
units are at most four. This choice works for all $M,a$.
Indeed $x=2^b(y-U_t)$ belongs to $W$ and so is positive.
Also $L_i<h$ through date $t$ on every constructed row.

## 3. Testing all continuations before choosing a class

The choice of $y$ can use all of $X$. Avoid conditioning
on it. At the deterministic date $t$ of Section 2 take
every shift satisfying
$$
        J_t=j,\qquad 0\le B_t\le 2^{h-b}+C_\sigma .
$$
This includes all the placements and uses only the first
$t$ bits. By integer spacing as in Section 1 there are
$O_\sigma(2^\lambda)$ distinct offsets. For each select the
least qualifying shift. Let $m=\lceil\sqrt{h\lambda}\rceil$.
Then $m=o(h)$ and $m/\lambda\to\infty$. For each representative
the probability that the count in the next $m$ steps exceeds
$m/2+\gamma m/(2\theta)$ is at most
$\exp(-\gamma^2m/(2\theta^2))$. Even summed over the list
this tends to zero. On success
$$
                  L_{t+m}\ge b+\gamma m/2>h.
$$
Every constructed row therefore stops between $t$ and
$t+m$, with $t+m<n$ eventually. Equation (3) places them
all at $Z(x)=c(p)+o(1)$, inside $I$. The common event and
(6) give the lower bound for every $W,M,a$ at once.

For any desired accuracy choose one such interior $c(p)$
near the supremum, then choose $\epsilon$ small. All good
events for that accuracy are determined by the low $n$
bits. Transferring their intersection once to the given law
costs $o(1)$ by total variation. This proves (1).
