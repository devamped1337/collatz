---
name: theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_proof
desc: |
  Use the killed capacity to identify the point resolvent.
  Its nearly optimal trials determine the full resolvent row.
  Reversibility then gives the heat kernel and the joint laws.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_index|L15492]]
from [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]].
The last part of the argument, including tightness, is in
[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings|crossings]].

## 1. Potentials with killing

Take any fixed component $D$ of density $d>0$, including a
positive-density piece after fixed deletions. The walk holds
in place of each deleted transition. Fix $m\in D$. Use the
notation of [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|the capacity proof]],
in particular
$$
 \mu(y)=1/y,\qquad z_y=\ln(y)/N,\qquad
 L_N=rN\ln N/d,\qquad t_N=dNL_N,\qquad \nu_N=\mu/(dN).
$$
We write $\langle\ ,\ \rangle_N$ and $\|\ \|_{q,N}$ for the
inner product and norms under $\nu_N$. For $p>0$ set
$\lambda_p=p^2/t_N$.

The total move probability is at most $(1+1/2+2)/8$.
Indeed the incoming arrows come from $2y$ and possibly
$(2y-1)/3$, with the latter ratio $3y/(2y-1)\le2$
when this parent exists. By detailed balance $P$ and $2P-I$
are self-adjoint Markov contractions on $\ell^2(\mu)$, by
Jensen and invariance. Thus $P$ is nonnegative as an operator,
and the bilinear energy of L15491 is
$\mathcal E(f,g)=\langle f,(I-P)g\rangle_\mu$.
For $\lambda>0$ let
$$
 G_\lambda=(I-P+\lambda I)^{-1}
   =\sum_{k\ge0}(1+\lambda)^{-k-1}P^k .
$$
At rate $\lambda_p$ the minimizer of the cost with value one
at $m$ is
$$
 u_p(y)=\frac{G_{\lambda_p}(y,m)}{G_{\lambda_p}(m,m)},\qquad
 C_{\lambda_p}=\frac{\mu(m)}{G_{\lambda_p}(m,m)}
$$
where $C$ is the unscaled minimum. Indeed the column belongs to
$\ell^2(\mu)$ and its equation gives for every such $f$
$$
 \mathcal E_N(u_p,f)+p^2\langle u_p,f\rangle_N
     =L_N C_{\lambda_p} f(m),\qquad
 L_N C_{\lambda_p}\longrightarrow p,                            \tag{1}
$$
using $\mathcal E_N=L_N\mathcal E$ and L15491. This proves
minimality by orthogonality on differences vanishing at $m$.
Clipping gives $0\le u_p\le1$. By reversibility and the row
sum of $G_{\lambda_p}$,
$p^2\int u_p\,d\nu_N=L_N C_{\lambda_p}$.

Regard the minimum scaled cost as a function of $p^2$. The
affine cost for $u_p$ majorizes this function with equality
at $p^2$. Hence its slope $\|u_p\|_{2,N}^2$ lies between the
forward and backward difference quotients. Take $N$ to infinity
at fixed increments, then the increments to zero. The derivative
of $\sqrt v$ at $v=p^2$ gives
$$
 \|u_p\|_{2,N}^2\to1/(2p),\qquad
 \mathcal E_N(u_p)\to p/2 .
$$
In fact
$$
 \|u_p-e^{-pz}\|_{q,N}\to0\qquad(q=1,2).                         \tag{2}
$$
Use the upper trials of L15491, main proof §§4–5 and
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces|pieces §1]].
They approach cost $p$ with positive excess over $e^{-pz}$
tending to zero in second norm, by a diagonal choice of
profiles. Their cost above the minimum is exactly the energy
of their difference from $u_p$ plus $p^2$ times its squared
second norm by (1). Thus $(u_p-e^{-pz})_+$ tends to zero in
second norm. Both squared norms tend to $1/(2p)$, using the
measure limit of L15491 §1. The integral of the positive part
of the difference of their squares tends to zero by Cauchy,
so the negative part has the same property. This bounds the
integral of $(e^{-pz}-u_p)_+^2$. The first-norm assertion follows
on compact intervals by Cauchy and then on the half line by
equality of the limiting masses $1/p$.

## 2. Return and transition probabilities

With $p=1$ in (1), $\lambda=1/t_N$ covers all sufficiently
small positive values and $\ln(1/\lambda)\sim2\ln N$. We get
$$
 G_\lambda(m,m)\sim\frac1{md}
       \sqrt{\frac{r\ln(1/\lambda)}{2\lambda}}.                  \tag{3}
$$
Set $a_j=P^j(m,m)$, $U(s)=\sum_{j\ge0}a_j s^j$. Then
$G_\lambda(m,m)=sU(s)$ with $s=(1+\lambda)^{-1}$.
For the first positive return time $\tau$, including a hold,
the return decomposition at $\tau$ gives
$$
 \sum_{j\ge0}s^j\Pr_m(\tau>j)=\frac1{(1-s)U(s)}
 \qquad(0<s<1).
$$
Indeed $U(s)=1+\mathbb E_m[s^\tau\mathbf1_{\{\tau<\infty\}}]U(s)$.
The divergence of $U$ at one gives recurrence.

Both coefficient sequences are nonincreasing. For $a_j$ take
$f=m[\,\cdot=m]$, so $m a_j=\langle f,P^j f\rangle_\mu$.
For $g=P^k f$ the even-to-odd difference times $m$ is
$\mathcal E(g)$. The odd-to-even difference times $m$ is
$(\|g\|_{2,\mu}^2-\|(2P-I)g\|_{2,\mu}^2)/4$.

For clarity we give the step from transforms to coefficients.
If $b_j$ is either sequence, then by (3) and the two generating
functions for every $u>0$
$$
 \sum_{j\ge0}b_j e^{-uj/n}\sim A_n/\sqrt u,\qquad
 A_n=
 \begin{cases}
  \sqrt{rn\ln n/2}/(md) & (b_j=a_j),\\
  md\sqrt{2n/(r\ln n)} & (b_j=\Pr_m(\tau>j)).
 \end{cases}
$$
Place mass $b_j e^{-j/n}/A_n$ at $e^{-j/n}$. All moments of
these measures tend to those of the image of
$e^{-v}dv/\sqrt{\pi v}$ under $v\mapsto e^{-v}$, by taking
$u=1,2,\ldots$. Polynomial approximation on $[0,1]$ therefore
gives weak convergence. On fixed intervals of $j/n$ around one
we may remove the exponential weight, since the limiting
endpoints have zero mass. Average on $[1,1+\delta]$ and
$[1-\delta,1]$, then send $\delta\downarrow0$. Monotonicity
squeezes $nb_n/A_n$ to $1/\sqrt\pi$. Thus
$$
 a_j\sim\frac1{md}\sqrt{\frac{r\ln j}{2\pi j}},\qquad
 \Pr_m(\tau>j)\sim md\sqrt{\frac2{\pi r j\ln j}}.               \tag{4}
$$
The tail has infinite sum, so recurrence is null.

The vector $v_j=P^j f$ has entries
$mP^j(x,m)=xP^j(m,x)$. Its energy is nonincreasing since
$$
 \mathcal E(g)-\mathcal E(Pg)
 =\langle(I-P)g,(I+P)(I-P)g\rangle_\mu\ge0 .
$$
Sum the even-to-odd differences from $k=\lceil j/2\rceil$
through $j$. Monotonicity gives
$\mathcal E(v_j)\ll ma_j/j$. Along any fixed path from $m$
to $y$ the squared difference of endpoint values is bounded
by this energy times path resistance, hence $o((ma_j)^2)$
by (4). This proves the fixed-site conclusion throughout $D$.
Outside $D$ the probability is zero.

## 3. The row on the whole component

For any sequence of integers $j/t_N\to s>0$ let
$$
 H_{j,N}(y)=dNyP^j(m,y),\qquad
 h_s(v)=\frac{e^{-v^2/(4s)}}{\sqrt{\pi s}}\quad(v\ge0).
$$
Reversibility and (4) give
$$
 \|H_{j,N}\|_{2,N}^2=dNm P^{2j}(m,m)
    \longrightarrow\frac1{\sqrt{2\pi s}}
    =\int_0^\infty h_s(v)^2\,dv .
$$
Use (2) to replace the exponential test by $u_p$ and apply
the series for the resolvent. Then
$$
\begin{aligned}
 \langle H_{j,N},e^{-pz}\rangle_N
 &=\frac{\sum_{k\ge0}(1+\lambda_p)^{-k-1}a_{j+k}}
         {G_{\lambda_p}(m,m)}+o(1)\\
 &\longrightarrow\frac p{\sqrt\pi}\int_0^\infty
                e^{-p^2u}(s+u)^{-1/2}\,du\\
 &=\int_0^\infty e^{-pv}h_s(v)\,dv .
\end{aligned}
$$
For the Riemann sum use
$dNm a_{j+k}\to1/\sqrt{\pi(s+u)}$ if $k/t_N\to u\ge0$
and $t_N/(dNmG_{\lambda_p}(m,m))\to p$ by (1).
The tail is bounded by monotonicity and the exponential factor.
For the last identity substitute $\sqrt{s+u}$ on the left and
complete the square on the right.

Positive integer exponentials span a dense subspace in second
norm on $[0,\infty)$. To approximate a continuous compactly
supported function divide by $e^{-v}$, approximate the quotient
uniformly by polynomials in $e^{-v}$ including its zero limit
at infinity, and multiply back. Such continuous functions are
dense. Norms of fixed approximants and their differences from
$h_s$ under $\nu_N$ tend to their Lebesgue norms. The testing
limits and matching norms therefore give
$$
 \|H_{j,N}-h_s(z)\|_{q,N}\to0\qquad(q=1,2).                    \tag{5}
$$
For first norm again use Cauchy on compact intervals and
convergence of total masses, both to one.

## 4. Several dates

Let $S_s$ be the semigroup of the absolute value of Brownian
motion of variance $2$ per unit time. From $v$ it integrates
a test $F$ against the law of $|v+\sqrt2 B_s|$ for standard
Brownian motion $B$. Symmetry gives the semigroup property.
Its kernel on the half line is the sum of the two line heat
kernels at the difference and the sum of the arguments.
In particular it is symmetric, preserves Lebesgue measure,
and is a contraction in second norm. The row at zero is $h_s$.

For continuous $F$ of exponential decay, and $j/t_N\to s>0$,
$$
 \|P^j F(z)-(S_sF)(z)\|_{2,N}\longrightarrow0.                 \tag{6}
$$
By the same approximation and contraction on both sides, it
suffices to take $F(v)=e^{-pv}$. Indeed $S_s$ preserves the
class of continuous functions of exponential decay, by the
Gaussian exponential moments. Use (2) to replace $F(z)$ by
$u_p$. By reversibility,
$$
 P^j u_p=\frac{C_{\lambda_p}}{dN}
           \sum_{k\ge0}(1+\lambda_p)^{-k-1} H_{j+k,N}.
$$
The coefficient times $t_N$ tends to $p$. By (5) this converges
in second norm for $\nu_N$ to the sampled function
$$
 p\int_0^\infty e^{-p^2 u}h_{s+u}(v)\,du=(S_sF)(v).
$$
For the convergence on compact $u$-intervals use the sequential
form of (5) and uniform continuity in second norm of the Gaussian
profiles on compact positive time intervals. Their derivatives
in time there are bounded in absolute value by a fixed integrable
exponential, also bounded in second norm under $\nu_N$.
For the tail use that row norms decrease with time, and the
exponential weight. The same bound applies to the limiting
profiles since their maximum decreases and their integral under
$\nu_N$ is bounded for times at least $s/2$, by comparison of
the decreasing function $h_t(\ln y/N)/y$ with its integral.

For the identity use $S_s h_u=h_{s+u}$ and
$p\int_0^\infty e^{-p^2 u}h_u(v)\,du=e^{-pv}$. The latter
integral equals one at zero and tends to zero at infinity.
For $v>0$ the heat equation and integration by parts show
that its second derivative is $p^2$ times itself. This proves
(6).

Take a product of bounded continuous compactly supported
observations at finitely many ordered positive times. Work
backwards from the last, applying (6) over the gaps. Each
multiplication preserves second-norm convergence by boundedness.
Use (5) at the first date to obtain convergence of expectations.
Tightness of every one-date law follows from (5), and the
initial height tends to zero. This proves convergence of the
finite-dimensional distributions. The jump in height per step
is at most $\ln2/N$. It remains to control excursions between
the observation times, as proved in [[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings|crossings]].
