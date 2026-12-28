---
name: theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_proof
desc: |
  Restart each digit prefix whose partition is the given one and
  apply the limit law for a family with no coalesced pair. A finer
  partition at the restart needs more classes, which costs a
  higher power of the restart date.
tags: []
sources:
  - "u/lean_assurance_lab, The first counted merger in a family of Collatz trajectories, rStation 372, version 1, C1410"
created: 2026-12-24T10:32:24Z
updated: 2026-12-24T10:32:24Z
---

# theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]].
The proof uses
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]
for a family with no coalesced pair, the bounds (3) and (5) in the
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|proof of L14552]]
and the partition at a date from
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]].
Constants in $\ll$ and $O$ may depend on $S$, $Q$ and the exponents
named, never on $t$, $n$ or the digits.

## 1. The partition and one restart

For a finite horizon $n$ it is the same to take $u$ uniform modulo
$2^n$ or to take $u$ with Haar law on the $2$-adic integers and to read
its low $n$ digits. The proof uses the second form, with $T$ extended
to the $2$-adic integers by the same formulas. Write $\mathcal F_t$ for
the information in the low $t$ digits. Put
$p_\alpha(t)=a+J_t(\alpha(u))$ for $\alpha=(a,b)$, the *adjusted count*.

By Section 1 of the proof of L14558, the condition that two maps have
equal sites and equal adjusted counts at date $t$ depends on the low $t$
digits, and it persists at later dates. It is an equivalence relation.
So $\pi_t$ is $\mathcal F_t$-measurable, and for $t\le t'$ every block of
$\pi_t$ lies in a block of $\pi_{t'}$. Two consequences are used below.

* If $\pi_n=Q$ and $\pi_t\ne Q$ for some $t<n$, then $\pi_t$ is
  strictly finer than $Q$ and has at least $j+1$ blocks.
* If $t\le t'\le n$ and $\pi_t=\pi_n=Q$, then $\pi_{t'}=Q$.

**Restart.** Fix $t\ge0$ and a residue $r\in[0,2^t)$, and write
$u=r+2^tV$. Conditional on the low digits $r$ the variable $V$ has Haar
law. The start $\alpha(u)=\alpha(r)+3^a2^tV$ has the same first $t$
parities as $\alpha(r)$, and each step multiplies the change by $1/2$ or
$3/2$. Hence
$$
 T^t\alpha(u)=3^{P_\alpha}V+c_\alpha,\qquad
 P_\alpha=a+J_t(\alpha(r)),\quad c_\alpha=T^t\alpha(r).          \tag{3}
$$
Here $P_\alpha\ge0$ and $c_\alpha$ are integers. Two maps have equal
states at date $t$ exactly when their pairs $(P_\alpha,c_\alpha)$ are
equal. So $L(r)$ in (a) does not depend on the choice of one $\alpha$
from each block. With $J'$ the odd counts of the paths that start from
(3), for $n=t+m$
$$
 Y_\alpha(n)=2\bigl(P_\alpha+J'_m\bigr)-n=Y'_\alpha(m)-t,\qquad
 Y'_\alpha(m)=2\bigl(P_\alpha+J'_m\bigr)-m .                     \tag{4}
$$

## 2. Histories on which $Q$ is already present

Fix $t$ and put $m=n-t$. Let $r$ be a residue with $\pi_t=Q$. Choose
one map from each block, which gives $j$ maps. By (3) their paths after
date $t$ are the paths of the family $3^{P_\alpha}V+c_\alpha$ of L14181,
and the adjusted counts are the ones used there. No two of the $j$ maps
have coalesced at date $t$. By the first section $\pi_n=Q$ holds
exactly when no two of them have coalesced by date $n$, that is, when
the time $\sigma'$ of L14181 for the restarted family exceeds $m$. On
this event $Y^Q(n)$ is the increasing rearrangement of the $j$ numbers
in (4).

L14181 applies since $j\ge3$ and the $P_\alpha,c_\alpha$ are fixed
integers. It gives weak convergence, on $\overline W$, of the finite
measures
$$
 \nu_m(G)=m^{p/2}\,\mathbb E\bigl[\mathbf1_{\{\sigma'>m\}}
            G(Y'(m)^\uparrow/\sqrt m)\bigr]
 \longrightarrow L(r)\,I_j(G)
$$
for bounded continuous $G$. By (4),
$$
 \frac{Y^Q(n)}{\sqrt n}
   =\sqrt{\frac mn}\;\frac{Y'(m)^\uparrow}{\sqrt m}
     -\frac t{\sqrt n}(1,\ldots,1).
$$
At fixed $t$ these maps of $\overline W$ to itself converge to the
identity uniformly on bounded sets, and the measures $\nu_m$ are tight,
since they converge weakly with their total masses. So the images of
$\nu_m$ have the same weak limit. Also $(n/m)^{p/2}\to1$. Summing over
the finitely many $r$ with weight $2^{-t}$,
$$
 \lim_{n\to\infty}n^{p/2}\,
   \mathbb E\bigl[\mathbf1_{\{\pi_t=Q,\ \pi_n=Q\}}
              F(Y^Q(n)/\sqrt n)\bigr]=\Lambda_t(Q)\,I_j(F).       \tag{5}
$$
Each $L(r)$ is finite, so $\Lambda_t(Q)$ is finite.

The same choice of maps gives a second limit. The product $\Delta$ of
the $j$ numbers in (4) vanishes when two of the maps have coalesced,
and a common shift does not change it. So by the definition of $L(r)$
as the limit of $\mathbb E|\Delta(Y'(m))|$,
$$
 \lim_{n\to\infty}\mathbb E\bigl[\mathbf1_{\{\pi_t=Q,\ \pi_n=Q\}}
                 |\Delta(Y^Q(n))|\bigr]=\Lambda_t(Q).              \tag{6}
$$

## 3. The size of a restarted family

Fix one map from each block of $Q$ and call the set of these $j$ maps
$R$. At date $t$ let $\mu\in R$ have the least adjusted count, the first
in a fixed order at a tie. For $\alpha\in R$ put
$$
 g_\alpha=P_\alpha-P_\mu\ge0,\qquad
 I_\alpha=c_\alpha-3^{g_\alpha}c_\mu,\qquad
 D_t=1+\max_{\alpha\in R}\bigl(g_\alpha+\log_2(2+|I_\alpha|)\bigr).
$$
With $v=3^{P_\mu}V+c_\mu$ the sites (3) are $3^{g_\alpha}v+I_\alpha$. The
variable $v$ has Haar law given $\mathcal F_t$, because $3^{P_\mu}$ is a
unit. The adjusted counts are $P_\mu$ plus the counts of the family
$3^{g_\alpha}v+I_\alpha$ with initial counts $g_\alpha$, so the two
families have the same coalescence times and the same differences of
counts.

**Moments.** For every $q\ge1$ and $t\ge1$,
$$
              \bigl(\mathbb E D_t^q\bigr)^{1/q}\ll_q\sqrt t .      \tag{7}
$$
For the gaps, let $a^*$ be the largest difference of two degrees in
$R$. Then $\max g_\alpha\le a^*+2\max_{\alpha\in R}|J_t(\alpha(u))-t/2|$.
Each $\alpha(u)=3^au+b$ has Haar law, because $3^a$ is a unit. So its
parities are independent and fair, and the binomial moments give
$\mathbb E\max_\alpha g_\alpha^q\ll_q t^{q/2}$.

For the intercepts, put
$\Gamma_\alpha=\sqrt{|I_\alpha|/(1+3^{g_\alpha})}$. Up to the sign of
$I_\alpha$ at a tie of the counts, this is the quantity $\Gamma$ of the
pair $\alpha,\mu$ in the paper's `eng_pair_chain`. Part (v) of that
lemma states
$\mathbb E(\Gamma_{t+1}\mid\mathcal F_t)\le\kappa_0\Gamma_t+1$ for the
pair started from its two maps, with an absolute $\kappa_0<1$. So the
sum $\Gamma_*$ of $\Gamma$ over all pairs in $R$ at date $t$ has
$\mathbb E\Gamma_*\ll1$, uniformly in $t$, and
$\Gamma_\alpha\le\Gamma_*$ whichever map is $\mu$. Since
$2+|I_\alpha|\le2\cdot3^{g_\alpha}(1+\Gamma_\alpha^2)$,
$$
 D_t\le 3\bigl(1+\max_\alpha g_\alpha+\ln(1+\Gamma_*^2)\bigr).
$$
The function $(\ln(1+z^2))^q/(1+z)$ is bounded on $z\ge0$, so
$\mathbb E(\ln(1+\Gamma_*^2))^q\ll_q1+\mathbb E\Gamma_*\ll_q1$. This
proves (7).

**Survival after the restart.** By L14552, proof (3), for the $j$ starts
$3^{g_\alpha}v+I_\alpha$ and $m=n-t\ge1$ further digits,
$$
 \Pr(\text{no two maps of }R\text{ have coalesced by }n
          \mid\mathcal F_t)\ll\bigl(D_t/\sqrt{n-t}\bigr)^p .       \tag{8}
$$
The implied constant depends on $j$ only. If two maps of $R$ have
coalesced by date $t$, the left side is zero. By (5) in the same proof,
at fixed $\mathcal F_t$,
$$
 \limsup_{n\to\infty}\mathbb E\bigl[|\Delta((Y_\alpha(n))_{\alpha\in R})|
            \mid\mathcal F_t\bigr]\ll D_t^p .                     \tag{9}
$$
Indeed that estimate, started at a date $j_0$ of order $D_t^2$, bounds
the mean of the product at every date after $j_0$ by a constant times
$A_{j_0}+B_{j_0}+1$, which is $O(D_t^p)$ there. Here $D_t\ge1$.

**Many classes at date $t$.** Let $E_t$ be the event that $\pi_t$ has at
least $j+1$ blocks. On $E_t$ some $j+1$ maps of $S$ have pairwise
different states at date $t$, and then no two of them have coalesced by
$t$. Apply L14552, proof (3), with $j+1$ maps, at date zero and with $t$
digits, to each of the finitely many subsets. Since
$\binom{j+1}2=p+j$,
$$
                    \Pr(E_t)\ll t^{-(p+j)/2}\qquad(t\ge1).         \tag{10}
$$
If $|S|=j$ the event $E_t$ is empty.

**The two factors together.** Let $\epsilon>0$ and take $s>1$ large
enough that $(p+j)/(2s)\le\epsilon$. Use (10), (7) with $q=ps$, and the
Hölder inequality with exponent $s$ on $D_t^p$:
$$
 \mathbb E\bigl[\mathbf1_{E_t}D_t^p\bigr]
   \le\Pr(E_t)^{1-1/s}\,\bigl(\mathbb E D_t^{ps}\bigr)^{1/s}
   \ll t^{-\frac{p+j}2(1-\frac1s)+\frac p2}
   \ll t^{-j/2+\epsilon}.                                         \tag{11}
$$

## 4. Histories on which $Q$ is not yet present

Let $1\le t<n$. If $\pi_n=Q$ and $\pi_t\ne Q$, then $E_t$ occurs by
Section 1, and no two maps of $R$ have coalesced by $n$. Condition on
$\mathcal F_t$ and use (8) and (11):
$$
 n^{p/2}\Pr(\pi_n=Q,\ \pi_t\ne Q)
   \ll\Bigl(\frac n{n-t}\Bigr)^{p/2}\mathbb E[\mathbf1_{E_t}D_t^p]
   \ll_\epsilon\Bigl(\frac n{n-t}\Bigr)^{p/2}t^{-j/2+\epsilon}.     \tag{12}
$$
On the same event $|\Delta(Y^Q(n))|$ is the absolute product for the
maps of $R$. The digits before $t$ take finitely many values, so (9)
gives
$$
 \limsup_{n\to\infty}
 \mathbb E\bigl[\mathbf1_{\{\pi_n=Q,\ \pi_t\ne Q\}}|\Delta(Y^Q(n))|\bigr]
   \ll\mathbb E[\mathbf1_{E_t}D_t^p]
   \ll_\epsilon t^{-j/2+\epsilon}.                                \tag{13}
$$

## 5. The limits

**The constant.** Take $F=1$ in (5). For $t\le t'\le n$ the event
$\{\pi_t=Q,\pi_n=Q\}$ is contained in $\{\pi_{t'}=Q,\pi_n=Q\}$ by
Section 1. So $c_j\Lambda_t(Q)\le c_j\Lambda_{t'}(Q)$. By (12) the two
probabilities differ by at most $\Pr(\pi_n=Q,\pi_t\ne Q)$, so
$$
 0\le c_j\bigl(\Lambda_{t'}(Q)-\Lambda_t(Q)\bigr)
     \ll_\epsilon t^{-j/2+\epsilon}\qquad(1\le t\le t').
$$
The constant $c_j$ is positive, since $\Delta>0$ on $W$. As
$j/2>\epsilon$ for small $\epsilon$, the sequence $\Lambda_t(Q)$ is
bounded, nondecreasing and convergent. Letting $t'\to\infty$ gives the
rate in (a).

**The law.** Let $|F|\le M$. By (5) and (12), for every fixed $t\ge1$,
$$
 \limsup_{n\to\infty}\Bigl|n^{p/2}\mathbb E\bigl[
    \mathbf1_{\{\pi_n=Q\}}F(Y^Q(n)/\sqrt n)\bigr]
    -\Lambda(Q)I_j(F)\Bigr|
 \ll_\epsilon Mt^{-j/2+\epsilon}
     +Mc_j\bigl(\Lambda(Q)-\Lambda_t(Q)\bigr).
$$
The left side does not depend on $t$. Let $t\to\infty$ to get (2). The
function $|\Delta|\prod\varphi$ is symmetric in the coordinates, and the
$j!$ orderings of the coordinates cover $\mathbb R^j$ up to a null set.
So $\int_W\Delta\prod\varphi=\mathbb E|\Delta(Z)|/j!$, which is the
formula for $c_j$. For $j=3$ the integral is $1/(2\sqrt\pi)$ by the
proof of L14181, and division by $0!\,1!\,2!$ gives
$c_3=1/(4\sqrt\pi)$. This proves (b).

**Clause (c).** Equations (6) and (13) give
$$
 \limsup_{n\to\infty}\Bigl|\mathbb E\bigl[\mathbf1_{\{\pi_n=Q\}}
       |\Delta(Y^Q(n))|\bigr]-\Lambda_t(Q)\Bigr|
          \ll_\epsilon t^{-j/2+\epsilon}
$$
for every $t\ge1$, and $t\to\infty$ gives the first assertion. Next let
$|S|=j$ and let $Q$ separate all the maps. If $\pi_n=Q$ then $\pi_t=Q$
for every $t\le n$, since partitions only coarsen. So the event in (5)
does not depend on $t$, and $\Lambda_t(Q)$ does not depend on $t$. At
$t=0$ the only residue is $r=0$, with $\pi_0=Q$ because the maps of $S$
are distinct, and (3) reads $P_\alpha=a$, $c_\alpha=b$. So
$\Lambda_0(Q)$ is the constant $L$ of L14181 for $S$.
