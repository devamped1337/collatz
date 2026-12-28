---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leading_term
desc: |
  Compare a narrow band of row heights with the density on
  slightly wider limits. A lower bias rules out late crossings,
  and a convex truncation controls the projection loss.
tags: []
sources: []
created: 2026-12-26T08:13:13Z
updated: 2026-12-26T08:13:13Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leading_term

***

For [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|L15437]]. Assume $B_r=1$ and $C<\infty$.
Use the [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|scalar recurrences and rates]].
By [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]] we have weak $L^r$ for $f$ and

$$
                \int\min(f,T)^r\,du\sim (C/\nu)\ln T.             \tag{12}
$$

We need no higher overlap estimate.

## 1. Two bounds

For a bounded source $v$ put $B_0=\|v\|_\infty$,
$b_0=\|v\|_1$. On any root set $E$ the absolute contribution
of a word of count $j$, integrated on $E$, is at most its
bit probability times $\min(b_0,B_0 P_j\mathbf1_E)$ on its
image ball. This uses the change of variables on the whole
ball. Integrating over actual continuations of any prefix-free
collection, including a subcollection of the hits, gives

$$
 \int_E |Z_k(p,v)|\,du
 \le\int f\min(b_0,B_0\sup_j P_j\mathbf1_E)\,du
 \ll B_0^{1-1/r}b_0^{1/r}|E|^{1-1/r}.                            \tag{13}
$$

Here $|E|$ is Haar measure. Indeed the weak tail gives
$\int_S f\ll |S|^{1-1/r}$ for every set $S$. Integrate over
levels $0<t<b_0$, using the maximal bound $B_0|E|/t$ for
the set size. Taking $E$ to be a superlevel set gives a
tail bound $O(B_0^{r-1}b_0 T^{-r})$ at height $T$.
As the supremum is at most $3^k B_0$, tail integration gives

$$
 \limsup_k k^{-1}\int |Z_k(p,v)|^r\,du\ll B_0^{r-1}b_0.           \tag{14}
$$

For projections use
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
at $s>r$. The geometric gap probabilities $p q^{j-1}$ have
an exponential tail, and the density conversion multiplies
the counting power sum by $3^{(s-1)n}$. Thus

$$
 \lim_n n^{-1}\ln\int W_n^s\,du
        =\ln\frac{3^{s-1}p^s}{1-q^s}=:\psi(s)
$$

since $B_s>1$. We have $\psi(r)=0$, $\psi'(r)=\nu/\theta$.

## 2. The projection and its Jensen loss

For $d>\nu/\theta$ choose $s>r$ with $\psi(s)<d(s-r)$.
Above $T=e^{dn}$ the $r$th moment of $W_n$ is exponentially
small. Use $J_T^*$ equal to $v^r$ for $0\le v\le T$ and
extended by its tangent line. By convexity,

$$
 \int W_n^r\,du\le\int J_T^*(W_n)\,du+o(1)
        \le\int J_T^*(f)\,du+o(1)
        =\int\min(f,T)^r\,du+O(1).
$$

Indeed $T^{r-1}\int(f-T)_+\,du=O(1)$ by weak $L^r$.
Divide by $n$ and decrease $d$ to $\nu/\theta$ in (12).
With the lower bound in the scalar proof this gives (2)
for the projections.

For $T=e^{bn}$, $0<b<\nu/\theta$, we obtain

$$
 \int\big(J_T^*(f)-J_T^*(W_n)\big)\,du=o(n),\qquad
                 \int_{2W_n\le f\le T} f^r\,du=o(n).              \tag{15}
$$

Indeed for $T'>T$ the difference $J_{T'}^*-J_T^*$ is convex
by inspection of its derivative. The first loss is therefore
at most the loss for $T'=e^{dn}$ with $d>\nu/\theta$.
Divided by $n$ the latter tends to
$(d-\nu/\theta)C/\nu$ by the preceding estimates. Decrease
$d$ to $\nu/\theta$. One may subtract
$(J_T^*)'(W_n)(f-W_n)$ inside the first integral without
affecting it. The resulting integrand is nonnegative and
at least $(1-(1+r)2^{-r}) f^r$ on $2W_n\le f\le T$.
This gives the second assertion.

## 3. Early crossings on one band

Use a locally constant real source and write $Z=Z_k^a(p,g)$,
$\Lambda=\nu/(1+a\theta)$. For $0<x<\Lambda$,

$$
 \beta(x)=\frac{p+(\theta-p)x/\nu}{1+ap}>\frac{\theta x}{\nu},
$$

since the difference is $p(1-x/\Lambda)/(1+ap)$. Take
$0<x_0<x_1<\Lambda$ close enough to choose

$$
             \theta x_1/\nu<\lambda_0<\beta<\beta(x_0).
$$

Let $n=\lfloor\lambda_0 k\rfloor$ and
$E=\{e^{x_0 k}\le |Z|\le e^{x_1 k}\}$. We have
$|E|\ll_g e^{-r x_0 k}$ and $\int |Z|^r\,du\ll_g k$ by
(13) and (14).

Take $\epsilon>0$ small compared with $\beta-\lambda_0$.
Call a word early if it reaches its $n$th one by cost
$(1-\epsilon)k$. Write $Z=Z_e+Z_l$ for the early and late
parts. Each late word has count $j\le\beta k$ for large $k$,
as there are at most $\epsilon k+2$ subsequent letters.
We claim

$$
                          \int_E |Z_l|^r\,du\ll e^{-c k}.          \tag{16}
$$

Take $p'<p$ close to $p$, $q'=1-p'$, with critical order
$r(p')$. At count $j$ the ratio of weights is

$$
 (q/q')^k\left(\frac{p(q')^{1+a}}{p'q^{1+a}}\right)^j
   \le e^{kD},\qquad
 D=\ln(q/q')+\beta\ln\frac{p(q')^{1+a}}{p'q^{1+a}} .
$$

As $p'\uparrow p$,

$$
 \frac D{p-p'}\to\frac{(1+ap)\beta-p}{pq},\qquad
 \frac{r(p')-r}{p-p'}\to\frac{r(\theta-p)}{pq\nu}.
$$

The second follows by differentiating $B_{r(p)}(p)=1$.
Here $\theta>p$ since $3p>1$. The inequality
$\beta<\beta(x_0)$ yields $sD<(s-r)x_0$ at $s=r(p')$
to first order. Decrease $s$ a little, keeping $s>r$.
The full row at $p'$ has bounded $L^s$ norm by the strict
test, so $\|Z_l\|_s\ll_g e^{kD}$. Hölder on $E$ gives (16).

Use prefixes $w$ ending at that $n$th one by the specified
cost. In the notation of the scalar proof,

$$
 \begin{aligned}
 Z_e&=\sum_w a(w)\mathbf1_{[w]} Z_{k-c(w)}(p,g)\circ T_w,\\
 f_e&=\sum_w a(w)\mathbf1_{[w]} f\circ T_w\le f.
 \end{aligned}
$$

The prefixes describe disjoint events. Their remaining costs
are at least $\epsilon k$. Thus on every depth-$n$ cylinder $I$
and for every $D>0$,

$$
              \int_I |Z_e-m f_e|\,du\ll_{D,g}
                                    k^{-D}\int_I W_n\,du .         \tag{17}
$$

Apply [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records|the first norm approximation]] after
the change of variables on each whole image ball. The sum
of the prefix probabilities for this cylinder is at most
its original mass.

## 4. The band integral

Let $E_b=E\cap\{W_n<|Z|/k^2\}$ and
$h=|Z|^{r-1}\mathbf1_{E_b}$. Every completed early word
has count between $n$ and $k$. As in (13),

$$
 \int h|Z_e|\,du\le\|g\|_\infty\int f\,\mathcal M h\,du,\qquad
                 \mathcal M h=\max_{n\le j\le k}P_j h.
$$

Choose $0<\eta<x_0$ with $x_1+\eta<\lambda_0\nu/\theta$.
Write $T_-=e^{(x_0-\eta)k}$, $T_+=e^{(x_1+\eta)k}$.
The integral on the right is $o(k)$.

* Below $T_-$ use $\|\mathcal M h\|_1\le(k+1)\|h\|_1$ and
  $\|h\|_1\le e^{-x_0 k}\int_E |Z|^r\,du$. Above $T_+$ use
  $\|\mathcal M h\|_\infty\le e^{(r-1)x_1 k}$ and
  $\int_{f>T_+} f\,du\ll T_+^{1-r}$.
* Where $2W_n\le f\le T_+$ use (15) with $b$ strictly between
  $(x_1+\eta)/\lambda_0$ and $\nu/\theta$. The restricted
  $r$-norm of $f$ is $o(k^{1/r})$, and the maximal inequality
  gives $\|\mathcal M h\|_{r/(r-1)}=O(k^{1-1/r})$.
* Where $f\le2W_n$ use
  $\int W_n\mathcal M h\,du\le(k+1)\int W_n h\,du$ since
  $P_jW_n=W_n$ throughout the maximum. This costs at most
  $(k+1)k^{-2}\int_E |Z|^r\,du$.

Together with (16) and Hölder this gives
$\int_{E_b}|Z|^r\,du=o(k)$. On $E\setminus E_b$ we have
$|Z|^{r-1}\le k^{2(r-1)}W_n^{r-1}$. Multiply (17) by this
cylinder bound and sum, taking $D>2(r-1)$. The total cost
is $o(k)$ by (2) for projections. Use (16) again and $f_e\le f$
to obtain

$$
 \int_E |Z|^r\,du\le |m|\int_E |Z|^{r-1} f\,du+o(k).
$$

Discard the ranges below $T_-$ and above $T_+$ as before.
Hölder bounds the remaining integral by

$$
 \left(\int_E |Z|^r\,du\right)^{1-1/r}
              \left(\int_{T_-\le f\le T_+} f^r\,du\right)^{1/r}.
$$

The integral in the second factor equals
$k(x_1-x_0+2\eta)C/\nu+o(k)$ by (12), since the clipped tails
and any endpoint atoms cost $O(1)$ by weak $L^r$.
Divide by $k$, take the upper limit, and let $\eta\downarrow0$.
This gives

$$
      \limsup_k k^{-1}\int_E |Z|^r\,du
                      \le |m|^r(x_1-x_0)C/\nu .                   \tag{18}
$$

## 5. All heights and bounded sources

For small $\eta'>0$ partition $[\eta',\Lambda-\eta']$ into
finitely many bands admitting Section 3. The two regions
$|Z|\le e^{\eta' k}$ and
$e^{(\Lambda-\eta')k}\le |Z|\le e^{(\Lambda+\eta')k}$
cost $O_g(1+\eta' k)$ by (13). The higher part costs
exponentially little. Indeed the rate in (1) for the full
row at $s>r$ is $\rho_s$ with
$(\ln\rho_s)'|_{s=r}=\nu/(1+a\theta)$ by implicit
differentiation. Take $s$ close enough to $r$ and use
$|Z|\le\|g\|_\infty Z_k(p,1)$.

Sum (18) and send $\eta'$ to zero. This is the required
upper bound for every locally constant source. The lower
bound for the full row and the upper bound for
$g-\int g\,du$ give equality by the triangle inequality.
Finally approximate any bounded $g$ by $P_j g$. The first
norm error tends to zero with bounded supremum. Apply (14)
to that error and the triangle inequality after dividing
norms by $k^{1/r}$. This proves (2).
