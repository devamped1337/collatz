---
name: theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_proof
desc: |
  Restart steps make the odd counts of one start close to
  sums of fair bits. Two starts in separate cells are
  independent, so the squared increments of the count gap
  give the number of moves. A sandwich at the collapse date
  gives the constant.
tags: []
sources: []
created: 2026-12-24T10:38:46Z
updated: 2026-12-24T10:38:46Z
---

# theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]]
and of
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]]
for the pair $u,\ u+k$, so $a=0$ and $I=k$. Displays (3) to (10)
are those of the
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_proof|proof of L14664]].
Let $\theta=\log_23$ and $D_j=J_j(u+k)-J_j(u)$. A move is a date $j$
with $D_{j+1}\ne D_j$. Let $M(t)$ be the number of moves before the
date $t$, so $M_k=M(\chi_k)$. Put
$$
 n_k=\frac{\log_2k}{2\gamma},\qquad\text{so that}\qquad
 \sqrt{\frac{2n_k}\pi}=\sqrt{\frac{\log_2k}{\gamma\pi}} .
$$
Constants $C$ are absolute and may change from line to line.

## 1. The odd counts of one start

**Lemma 1.** Fix $0<\epsilon<1$ and an integer $q\ge1$. Let $y$ be
uniform on the integers of an interval
$\mathcal J\subset[0,\infty)$ of length $2^w$, and put
$s=\lceil w^{0.4}\rceil$. Let
$0=t_0<t_1<\cdots<t_q\le(1-\epsilon)w/\gamma$ be integers with
$t_i-t_{i-1}>s$. Let $K_j$ be the sum of the first $j$ of a sequence
of independent fair bits. For every $f:\mathbb R^q\to[0,1]$ with
Lipschitz constant $1$ for the maximum norm,
$$
 \mathbb Ef\Bigl(\frac{J_{t_i}(y)-t_i/2}{\sqrt w}\Bigr)_{i\le q}
 -\mathbb Ef\Bigl(\frac{K_{t_i}-t_i/2}{\sqrt w}\Bigr)_{i\le q}
 \to0\qquad(w\to\infty),
$$
uniformly in the location of $\mathcal J$, the dates and $f$.

*Proof.* Use `tracks_restart` for a single track, that is, two equal
tracks with $d=I=0$. Its step delay is the present $s$. For a uniform
start on an interval of log length $w'$ with $2s\le w'-1$ it says
the following. Any test with values in $[0,1]$ that reads the site
and the count at date $s+1$ and the later orbit changes its mean by
at most
$$
 O(s^{-3})+O(2^{-w'})
$$
if the first step is replaced by a fair bit $e$ and a fresh uniform
start on an interval of length $\tfrac12 3^e2^{w'}$. The count of the
fresh orbit is then increased by $e$. The bound is uniform in the
location of the interval.

Generate fair bits $e_0,e_1,\ldots$ and put $K_j=\sum_{i<j}e_i$.
After $j$ replacements the log length is
$$
 w_j=w-j+\theta K_j=w-\gamma j+\theta(K_j-j/2) .
$$
Keep a history as long as $|K_i-i/2|\le w^{0.6}/\theta$ for all
$i\le j$. By Hoeffding's inequality a history up to the date $t_q$ is
lost with probability at most $Cwe^{-cw^{0.2}}$ for some $c>0$. On the
kept histories with $j\le t_q$
$$
 w_j\ge\epsilon w-w^{0.6},
$$
so $2s\le w_j-1$ for large $w$, and the lemma applies at each step.

First make $t_1-s$ replacements. A test that reads the orbit from the
date $t_1$ on reads it at least $s$ dates after the last replacement,
as required. The count at the date $t_1$ differs from $K_{t_1-s}$ by
at most $s$, since at most one is added per step. Replace it by
$K_{t_1-s}$ in $f$. This costs $s/\sqrt w$. For a fixed history the
remaining test reads the orbit from the date $t_2$ on. Continue the
replacements from $t_1-s$ to $t_2-s$, replace the count at $t_2$ by
$K_{t_2-s}$, and so on through $t_q$. At the end $f$ is evaluated at
the generated counts $K_{t_i-s}$, and passing to $K_{t_i}$ costs
$s/\sqrt w$ once more. There are at most $w/\gamma$ replacements. The
total error is at most a constant depending on $\epsilon$ and $q$
times
$$
 w\,s^{-3}+w2^{-\epsilon w/2}+we^{-cw^{0.2}}+s\,w^{-1/2}
   =O(w^{-0.1})+o(1) .
$$
$\square$

This lemma is the only place where the digit estimate
`eng_digit_lemma` (b) enters, through `tracks_erasing_residue` and
`tracks_restart`.

## 2. Two starts

Fix $0<\epsilon<1$. For an integer $r\ge1$ put
$T=\lfloor(1-\epsilon)r/\gamma\rfloor$. Take $k$ uniform on
$0\le k<2^r$ and $x$ uniform on $0\le x<2^N$, independent, where
$N\ge\max(r,T)$. The first $T$ digits of $x$ are fair, and they
decide $D_0,\ldots,D_T$ for given $k$.

Fix $p\ge1$ and cut the integers into cells of length $2^{r-p}$. Put
$y=x+k$ and let $i$ be the index of the cell of $y$ minus that of
$x$. For $1\le i\le2^p-1$ every pair of points in the two cells has a
difference strictly between $0$ and $2^r$. So, given the two cells,
$x$ and $y$ are independent and uniform on their cells. The other
values are $i=0$ and $i=2^p$, and their total probability is
$2^{-p}$.

Fix $q\ge1$ and let $t_i=\lfloor iT/q\rfloor$ for $0\le i\le q$. For
large $r$, $T\le(1-\epsilon/2)(r-p)/\gamma$. Lemma 1 applies to
$x$ and to $y$ with $w=r-p$ and $\epsilon/2$ in place of
$\epsilon$. Under fair bits the vector in Lemma 1 has, by the central
limit theorem, a normal limit with independent increments. So, given
two cells with $1\le i\le2^p-1$, the increments
$$
 \frac{D_{t_i}-D_{t_{i-1}}}{\sqrt T}\qquad(1\le i\le q)
$$
converge in law to independent centered normal variables of variance
$1/(2q)$, uniformly in the cells. Each count contributes variance
$1/(4q)$. Put $Q=\sum_{i\le q}(D_{t_i}-D_{t_{i-1}})^2$. Then $Q/T$
converges in law, given such cells, to a variable with mean
$\tfrac12$ and variance $q\cdot2/(2q)^2=1/(2q)$. By Chebyshev's
inequality, for $\eta>0$,
$$
 \limsup_{r\to\infty}\Pr\bigl(|Q/T-\tfrac12|\ge\eta/2\bigr)
   \le2^{-p}+\frac2{q\eta^2} .                                     \tag{13}
$$

## 3. The number of moves

Fix $k$ and write $\xi_j=D_{j+1}-D_j$. By `eng_pair_chain` (iv) the
sequence $D$ is a martingale for the information in the digits, and
$\xi_j\in\{-1,0,1\}$. So $M(T)=\sum_{j<T}\xi_j^2$. Over a block of
$\ell$ dates starting at $t$,
$$
 \Bigl(\sum_j\xi_j\Bigr)^2-\sum_j\xi_j^2
     =2\sum_j(D_j-D_t)\xi_j .
$$
The terms on the right are martingale differences, so the second
moment of the right side is at most
$4\sum_{j}\mathbb E(D_j-D_t)^2\le4\sum_{i<\ell}i\le2\ell^2$.
Different blocks are uncorrelated. For $T\ge q$ the $q$ blocks above
have at most $T/q+1\le2T/q$ dates each, so
$$
 \mathbb E\bigl(Q-M(T)\bigr)^2\le\frac{8T^2}q .                    \tag{14}
$$
This holds for every single $k$, hence for the average over $k$. By
(13), (14) and Chebyshev's inequality
$$
 \limsup_{r\to\infty}\Pr\Bigl(\Bigl|\frac{M(T)}T-\frac12\Bigr|\ge\eta\Bigr)
  \le2^{-p}+\frac2{q\eta^2}+\frac{32}{q\eta^2} .
$$
Let $q$ and $p$ tend to infinity. So $M(T)/T\to\tfrac12$ in
probability when $k$ is uniform on $[0,2^r)$ and the digits are fair.

## 4. The collapse date

**From above.** For every $1\le k<2^r$, L14664 (a) with $h=r$ gives
$$
 \Pr\bigl(\chi_k>(1+\epsilon)r/\gamma\bigr)\le C_\epsilon/r .       \tag{15}
$$

**From below.** Fix an integer $j_0\ge0$ and let
$2^{r-j_0}\le k<2^r$. The claim is that
$$
 \Pr(\chi_k\le T)\to0\qquad(r\to\infty)                             \tag{16}
$$
uniformly in such $k$. Here $\rho_0=k$. The factors $s_l$ in (4) are
nonnegative and at most $\tfrac12 3^{e_l}$. They are smaller than
$\tfrac12 3^{e_l}$ by a factor of at most three, and only at a
departure from a tie. Let $\ell_t$ be the number of departures from a
tie before $t$. Unrolling (4) gives, for $t\le T$,
$$
 \rho_t\ge k\,3^{-\ell_T}\prod_{l<t}\tfrac12 3^{e_l}-Z_t ,         \tag{17}
$$
with $Z_t$ as in (6). The binary logarithm of the first term is at
least
$$
 r-j_0-\gamma t-\theta\ell_T-\theta\max_{i\le T}|K_i-i/2|,\qquad
 K_i=e_0+\cdots+e_{i-1},
$$
and $r-\gamma t\ge\epsilon r$. The process $|D_j|-\ell_j$ is a
martingale, so $\mathbb E\ell_T=\mathbb E|D_T|\le\sqrt T$. By Markov's
inequality for $\ell_T$ and Kolmogorov's inequality for $K$, the
logarithm is at least $\epsilon r/2$ for all $t\le T$, with a failure
probability at most $C_{\epsilon,j_0}/\sqrt r$. By (7) and Markov's
inequality $\Pr(Z_t>r^4)\le Cr^{-2}$, so $Z_t\le r^4$ for all
$t\le T$ outside an event of probability $C/r$. For large $r$ the
right side of (17) then exceeds $2^{\epsilon r/2}-r^4>5$ for all
$t\le T$. So $\chi_k>T$, which proves (16).

**Together.** On $T<\chi_k\le(1+\epsilon)r/\gamma$ each date holds at
most one move, so
$$
 M(T)\le M_k\le M(T)+\chi_k-T\le M(T)+\frac{2\epsilon r}\gamma+1 .
$$
Let $k$ be uniform on $1\le k<2^r$. A proportion at most $2^{1-j_0}$
of these $k$ is below $2^{r-j_0}$. For the others
$r-j_0\le\log_2k<r$. By (15), (16) and Section 3, the ratios
$\gamma\chi_k/\log_2k$ and $M_k/n_k$ lie within $5\epsilon$ of $1$,
except for a probability whose upper limit as $r\to\infty$ is at most
$2^{1-j_0}$. Let $j_0\to\infty$ and then $\epsilon\to0$. For every
$\eta>0$
$$
 2^{-r}\sum_{2\le k<2^r}\Bigl[
   \Pr\Bigl(\Bigl|\frac{M_k}{n_k}-1\Bigr|>\eta\Bigr)
  +\Pr\Bigl(\Bigl|\frac{\gamma\chi_k}{\log_2k}-1\Bigr|>\eta\Bigr)
  \Bigr]\to0 .                                                     \tag{18}
$$

## 5. The set of shifts

For $k\ge2$ let $b_k$ be the infimum of the $\eta>0$ for which the
bracket in (18) is at most $\eta$. By (18) and Markov's inequality the
proportion of $k<2^r$ with $b_k>\eta$ tends to $0$. For
$2^{r-1}\le X<2^r$ the proportion among $k\le X$ is at most twice as
large. So
$$
 \#\{2\le k\le X:\ b_k>\eta\}=o(X)\qquad\text{for every }\eta>0 .
$$
Choose integers $2=X_1<X_2<\cdots$ such that for every $i\ge2$ the
count with $\eta=1/i$ is at most $X/i$ for all $X\ge X_i$. Let
$\mathcal K$ consist of the $k$ with $b_k\le1/i$, where
$X_i\le k<X_{i+1}$. If $X_i\le X<X_{i+1}$ with $i\ge2$, every
$k\in[2,X]$ outside $\mathcal K$ has $b_k>1/i$. So there are at most
$X/i$ of them, and $\mathcal K$ has density one. Along
$\mathcal K$ the numbers $b_k$ tend to $0$. This is (a).

## 6. The constant

Let $k\in\mathcal K$ tend to infinity, write $n=n_k$ and take
$\eta=\eta_k\to0$ with $\eta_k>b_k$. Let $S$ be the walk of the moves
and $\ell(i)$ the number of its zeros at the times $0,\ldots,i-1$. By
L14664 (b) and (8)
$$
 L(0,k)=\mathbb E|S_{M_k}|+O(1)=\mathbb E\ell(M_k)+O(1) .
$$
The event $B=\{|M_k/n-1|>\eta\}$ has probability at most $\eta$. The
function $\ell$ is nondecreasing. Outside $B$ the value $\ell(M_k)$
lies between $\ell(\lfloor(1-\eta)n\rfloor)$ and
$\ell(\lceil(1+\eta)n\rceil)$. By (9), the Cauchy-Schwarz
inequality and (10),
\begin{align*}
 \mathbb E\ell(M_k)
  &\le\mathbb E\ell(\lceil(1+\eta)n\rceil)
      +2\sqrt{\eta\,\mathbb EM_k}
   \le\sqrt{\tfrac2\pi((1+\eta)n+2)}+2\sqrt{\eta\,\mathbb EM_k},\\
 \mathbb E\ell(M_k)
  &\ge\mathbb E\ell(\lfloor(1-\eta)n\rfloor)-2\sqrt{\eta n}
   \ge\sqrt{\tfrac2\pi\max(0,(1-\eta)n-1)}-1-2\sqrt{\eta n} .
\end{align*}
Also $\mathbb EM_k\le\mathbb E\chi_k\le C(1+\log_2k)\le C(1+n)$ by
L14664 (a). So $\mathbb E\ell(M_k)=(1+o(1))\sqrt{2n/\pi}$. This is
(b).

**A bound for every shift.** L14664 (c) gives a second proof, with an
explicit error. For $k\ge2$ put
$\Delta_k=\mathbb E|M_k-n_k|$. Apply (2) of L14664 with
$n=\lceil n_k\rceil$, which changes $\Delta_k$ by at most one, and
use (10). For every integer $k\ge2$
$$
 \Bigl|L(0,k)-\sqrt{\frac{\log_2k}{\gamma\pi}}\Bigr|
   \le C\bigl(1+\Delta_k^{2/3}n_k^{-1/6}\bigr) .                   \tag{19}
$$
Along $\mathcal K$ the error satisfies $\Delta_k=o(n_k)$, so the
right side is $o(\sqrt{n_k})$. To see this, fix $0<\delta\le1$ and put $h=\log_2k$
and $t=\lceil(1+\delta)h/\gamma\rceil$. In the notation of
(6), started from $U_0=2^h$, the logarithm of $P_t$ is at most
$-\delta h$ plus a centered variable of variance $\theta^2t/4$. A
centered variable $V$ and $c>0$ satisfy
$\mathbb E\max(0,V-c)\le\mathbb EV^2/(4c)$, so
$\mathbb E\max(0,\log_2P_t)\le C_\delta$. With (5) and (7) this gives
$$
 \mathbb E\max(0,\chi_k-t)\le C_\delta .
$$
Since $M_k\le\chi_k$,
$$
 \Delta_k\le\eta n_k+\mathbb E[(M_k+n_k)\mathbf 1_B]
   \le\eta n_k+\eta(t+n_k)+C_\delta=o(n_k) .
$$

## 7. The arcsine law

Let $k\in\mathcal K$ tend to infinity, and let $m=m_k$ be integers
with $\log_2k/(\gamma m)\to\vartheta\in(0,1)$. Then
$\chi_k/m\to\vartheta$ in probability. For $k>5$ a date at which sites
and counts agree has $\rho=0$, so $\chi_k\le\sigma_k$. Let
$g=|D_{\chi_k}|=|S_{M_k}|$, and let $I_\chi$ be the intercept at the
collapse date, so $|I_\chi|\le5\cdot3^g$.

Given the digits before $\chi_k$, and on $\chi_k<m$, the pair restarts
from $(g,I_\chi)$ with $m-\chi_k$ fresh fair digits. If
$(g,I_\chi)=(0,0)$ the paths have agreed and $\sigma_k\le m$.
Otherwise L14135 applies with $h\le\ln7$. For every $R$ its limit
statement gives
$$
 \Pr(\sigma_k>m\mid\chi_k,g,I_\chi)
    =\operatorname{erf}\bigl(g/\sqrt{m-\chi_k}\bigr)+o(1)          \tag{20}
$$
uniformly over $\chi_k\le(1+\vartheta)m/2$, $g\le R\sqrt m$ and
$|I_\chi|\le5\cdot3^g$. If this failed, a sequence of states with
an error bounded away from zero would have a subsequence along which
$g/\sqrt{m-\chi_k}$ converges, against L14135. For $(0,0)$ both
sides are $0$.

By Kolmogorov's inequality
$\max_{|i-n_k|\le\eta n_k+1}|S_i-S_{\lceil n_k\rceil}|=o(\sqrt{n_k})$
in probability for $\eta\to0$. So $S_{M_k}/\sqrt{n_k}$ converges in
law to a standard normal variable $N$. Since $n_k=\log_2k/(2\gamma)$
$$
 \frac g{\sqrt{m-\chi_k}}\;\to\;
   |N|\sqrt{\frac{\vartheta}{2(1-\vartheta)}}\quad\text{in law}.
$$
Take means in (20) and let $R\to\infty$. A standard normal $N_2$
independent of $N$ satisfies
$\operatorname{erf}(z/\sqrt2)=\Pr(|N_2|\le z)$ for $z\ge0$. By
`lem_reflection_zeros` (iii)
$$
 \Pr(\sigma_k>m)\to
 \Pr\Bigl(|N_2|\le\sqrt{\tfrac{\vartheta}{1-\vartheta}}\,|N|\Bigr)
  =\frac2\pi\arctan\sqrt{\frac\vartheta{1-\vartheta}}
  =\frac2\pi\arcsin\sqrt\vartheta .
$$

*Uniformity.* Write $m=z\log_2k/\gamma$ and
$G(z)=\frac2\pi\arcsin\sqrt{\min(1,1/z)}$. The function $G$ is
continuous and nonincreasing on $(0,\infty)$. It equals $1$ for
$z\le1$ and tends to $0$ at infinity. The probability
$\Pr(\sigma_k>m)$ is nonincreasing in $m$ and converges to $G(z)$ for
each fixed $z>1$, with $m$ rounded to an integer. Given $\delta>0$
choose finitely many points $1<z_1<\cdots<z_v$ with $G(z_1)>1-\delta$,
$G(z_v)<\delta$ and $G(z_i)-G(z_{i+1})<\delta$. By monotonicity the
difference is at most $2\delta$ for all $m\ge1$ once $k$ is large. This
proves (c).

## 8. The mean and the ball

By L14665 (b) there is a $C$ with $L(0,k)\le C\sqrt{1+\log_2k}$ for all
$k\ge1$. The $k\le X$ that lie outside $\mathcal K$ or below
$X/\log_2X$ number $o(X)$, so they contribute $o(X\sqrt{\log_2X})$ to
the sum of $L(0,k)$. The other $k$ satisfy
$\log_2k=(1+o(1))\log_2X$, and (b) applies to them. This proves (d).

For (e) let $0<\epsilon<1$ and
$X=2^{(1-\epsilon/2)\gamma\pi\rho^2}$. By (b) all but $o(X)$ of the
$k\le X$ satisfy
$$
 L(0,k)\le\Bigl(1+\frac\epsilon8\Bigr)\sqrt{\frac{\log_2X}{\gamma\pi}}
   =\Bigl(1+\frac\epsilon8\Bigr)\sqrt{1-\frac\epsilon2}\ \rho<\rho .
$$
For large $\rho$ their number is at least $X/3$, which exceeds
$2^{(1-\epsilon)\gamma\pi\rho^2}$. The pair $u,\ u$ has $L(0,0)=0$, and
L14558 gives $L(0,-k)=L(0,k)$. This proves (e).
