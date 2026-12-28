---
name: theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_proof
desc: |
  A random walk with independent multipliers bounds the
  normalized intercept and gives the collapse time. Optional
  stopping at the moves counts the departures from a tie. A
  bound for the walk near zero compares two stopping times.
tags: []
sources: []
created: 2026-12-24T10:29:14Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]].
The proof uses
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
for the constant and the restart on fair digits,
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
for one fair step, and the lemmas `eng_pair_chain` and
`pair_absolute_gap` of the manuscript. Let $\mathcal F_j$ be the
information in the first $j$ digits of $u$. Constants $C$ are
absolute and may change from line to line, and $\theta=\log_23$.
A test through date $m$ reads the first $m$ digits only, so the
experiment with infinitely many fair digits agrees with the
experiments of L14311 modulo $2^m$.

## 1. One step

Let $I_j=X_j-3^{a_j}Y_j$, so $\rho_j=|I_j|/3^{a_j}$. The intercept
$I_j$ is an integer determined by $\mathcal F_j$ (Section 1 of the proof of
L14311). Let $e_j$ be the parity of $Y_j$. Given $\mathcal F_j$ it
is a fair bit, since the unread digits enter $Y_j$ with an odd
coefficient. So $e_0,e_1,\ldots$ are independent fair bits.

Section 5 of the proof of L14558 lists the five cases of one step
of a pair $(a,I)$ whose lower site has parity $e$. They give for
$(a_{j+1},I_{j+1})$, up to the sign of $I_{j+1}$ at a tie:

* $I$ even: $(a,I/2)$ for $e=0$ and $(a,(3I+1-3^a)/2)$ for $e=1$;
* $I$ odd, $a\ge1$: $(a+1,(3I+1)/2)$ for $e=0$ and
  $(a-1,(I-3^{a-1})/2)$ for $e=1$;
* $I$ odd, $a=0$: $(1,(3I+1)/2)$ for $e=0$ and
  $(1,(1-3I)/2)$ for $e=1$.

So a date $j$ is a move exactly when $I_j$ is odd. Divide by the
new power of three. In the first two lines the new ratio
$I/3^a$ is $3^e/2$ times the old one plus a number of absolute
value at most $1/2$. The four numbers are $0$, $(3^{-a}-1)/2$,
$3^{-a-1}/2$ and $-1/2$. In the last line it is $\pm1/2$ times the
old one plus $1/6$. Hence
$$
 \rho_{j+1}\le\tfrac12\,3^{e_j}\rho_j+\tfrac12 ,                  \tag{3}
$$
and
$$
 \rho_{j+1}\ge s_j\rho_j-\tfrac12,\qquad
 s_j=\begin{cases}\tfrac12&\text{at a departure from a tie},\\
     \tfrac12\,3^{e_j}&\text{otherwise}.\end{cases}                \tag{4}
$$

## 2. The collapse date

**A larger chain.** Put $U_0=\rho_0$, or any larger number, and
$U_{j+1}=\tfrac12 3^{e_j}U_j+\tfrac12$. By (3), $\rho_j\le U_j$
for all $j$. For a date $t$ let $\chi_t$ be the first $j\ge t$ with
$U_j\le5$. Then $\chi\le\chi_t$.

If $U_j>5$, the conditional mean of $\log_2U_{j+1}-\log_2U_j$ is
$$
 \tfrac12\log_2\Bigl(\tfrac34\bigl(1+\tfrac1{U_j}\bigr)
       \bigl(1+\tfrac1{3U_j}\bigr)\Bigr)
 \le-g,\qquad
 g=\tfrac12\log_2\Bigl(\tfrac43\Big/\bigl(\tfrac65\cdot\tfrac{16}{15}\bigr)\Bigr)
  =\tfrac12\log_2\tfrac{25}{24}>0 .
$$
On $U_t>5$ every $U_j$ with $t\le j\le\chi_t$ is above $5/2$,
since a step at most halves. Sum the drift from $t$ to
$\min(\chi_t,m)$ and let $m\to\infty$ by monotone convergence:
$$
 \mathbb E[\chi_t-t\mid\mathcal F_t]
   \le g^{-1}\log_2(2U_t/5)
   \le g^{-1}\bigl(1+\log_2\max(1,U_t)\bigr).                      \tag{5}
$$
The last bound also holds when $U_t\le5$, where the left side
is $0$. Take $t=0$ and $U_0=2^h$ with $h\ge1$. This gives
$\mathbb E\chi\le C(1+h)$ whenever $|I|\le2^h3^a$.

**The upper tail.** Keep $U_0=2^h$, let $0<\delta\le1$ and
$t=\lceil(1+\delta/2)h/\gamma\rceil$. Unroll the recursion:
$$
 U_t=P_t+Z_t,\qquad
 P_t=2^h\prod_{l<t}\tfrac12 3^{e_l},\qquad
 Z_t=\tfrac12\sum_{i<t}\ \prod_{i<l<t}\tfrac12 3^{e_l} .           \tag{6}
$$
Let $K_t=e_0+\cdots+e_{t-1}$. Then
$\log_2P_t=h-\gamma t+\theta(K_t-t/2)$ and
$h-\gamma t\le-\delta h/2$. Chebyshev's inequality with variance
$t/4$ gives
$$
 \Pr(P_t>1)\le\frac{\theta^2t}{\delta^2h^2}\le\frac{C_\delta}h .
$$
The mean of $(\tfrac12 3^e)^{1/2}$ over a fair bit is
$\kappa_0=(1+\sqrt3)/(2\sqrt2)<1$. The square root is subadditive
on nonnegative numbers, so for every $t$
$$
 \mathbb E\sqrt{Z_t}\le\frac1{\sqrt2}\sum_{i\ge0}\kappa_0^{\,i}
     =\frac1{\sqrt2\,(1-\kappa_0)} .                               \tag{7}
$$
On $P_t\le1$ the bounds $U_t\le1+Z_t$ and
$\log_2(1+Z_t)\le2\log_2(1+\sqrt{Z_t})\le3\sqrt{Z_t}$ hold. By (5) and
(7), $\mathbb E[(\chi_t-t)\mathbf 1\{P_t\le1\}]\le C$. For
$h\ge4\gamma/\delta$ the event $\chi>(1+\delta)h/\gamma$ and
$P_t\le1$ forces $\chi_t-t\ge\delta h/(4\gamma)$, which has
probability at most $C_\delta/h$ by Markov's inequality. For
smaller $h$ increase $C_\delta$. For $\delta>1$ use the constant of
$\delta=1$. This proves (a).

## 3. The walk of the moves

Given $\mathcal F_j$, the signed gap $D_j$ stays if $I_j$ is even,
and changes by $1$ or by $-1$ with equal chances if $I_j$ is odd
(`eng_pair_chain` (iv)). Let $\mu_1<\mu_2<\cdots$ be the dates of
the moves, with $\mu_i=\infty$ if there are fewer than $i$ of them.
Let $\zeta_i=D_{\mu_i+1}-D_{\mu_i}$ for finite $\mu_i$, and let
$\zeta_i$ be a fresh independent fair sign for $\mu_i=\infty$. Let
$\mathcal G_i$ be the information available at the date
$\mu_{i+1}$ before the digit at this date is read, together with
the fresh signs used among $\zeta_1,\ldots,\zeta_i$. Then
$\zeta_1,\ldots,\zeta_i$ are $\mathcal G_i$-measurable, and
$\zeta_{i+1}$ is a fair sign independent of $\mathcal G_i$. So
$S_i=\zeta_1+\cdots+\zeta_i$ is a simple symmetric walk with
independent steps relative to $(\mathcal G_i)$.

Whether $\chi\le j$ is decided by $\mathcal F_j$. The event $M>i$
is $\mu_{i+1}<\chi$, and it is known at the date $\mu_{i+1}$ before
the move is made. So $\{M>i\}\in\mathcal G_i$, and $M$ is a stopping
time. Each date holds at most one move, so $M\le\chi$, and
$\mathbb E\chi$ is finite by (a). The value of $D$ after its first
$M$ moves is $D_\chi=a+S_M$.

## 4. Time at zero

Let $S$ be a simple symmetric walk from $0$ with independent steps
relative to $(\mathcal G_i)$ and let $M$ be a stopping time of
finite mean. For an integer $a\ge0$ let $\ell^a(i)$ be the number
of $l$ with $0\le l<i$ and $a+S_l=0$. A step of $|a+S|$ from a
nonzero value has mean zero, since it cannot cross zero, and a step
from zero adds one. So
$$
 |a+S_i|=a+\ell^a(i)+W_i ,
$$
where $W$ is a martingale with $W_0=0$ and steps in $\{-1,0,1\}$.
Since $\mathbb EM<\infty$, the martingales $S_{i\wedge M}$ and
$W_{i\wedge M}$ are bounded in $L^2$, and
$$
 \mathbb E|a+S_M|=a+\mathbb E\ell^a(M),\qquad
 \mathbb ES_M^2=\mathbb EM,\qquad \mathbb EW_M^2\le\mathbb EM .   \tag{8}
$$
Write $\ell=\ell^0$. Then $\ell(M)=|S_M|-W_M$ and
$$
 \mathbb E\ell(M)^2\le2\,\mathbb ES_M^2+2\,\mathbb EW_M^2
      \le4\,\mathbb EM .                                           \tag{9}
$$
For a fixed number $n$ of steps, $\mathbb E\ell(n)=\mathbb E|S_n|$.
For $n=2q\ge2$ this is $2q\binom{2q}q4^{-q}$, and
$\mathbb E|S_{2q-1}|=\mathbb E|S_{2q}|$. The bounds
$(\pi(q+\tfrac12))^{-1/2}\le\binom{2q}q4^{-q}\le(\pi q)^{-1/2}$ give
$$
 \sqrt{2n/\pi}-1\ \le\ \mathbb E|S_n|\ \le\ \sqrt{2(n+1)/\pi}
 \qquad(n\ge0),                                                    \tag{10}
$$
and $\mathbb E|S_n|=\sqrt{2n/\pi}+O(n^{-1/2})$ for $n\ge1$.

**Proof of (b).** In Section 3 the departures from a tie before
$\chi$ are the steps $i<M$ with $a+S_i=0$. So $N=\ell^a(M)$ and (8)
gives $\mathbb E|a+S_M|=a+\mathbb EN$. By L14311 (1), $L(a,I)$ is
$a$ plus the mean number of all departures from a tie. Given
$\mathcal F_\chi$ the pair restarts from the gap $a_\chi$ and the
intercept $I_\chi$ with fresh fair digits. If
$(a_\chi,I_\chi)=(0,0)$ the two paths have coalesced and no
departure follows. Otherwise the mean number of departures from
$\chi$ on is $L(a_\chi,I_\chi)-a_\chi$ by L14311 (1) for the new
pair. The theorem `pair_absolute_gap` bounds this by
$$
 C\sqrt{\ln\bigl(2+|I_\chi|/(1+3^{a_\chi})\bigr)}\le C\sqrt{\ln7} .
$$
Hence $0\le L(a,I)-a-\mathbb EN\le C$, which is (1).

## 5. Two stopping times

Let $S$, $M$, $a$, $n$ and $\Delta$ be as in (c) and write
$V_i=a+S_i$. For real $x$, $t\ge0$ and $b>0$
$$
 \sqrt{x^2+t}\ \le\ |x|+\frac t{2b}+\frac b2\,\mathbf 1\{|x|<b\} . \tag{11}
$$
For $|x|\ge b$ use $\sqrt{x^2+t}\le|x|+t/(2|x|)$. For $|x|<b$ the
inequality between the two means gives
$\sqrt{x^2+t}\le(x^2+t)/(2b)+b/2$, and $x^2/(2b)\le|x|$.

For every integer $c$ and $n\ge1$, $\Pr(S_n=c)\le Cn^{-1/2}$. So
$$
 \Pr(|V_n|<b)\le C(1+b)/\sqrt n\qquad(b>0).                        \tag{12}
$$

Since $|V_M|+|V_n|=|V_{M\vee n}|+|V_{M\wedge n}|$, the difference
$\mathbb E|V_M|-\mathbb E|V_n|$ equals $A_1-A_2$ with
$$
 A_1=\mathbb E|V_{M\vee n}|-\mathbb E|V_n|,\qquad
 A_2=\mathbb E|V_n|-\mathbb E|V_{M\wedge n}| .
$$
Both are nonnegative because $|V|$ is a submartingale, so the
difference is at most $\max(A_1,A_2)$ in absolute value.

*The bound for $A_1$.* Given the past at $n$, on $M>n$, let $t$ be
the conditional mean of $M-n$. The conditional mean of $V_M^2$ is
$V_n^2+t$, so that of $|V_M|$ is at most $\sqrt{V_n^2+t}$. By (11)
and (12)
$$
 A_1\le\frac{\Delta}{2b}+\frac b2\Pr(|V_n|<b)
    \le\frac{\Delta}{2b}+\frac{Cb(1+b)}{\sqrt n} .
$$

*The bound for $A_2$.* On $M<n$ the conditional mean of $V_n^2$
given the past at $M$ is $V_M^2+(n-M)$. By (11)
$$
 A_2\le\frac{\Delta}{2b}+\frac b2\Pr(M<n,\ |V_M|<b) .
$$
The part with $n-M>b^2$ has probability at most $\Delta/b^2$. On
the rest the walk $V$ is in $(-b,b)$ at some date $i$ with
$n-b^2\le i\le n$. At the first such date, the chance that
$|V_n-V_i|\ge2b$ is at most $(n-i)/(4b^2)\le1/4$. So this
event has probability at most $\tfrac43\Pr(|V_n|<3b)$, which is at
most $C(1+b)/\sqrt n$ by (12). Hence
$$
 A_2\le\frac{\Delta}b+\frac{Cb(1+b)}{\sqrt n} .
$$

*The choice of $b$.* Put $b=\max(1,(\Delta\sqrt n)^{1/3})$. If
$b>1$, both $\Delta/b$ and $b^2/\sqrt n$ equal
$\Delta^{2/3}n^{-1/6}$, and $b(1+b)\le2b^2$. If $b=1$, then
$\Delta\le n^{-1/2}\le1$ and the bounds are at most $C$. This
proves (2).

**The example.** Let $n\ge4$ and $2\le b\le\sqrt n$ be even. Run
$S$ for $n$ steps. If $|S_n|\ge b$ put $M=n$. If $|S_n|<b$ let $M$
be the first date after $n$ with $|S_M|=b$. This is a stopping time
of finite mean, and from $S_n=j$ with $|j|<b$ the mean exit time is
$b^2-j^2$. So
$$
 \Delta=\sum_{|j|<b}\Pr(S_n=j)(b^2-j^2),\qquad
 \mathbb E|S_M|-\mathbb E|S_n|=\sum_{|j|<b}\Pr(S_n=j)(b-|j|),
$$
where $j$ runs over even integers. There are $b-1$ of them and
$\Pr(S_n=j)\le(2/(\pi n))^{1/2}\le n^{-1/2}$, so
$\Delta\le b^3/\sqrt n$. For the second sum put $q=n/2$ and
$p=|j|/2\le\sqrt n/2$. Then
$$
 \frac{\Pr(S_n=j)}{\Pr(S_n=0)}
   =\prod_{i=1}^p\Bigl(1-\frac{2i-1}{q+i}\Bigr)
   \ge\exp\Bigl(-2\sum_{i\le p}\frac{2i-1}q\Bigr)
   =e^{-2p^2/q}\ge e^{-1} .
$$
Here $1-x\ge e^{-2x}$ was used for
$x=(2i-1)/(q+i)\le(\sqrt n-1)/(n/2)\le\tfrac12$. Also
$\Pr(S_n=0)\ge(2n)^{-1/2}$. The sum of $b-|j|$ over even $j$
with $|j|<b$ is $b^2/2$. So the gain is at least
$b^2/(2e\sqrt{2n})\ge b^2/(8\sqrt n)$. Since
$\Delta^{2/3}n^{-1/6}\le b^2/\sqrt n$, the bound (2) is attained up
to a constant whenever $b^2\ge\sqrt n$, and the exponents cannot be
lowered. This proves (c).
