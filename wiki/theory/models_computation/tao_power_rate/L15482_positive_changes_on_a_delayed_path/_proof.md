---
name: theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_proof
desc: |
  Weight future visits by a summable function that decays slowly
  at first. Partial summation keeps nonunit contributions
  nonnegative up to an absorbable error. A finite truncation
  then tests one delayed path.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_proof

***

We prove the [statement](_index.md). The inputs are
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|the strict arrival and head estimates of L13901]]
and, for the final parity comparison, the reciprocal increment in
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]].
Write $\delta_y$ for a unit mass and $\|\cdot\|_1$ for the sum
of absolute masses. Put $E_\alpha(t)=\exp(-\alpha\ln^2 t)$ for
$t\ge2$. We write $E=E_\lambda$ and may first take a slightly
larger exponent below $\lambda_*$ to absorb a fixed rescaling
of $t$ or a polynomial factor.

## 1. The signed and positive rows

Fix $0<\sigma\le1/128$. Use the heads $\mathcal H$, unit heads
$\mathcal H^*$, strict arrivals $\Gamma_v(h)$, and weights $a_v$
of the statement. A head is odd since a halving reduces tilted
height. Write $g_v(h)=\Gamma_v(h)-\Gamma_v(h-1)$ for $h\ge0$.
For every fixed $0<\alpha<\lambda_*$, equations (1), (3), and
the paragraph following (4) of the signed row proof give
$$
 \begin{aligned}
 &\sup_{v}\sum_{h\ge k}|g_v(h)|\ll E_\alpha(k)
       \quad(k\ge2),\qquad
   \sup_v\sum_{h\ge0}|g_v(h)|\ll1,\\
 &a_v\asymp 1/v\quad(v\in\mathcal H^*),\qquad
   \Gamma_v(h)=2^{-h}\quad(3\mid v,\ h\ge0),\\
 &\sum_{v\in\mathcal H,\ v>V}1/v\ll V^{-\delta}
                   \quad(V\ge1)
 \end{aligned}                                                     \tag{1}
$$
for some $\delta>0$. The first norm includes $g_v(0)=1$ and
$g_v(1)=-1/2$. For the latter identity the odd parent, when
present, is too small to be strict. By (7) of the same proof,
$$
 D_n=\sum_{v\in\mathcal H}\frac1v
       \sum_{0\le h\le n}g_v(h)\delta_{T^{n-h}v}
       +O_{\ell^1}(E_\alpha(n)).                                 \tag{2}
$$
Indeed restore $v>2^{\sigma n/4}$ and $h\ge\lceil n/2\rceil$
using (1) at an exponent above $\alpha$. Thus
$\sup_n\|D_n\|_1<\infty$.

Set $\rho_n=\sum_{w\in\mathcal H^*}a_w\delta_{T^n w}$.
Its mass equals $c$. More generally, the total of the $a_w$
in each component $C$ under meetings at possibly unequal dates
is $c d_C$, where $d_C$ is its natural density. To see this,
apply (2) to the indicator of $C$ and let $n\to\infty$ by
absolute summability. In
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (3), (5), and (6)]]
the same $D_n$ for $n\ge3$ sums the transported source masses
at dates $n-1-i$ for $0\le i<n$, restricted to $y\le2^n$.
A fixed source site $x$ eventually survives this restriction
since $T^jx+1\le(3/2)^j(x+1)$. The absolute source sum is
finite, so the limit is $c d_C$. The densities sum to one.

For a unit head let $w=v$ and $d=0$. For any other head
take the first global minimum of $2^{\sigma i}T^i(Tv)$,
starting from $Tv$, and let $w=T^dv$ be its site, counting
the initial step in $d$. The minimum exists since sites are
positive. All sites from $Tv$ on are units in this case, so
$w\in\mathcal H^*$. The joint estimate (12) in the signed row
proof gives some $\eta>0$ with
$$
             \sum_{v\mapsto(w,d)}1/v\ll e^{-\eta d}a_w             \tag{3}
$$
uniformly in both $w$ and $d$.

## 2. Functions that decrease slowly along a path

Take $\lambda<\lambda'<\lambda''<\lambda_*$. For $H\ge1$ put
$$
 \psi_H(j)=\exp\big(-\lambda'(\ln^2(\mathrm e+j/H)-1)\big)
       \qquad(j\ge0).
$$
Here $\mathrm e=\exp(1)$. Write $\psi=\psi_H$. It decreases
from one, and $\psi(i+j)\ge\psi(i)\psi(j)$ since $-\ln\psi$
is concave and vanishes at zero. It has all polynomial moments.
For each fixed $H$, $\psi(j)\ll E(j)$ for $j\ge2$.

Suppose $0\le f\le1$ and $f(T^j y)\ge\psi(j)f(y)$ for every
$y$ and every $j\ge0$. For $v\in\mathcal H$, $0\le h\le n$, set
$$
 f_h=f(T^{n-h}v),\qquad z_h=\psi(1)^h f_h .
$$
Then $f_h\le f_0/\psi(h)$ and $z_h$ is nonincreasing.
By (1) at $\lambda''$,
$$
 \sum_{h=0}^n|g_v(h)|f_h\ll f_0,\qquad
 \sum_{h=0}^n|g_v(h)|(f_h-z_h)\le\epsilon_H f_0,
       \qquad\epsilon_H\longrightarrow0.                        \tag{4}
$$
For both sums the terms with $h\ge2$ after removing $f_0$
are bounded by a constant times $E_{\lambda''}(h)/\psi_1(h)$,
a summable sequence independent of $v,n,f,H$. In the second
sum there is also a factor $1-\psi_H(1)^h$ tending to zero
at each fixed $h$.

For unit heads, $\Gamma_v(h)\ge\gamma>0$ uniformly in $v,h$.
Indeed its limit $v a_v$ is bounded below and convergence is
uniform by (1). At bounded $h$ the all-even strict arrival from
$2^h v$ gives at least $2^{-h}$. For all heads partial
summation gives
$$
 \begin{aligned}
 \sum_{h=0}^n g_v(h)z_h
  &=\Gamma_v(n)z_n+\sum_{h=0}^{n-1}\Gamma_v(h)(z_h-z_{h+1})\\
  &\ge\gamma[3\nmid v] f_0 .
 \end{aligned}
$$
In particular nonunit heads have a nonnegative sum here.
Their errors in (4) can also be charged to unit heads. By (3)
and $f(T^n v)\le f(T^n w)/\psi(d)$,
$$
 \sum_{v\in\mathcal H}\frac{f(T^nv)}v
 \ll \rho_n(f)\sum_{d\ge0}e^{-\eta d}/\psi_1(d)
 \ll \rho_n(f).
$$
All constants in this bound are independent of $H$. The sum
over unit heads alone is comparable to $\rho_n(f)$ by (1).
Take $H$ large enough to absorb (4) in the lower bound and
fix it. Equation (2) now yields constants $b,B>0$ such that
$$
 b\rho_n(f)-O(E(n))\le D_n(f)
       \le |D_n|(f)\le B\rho_n(f)+O(E(n)),                     \tag{5}
$$
where $|D_n|$ takes the absolute value at each site.

## 3. Tests on one segment

For any set $Y$ of positive integers put
$$
 f_Y(z)=\sup_{j\ge0}\psi(j)[z\in T^jY],\qquad
 f_{Y,u}(z)=\max_{0\le j<u}\psi(j)[z\in T^jY].
$$
The product inequality for $\psi$ gives the hypothesis of
(5) for $f_Y$. It is one on $Y$, and the uniform cost of
truncating it is at most $\psi(u)$. Since $\|D_n\|_1$ is
bounded, for $n\ge u\ge2$ this gives
$$
 b\rho_n(Y)\le D_n(f_{Y,u})+O(E(u)),\qquad
 \sum_z f_{Y,u}(z)\le |Y|\sum_{j\ge0}\psi(j)                  \tag{6}
$$
with the last bound used for finite $Y$. The test takes a
maximum even where a path visits the same site many times.

Take $\sigma=1/128$ and a start $x$ with $\tau(x)>n+u$.
Strip its initial halvings and take the next odd step.
This gives a unit of size at most $2x$ within $1+\log_2 x$
steps. Take the first global tilted minimum from there. Since
all sites are positive, this takes at most $128\log_2(2x)$
more steps. Thus we reach $w=T^d x\in\mathcal H^*$ with
$w\le2x$ and $d\le129\log_2(2x)$.

If $u<2d$, then $1/x\le2\cdot2^{-u/258}\ll E(u)$.
We may also absorb $u<4$ in the error. Otherwise take
$r=u-d\ge u/2$ and $Y=\{T^n w\}$ in (6), using $r$
instead of $u$ and an initial exponent strictly between
$\lambda$ and $\lambda_*$ in place of $\lambda$. The
resulting error is $O(E(u))$. We have $\rho_n(Y)\ge a_w\gg1/x$.
All tested sites are $T^{n+j}x$ with $d\le j<u$ and exceed
two, since a visit to two would give a visit to one by $n+u$.
Bounding the positive part by its maximum on the segment and
using the second estimate in (6) proves the path bound.
For a miss $m$, choose
$u=\lceil\exp(C\sqrt{\ln(2m)})\rceil$. A sufficiently large
fixed $C$ makes the error at most half the required lower
bound for every $m$, proving the stated consequence.

## 4. Limiting norms

Use the classes $[v,h]$ of the statement on all positive starts.
Equality of the two delayed paths once both are defined persists
forever. The map $S[v,h]=[Tv,h]$ is a permutation with inverse
$[v,h]\mapsto[v,h+1]$, since both operations preserve eventual
equality and $[Tv,h+1]=[v,h]$. Misses form a union of classes
invariant under $S$ and its inverse. By (1) both class sums
$a(\xi)$ and $\nu(\xi)$ converge absolutely, including the
sum over classes.

Keep a finite list of pairs $(v,h)$ in (2) at a cost as small
as desired in total absolute mass. At sufficiently large $n$
every listed path hitting one contributes only at $1,2$.
On the remaining list, precisely the pairs in a common class
give equal sites. Thus the norms outside $1,2$ and the norms
of the positive part there equal those of the corresponding
finite class sums. The error in any of these norms, including
the supremum, is at most the omitted absolute mass plus the
error in (2). Let this cost tend to zero to obtain both limits.

Given $[v,h]=\xi$, the head $w=T^dv$ in (3) has
$[w,0]=S^{d+h}\xi$. Therefore
$$
 |\nu(\xi)|\ll\sum_{j\ge0}\psi(j)a(S^j\xi).
$$
Indeed for $d+h=j$ the weight after grouping by $(w,d)$
is bounded by a constant times
$e^{-\eta d}\sup_v |g_v(h)|$. In the sum over $d+h=j$ use
either $d\ge j/2$ or $h\ge j/2$. By (1) at $\lambda''$ this
gives $O(\psi(j))$.

For the reverse inequality on a missed class $\xi$ put
$\phi(\zeta)=\sup_{j\ge0}\psi(j)[\zeta=S^j\xi]$ and apply
(5) to $f(y)=\phi([y,n])$. Its hypothesis holds since a step
on $y$ induces $S$. Also $[T^{n-h}v,n]=[v,h]$ for $n\ge h$.
Pass to the limit in (2) by absolute summability. We obtain
$$
 b a(\xi)\le \sum_\zeta \nu(\zeta)\phi(\zeta)
         \le \sum_{j\ge0}\psi(j)\nu_+(S^j\xi).
$$
Take norms in both estimates using the triangle inequality
and the fact that $S$ permutes the classes. This proves the
comparisons. By §1 the sum of $a$ is $c$ times the total
density of misses. For the least miss $m$ the unit head
reached in §3 has $a_w\gg1/m$, so $\|a\|_\infty\gg1/m$ at
this tilt.

## 5. The parity sum

Write $\varepsilon(y)=2[y\text{ odd}]-1$. The increment
comparison of
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_proof|L15479, proof §2 at constant weight one]]
and (2) at $1/128$ give
$$
 B_n-B_{n-1}=D_n(\varepsilon)+O((1+n)^{-3}).
$$
We may now expand $D_n$ at any fixed tilt by (2). More
generally, as measures with bounded first norm error,
$$
 \sum_{n=1}^N D_n
     =\sum_{w\in\mathcal H^*} a_w
                 \sum_{j=0}^{N-1}\delta_{T^j w}+O_{\ell^1}(1). \tag{7}
$$
Indeed each $(v,h)$ contributes over the dates
$\max(0,1-h)\le j\le N-h$ of its path. Changing these to
$0\le j<N$ costs at most $2(1+h)$ terms including when
$h>N$. Sum this bound against $|g_v(h)|/v$ by (1), and
telescope $\sum_h g_v(h)/v=a_v$. This proves (7), as
the errors in (2) are summable.

Testing (7) with $\varepsilon$ and using alternation on the
ordinary cycle yields
$$
 |B_N|\le\sum_{w\in\mathcal H^*}a_w\min(N,\tau(w))+O(1).
                                                                   \tag{8}
$$
In particular $\limsup_N |B_N|/N\le\sum_\xi a(\xi)$ by
dominated convergence. By the lower delay comparison of
L15479 at $1/128$, the lower limit of $B_N/N$ is at least
a positive constant times the density of misses.

Suppose $\sum_{v\in\mathcal H}v^{-p}<\infty$, $0<p<1$.
For every $p>H_2(1/\log_2 3)$ below one such a tilt exists
by (5) of the signed row proof of L13901. In (8) bound the
first $n+u$ terms per path by $c(n+u)$ in total. The heads
above $M$ have total weight $O(M^{p-1})$ by (1). The remaining
contribution is at most $N\rho_n(Y)$ with
$$
 Y=\{T^n w:w\in\mathcal H^*,\ w\le M,\ \tau(w)>n+u\}.
$$
Membership of $w$ in $\mathcal H$ can be checked through
$\lceil\sigma^{-1}\log_2 w\rceil$ steps since every later
tilted value is at least $w$. All sites tested by $f_{Y,u}$
are above two, and $|Y|\ll M^p$. By (6), orthogonality
identifies the required signed test as the integral in the
statement, which is real. For the alternative with $Q_n$
take $L=\lceil M^p\rceil$. The test is bounded by one and
its counting sum is $O(L)$. Outside the $L$ largest positive
entries each positive entry is at most $Q_n(L)/L$. Hence
$D_n(f_{Y,u})\le O(Q_n(L))$, giving the claimed bound.
