---
name: theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof
desc: |
  Bound a moment before the tilted minimum and clip the paths
  starting there. Compare the signed threshold counts on the
  two boundary intervals in first norm. The exact linear term
  gives the constant in the entropy sum.
tags: []
sources: []
created: 2026-12-25T22:01:59Z
updated: 2026-12-25T22:01:59Z
---

# theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_index|notation of L15317]].
Take the count and splitting identities from
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|the proof of L14411]]
and the integer and Haar estimates from
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|the proof of L14315]].
The tilt is $1/128$ throughout.

## 1. Visits before and after the minimum

Stop at the first date minimizing $2^{j/128}T^jx$ over $j\ge0$.
Write $\pi_y$ for the limiting probability of stopping at $y$.
Let $R_y$ and $V_y$ be the densities of starts visiting $y$
strictly before the stop and at or after it, respectively.
A start can contribute once to each event. By L14411 (5),
$$
\begin{aligned}
 V_y&=\sum_{z:\ \exists j\ge0,\ T^jz=y}\pi_z,\qquad
 \sum_{Tu=y}R_u=R_y+\pi_y,\\
 \lambda_y&=R_y+V_y\quad(y\text{ nonperiodic}),\\
 \lambda_y&=V_y\ge R_y\quad(y\text{ periodic}).
\end{aligned}                                                     \tag{4}
$$
The probability $\pi$ assigns each component its natural density.
For an array $L$ write
$$
 Z(L,t,y)=[L_y>t]-\sum_{Tu=y}[L_u>t],
 \qquad Z_X(L,t)=\sum_{y\le X}Z(L,t,y).
$$
Thus $Z_X(\lambda,t)=Z_X(t)$. We will show for some $0<q<1$
that
$$
 \int_0^1 t^{q-1}\sum_y |Z(\lambda,t,y)-Z(R,t,y)|\,dt<\infty.
                                                                    \tag{5}
$$

First, for some $1<p<2$ we have
$$
 \sum_{Y<y\le2Y}(yR_y)^p\ll Y \qquad (Y\ge1).                     \tag{6}
$$
Indeed L14315 (5) to (8) decomposes the visits strictly before
the stop. The contribution to $R_y$ with indices $j\ge0,k\ge1$
is the sum of $2b_w/w$ over the sites $w$ in L14315 (6), with
$b_w$ bounded absolutely. Here the last odd departure before the
visit is $k$ steps before it, and the first tilted minimum up to
that departure is $j$ steps before the departure. Visits by
initial halvings alone have density zero. The count applies at
periodic $y$ as well. There is no repeat through the stop, so
the same disjoint decomposition counts the pre-stop event there.
Only the reconstruction of $\lambda_y$ in L14315 (8) omits
this contribution on cycles.

Multiply this contribution by $y$. On the uniform integers in
$(Y,2Y]$ its supremum is $O(3^j2^{-k})$ and its mean is
$O((j+1)2^{-\delta j})$ for some $\delta>0$, by L14315 (7).
Its $p$th moment is at most a constant times
$$
               (3^j2^{-k})^{p-1}(j+1)2^{-\delta j}.
$$
Choose $1<p<2$ with $3^{p-1}<2^\delta$. The $p$th roots are
summable over both indices. The triangle inequality gives (6).

By L14315 Section 2, including (9) there, for some $a,b,\xi>0$
$$
 \sum_z\min(\pi_z,t)\ll t^a \quad(0<t\le1),\qquad
 \sum_{Y<y\le2Y}\min(V_y,Y^{-1+\xi})\ll Y^{-b}.                  \tag{7}
$$
By (6), the sites with $R_y>Y^{-1+\xi}$ contribute at most
$O(Y^{-\xi(p-1)})$ to the sum of $R_y$ in the octave.
At the other sites apply (7).
Thus for some $b'>0$ the sum of $\min(R_y,V_y)$ in the octave
is $O(Y^{-b'})$. By Hölder its $q$th powers sum there to
$O(Y^{1-q-b'q})$. Choose $0<q<1$ sufficiently close to one that
$1-q-b'q<0$ and $q>1-a$. Summing over dyadic octaves gives
$$
                      \sum_y\min(R_y,V_y)^q<\infty .             \tag{8}
$$

## 2. Counting mergers after the stop

For $0<t\le1$, clip the masses $V_y$ at $t$. Recall the
finite path argument of L14315 (9). Use finitely many sources
$z$ of weights $\pi_z$, truncating each path to a finite length
and counting each site at most once per path. Denote the resulting
clipped masses by $B_y$. A path visiting $y$ either starts there
or visits a parent. Subadditivity of clipping gives
$$
                 B_y-\sum_{Tu=y}B_u\le\min(\pi_y,t).
$$
The left sides sum to zero since support is finite. Their negative
parts therefore sum to at most $\sum_z\min(\pi_z,t)$. Exhaust
all sources and lengths and use Fatou's lemma on the negative
parts. The same bound holds with $B_y=\min(V_y,t)$.

At a vertex with two parents of $V$ mass above $t$, this negative
part is $t$. The number of such mergers is $O(t^{a-1})$ by (7).
Also $tN(t)\le\sum_z\min(\pi_z,t)$ by grouping sources in each
component. The marked forest argument in L14411, under
“The threshold count”, applies to $V$. Indeed the sites of mass
above $t$ form a forward closed set covered by finitely many
paths after retaining sources of total mass greater than $1-t$.
Along each escaping ray $V_y$ tends to the component mass,
since any finite set of its sources eventually joins the ray.
On each cycle $V_y$ is the full component mass. Truncating the
marked rays after their mergers thus gives
$\sum_y Z(V,t,y)=N(t)$ with finite support. Each negative term
is a merger. Consequently
$$
                    \sum_y|Z(V,t,y)|\ll t^{a-1}.                \tag{9}
$$

For $A\ge B\ge0$ with $A+B\le1$ the function
$[A+B>t]-[A>t]-[B>t]$ has absolute value one on $[0,B)$
and $[A,A+B)$, zero elsewhere for $t\ge0$. Its absolute integral
against $t^{q-1}$ is at most $2B^q/q$ by concavity.
Apply this to $R_y,V_y$ in decreasing order at nonperiodic
sites. At a periodic site (4) gives
$[\lambda_y>t]-[R_y>t]-[V_y>t]=-[R_y>t]$, with absolute integral
$\min(R_y,V_y)^q/q$. Count each site at itself and at its image.
Now (8), (9), and $q>1-a$ prove (5).

At every fixed $t>0$ the two local threshold differences for
$\lambda$ and $R$ have finite support and their sums are $N(t)$
and zero by L14411 (1) and the stopped count there. Hence (5)
and dominated convergence give
$$
 \int_0^1 t^{q-1}
 |Z_X(t)-Z_X(R,t)-N(t)|\,dt\to0 .                                 \tag{10}
$$
For $t\ge1$ the discrepancy vanishes. This controls both $w(t)$
and $|1+\ln t|$ on $(0,1]$, each $O(t^{q-1})$. Also
$\int_0^1 t^{q-1}N(t)\,dt<\infty$ by (7), so
$\sum_C d_C^q<\infty$.

## 3. The two boundary intervals

Summing over the sites through $X$ cancels each term for which
the site and its image both lie below or at $X$. For any test
$f$ we obtain
$$
\begin{aligned}
 F_X(f,R)&=\sum_{y\le X}\left(f(R_y)-\sum_{Tu=y}f(R_u)\right)\\
 &=\sum_{\substack{(2X-1)/3<y\le X\\y\text{ odd}}}f(R_y)
 -\sum_{\substack{X<y\le2X\\y\text{ even}}}f(R_y).
\end{aligned}                                                     \tag{11}
$$

For a uniform $y$ on either boundary interval with its indicated
parity, couple $y$ to $(v,z)$. Take $v$ and $z$ independent
of each other, with $v$ uniform on $(2/3,1]$ or $(1,2]$
respectively and $z$ Haar ternary. For some $e>0$, outside probability $O(X^{-e})$,
$$
 |y/X-v|\ll X^{-e},\qquad
 |yR_y-W(z)|\ll W(z)/\ln X+X^{-e}.                                 \tag{12}
$$

Here are the details of the coupling. Use
$J=\lfloor\epsilon\log_2 X\rfloor$ from L14315 (15), choosing
$\epsilon$ sufficiently small, and put $m=129J+1$.
The comparison function $G_J$ there uses only $m$ trits.
Each band is contained in an octave of comparable size, and
changing $J$ by a bounded amount is allowed in that comparison
as in L14315 Section 4. Each prescribed parity still uses a
positive fraction of the octave.

Partition the real interval for $Xv$ into blocks with integer
endpoints of length $2\cdot3^m$ and at most two incomplete
ends. Use blocks of the form $(l,l+2\cdot3^m]$ contained
also in the boundary interval for $y$. On each full block
match the uniform integer of the required parity to the unique
one in the trit class of $z$. This gives the correct conditional
law on the block. The block probabilities under the two
marginals are proportional to the same lengths, up to their
normalizations. Match their common masses and couple the
remainders arbitrarily. The unmatched probability is
$O(3^m/X)$, a power saving.

L14315 (15) compares both $y\lambda_y$ and $W(z)$ to this same
$G_J$ with errors $O(G_J/J+X^{-e})$ outside a set of probability
$O(X^{-e})$, decreasing $e$ if needed. Absorb the relative error
using the bound for $W$. By L14315 Section 2, periodic sites
have probability $O(X^{-e})$. Its estimate (9) and the argument
following it give $yV_y\le X^{-e}$ outside probability
$O(X^{-e})$, with $V$ denoted by $M$ there. This proves (12)
using (4).

The $p$th moments of $XR_y$ and $W(z)/v$ are uniformly bounded
by (6) and the inverse square tail in L14315 (17). Hölder bounds
the contribution from the exceptional set in (12) by a negative
power of $X$. Since $v$ and $y/X$ are bounded away from zero,
$$
                  \mathbb E|XR_y-W(z)/v|\ll1/\ln X.              \tag{13}
$$
Two threshold indicators for nonnegative numbers differ in
first norm by their distance. Apply (13) to (11), using the
counts $X/6+O(1)$ and $X/2+O(1)$ in the two bands. The rounding
errors cost $O(1/X)$ in first norm by the bounded first moments
after scaling. Thus
$$
 \int_0^\infty |Z_X(R,t)+Xh(Xt)|\,dt\ll1/\ln X.                   \tag{14}
$$
On $0<t<X^{-2}$ both terms are $O(X)$, so inserting $w(t)$
costs $O(X^{-1}(1+\ln X)^\beta)$ there. Elsewhere
$w(t)\ll(1+\ln X)^\beta$. This gives a weighted error tending
to zero for $\beta<1$. Combining with (10) proves (1).

For $f$ in (2), pair the signed discrepancy in (1) with $f'(t)$.
The integrals converge absolutely by (10), the finite sum for
$Z_X(t)$, and the finite first moment of $W$ on each band
together with integrability of $w$ at zero. Integrating each
threshold up to its level gives (2). For the converse take
$f$ to be the integral from zero of $w$ times the sign of the
discrepancy. This admissible test may depend on $X$.

## 4. The signed entropy sum

Pair (10) with $1+\ln t$ to get
$$
 F_X(u\mapsto u\ln u)=\sum_C d_C\ln d_C+
                         F_X(u\mapsto u\ln u,R)+o(1).
$$
For the identity function, (4) gives
$$
 F_X(\mathrm{id},R)=-\sum_{y\le X}\pi_y=-1+O(X^{-a'})
$$
for some $a'>0$. Indeed L14315 Section 2 bounds the number of
possible stopping sites through $Y$ by $O(Y^{1-\delta_2})$
with $\delta_2>0$, and its Section 1 gives $\pi_y\ll1/y$. Sum the
tail over dyadic octaves.

Apply (11) to $u\mapsto(Xu)\ln(Xu)$ and divide by $X$.
The bounded $p$th moments used in (13) give uniform integrability
of $u\ln u$ on the scaled variables. Thus (13) and continuity
including at zero yield
$$
\begin{aligned}
 F_X(u\mapsto u\ln u,R)
 &=-\ln X\,F_X(\mathrm{id},R)\\
 &\quad+D\,\mathbb E[(W/v)\ln(W/v)]+o(1).
\end{aligned}
$$
By L14315 (14), $\mathbb EW=1/c$. The two elementary integrals
are $D(1/v)=-c$ and
$D((-\ln v)/v)=(\ln^2(3/2)+\ln^2 2)/4$.
Substitution proves (3).
