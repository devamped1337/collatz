---
name: theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_proof
desc: |
  Pad shorter words inside a fixed forward class. Estimate the
  entropy of the next gap by a geometric law with a predicted
  mean, then pass from that gap to the next trit.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_index|statement]]
and entropy in bits. The two bounds on acquiring a partner
below are the only parity word inputs. Constants in
$E(t)=C\exp(-c\ln^2(t+2))$ can change between uses. Fixed
polynomial factors and sums over indices at least $t$
preserve this form of bound.

## 1. A word of random duration

For a binary word $w$ with one positions
$0\le i_1<\cdots<i_a$ put
$$
                  B(w)=\sum_{j=1}^a 2^{i_j}3^{a-j}.
$$
This is the additive numerator for the shortcut
$T(2x)=x$, $T(2x+1)=3x+2$. Partners have equal length,
equal count $a$, and equal $B$ modulo $3^a$. Appending a
common bit $e$ to words of length $j$ replaces each $B$
by $3^eB+2^j e$. Thus appending or deleting a common
final bit preserves partnership and $(B-B')/3^a$.
At fixed count $B$ determines the one positions by
reading the lowest binary valuation and subtracting
that term repeatedly. Consequently a partner with
different last bit gives a new difference at this step.

For independent bits of bias $p\in[.62498,p_{\max}]$
the probability of such a partner at step $j$ is bounded by
$$
                             E(j).                           \tag{1}
$$
Indeed
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_proof|L14108, Section 7]]
gives the change bound on $[.62498,.631]$, and
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|L14106, Sections 1 and 3]]
covers $p\ge\log_3 2$ up to any fixed upper bound below one.
The intervals overlap since $2^{1000}<3^{631}$.

Fix $m>0$. Encode the gaps in order
$G_m,\ldots,G_1,G_{m+1},\ldots,G_n$, using a one followed
by $g-1$ zeros for a gap $g$. Exchangeability preserves
the gap law. Under independence, continue with fresh
gaps forever. The resulting bits have a forced initial
one followed by independent bits of bias $p$, by the
geometric waiting time law. At fixed total they are
uniform among the words with first bit one, length $s$,
and count $n$. For either experiment first control all
changes after bit $t$ in this entire word.

Forcing the initial one costs at most $1/p$. For the
fixed layer, the ratio of a length-$j$ prefix probability
to its unforced independent probability, $1\le j\le s$,
is at most
$$
 \frac{\max_a\Pr(\operatorname{Bin}(s-j,p)=a)}
      {p\Pr(\operatorname{Bin}(s,p)=n)}
 \ll\sqrt{\frac{s+1}{s-j+1}}\le\sqrt{j+1}
$$
by Stirling's bounds at the mode and at the integral
mean. The potential partner need not have first bit one.
Summing (1) with these costs over $j>t$ gives $E(t)$.

Now take the prefix of random length $u=S_m$. Its one
positions are $u-S_i$, $1\le i\le m$, in reverse order.
Thus $2^{-u}B(w)$ gives $A_m$ modulo $3^m$. For any
competing list of duration $v\le u$, encode it in reverse
and prepend $u-v$ zeros. This multiplies its numerator
by $2^{u-v}$, making a partner. Outside the exceptional
event all partners agree with $w$ in positions $t$
through $u-1$, by deleting common last bits back to
position $t$. For $t\le m$ the suffix contains at least
$m-t$ ones. Their distances from the end give the first
$m-t$ partial sums and hence the gaps. For $0<t\le u$
the first $t$ positions have the same positive count in
both words, so $u-v<t$. The duration bound for $t>u$
is automatic. At $t=0$ the words coincide. The empty
list is immediate.

## 2. Coding cost

The duration bound holds even for $t>m$, so summing
the tail gives all positive moments of the error.
Individual gaps have uniformly bounded moments too.
On the layer with $n>1$, successive ratios of
$\Pr(G_i\ge j)$ are $(s-j-n+1)/(s-j)$ on the positive
tail, at most $(s-n)/(s-1)$. For $n=1$ the total is bounded.

Choose one shortest list for each attainable record.
Its first gap is wrong with probability at most $E(m-1)$.
Send the error indicator, then on error send the true
gap in unary. The indicator entropy is bounded by a
constant times the square root of the error probability.
Cauchy-Schwarz gives the same bound for the expected
additional length, proving the first-gap estimate.

For the whole list, send the number of final entries to
replace, using the longest correct initial segment, then
send those entries in unary. The count itself can be sent
in unary with one terminator. The $j$th gap from the end
is sent with probability at most $E(j-1)$. The expected
length is $O(1+\sum_{j\ge1} E(j-1)^{1/2})=O(1)$. A prefix
code bounds the conditional entropy by its mean length.

## 3. The remaining total

Now use the uniform composition law. Put $r=n-m\ge1$,
$T=s-S_m$, $X=T/r$, $\mu=1/p$, and $V=\mu(\mu-1)$.
In this section $p$ can vary over any compact subinterval
of $(0,1)$. Put $f(1)=0$ and for $x>1$ write
$$
             f(x)=x\log_2 x-(x-1)\log_2(x-1).
$$
The geometric law of mean $x$ has entropy $f(x)$ and
maximizes entropy among positive integer laws of that
mean, by nonnegativity of relative entropy.

Choose a compact interval $I\subset(1,\infty)$ with
all possible $\mu$ in its interior. Uniformly for each
fixed $k\ge0$,
$$
 \mathbb E_s[(1+X)^k\mathbf1_{X\notin I}]\ll_k e^{-cr},
 \qquad \mathbb E_s(T-r\mu)^4\ll r^2.                       \tag{2}
$$
Indeed the sum of $l$ independent gaps has mass
$\binom{u-1}{l-1}p^l(1-p)^{u-l}$ at $u\ge l$. Its
maximum is $O(l^{-1/2})$, and at an integral mean
the mass is $\gg l^{-1/2}$, by consecutive ratios
and Stirling's bounds. Conditioning on the whole sum
thus increases probabilities on any block of at most
$n/2$ gaps by a bounded factor. For the tail use the
last $r$ gaps if $r\le n/2$, and otherwise pay the full
conditioning cost $O(\sqrt n)=O(\sqrt r)$. Independent
gaps have a common exponential moment, so Chernoff's
bound gives exponential decay off $I$ and Cauchy-Schwarz
absorbs the polynomial weight. For the fourth moment
use the smaller block since $T-r\mu=m\mu-S_m$. Expanding
the fourth power for $l$ independent centered gaps gives
$O(l^2)$.

Let $N=s-n$. The generating function for the excesses
above one is $(1-z)^{-m}(1-uz)^{-r}$, where $u$ marks
$T-r$. Differentiating $j$ times at $u=1$ and taking
the coefficient of $z^N$ gives
$$
 \mathbb E_s (T-r)^{\underline j}
   = N^{\underline j} r^{\overline j}/n^{\overline j}
$$
with falling and rising factorials respectively. The
first three identities give
$$
\begin{aligned}
 \mathbb E_s T&=r\mu,\qquad
 \operatorname{Var}_s T=Vr(n-r)/(n+1),\\
 \mathbb E_s(T-r\mu)^3
  &=\frac{N r(n-r)(n-2r)(n+N)(n+2N)}
          {n^3(n+1)(n+2)}=O(r).
\end{aligned}
$$
Use this signed third moment in the Taylor expansion
of $f$ through degree three on $I$. The fourth moment
bounds the remainder and (2) controls the omitted
tails of $f$ and of the Taylor polynomial. Since
$f''(\mu)=-(\log_2 e)/V$,
$$
 \mathbb E_s f(X)
  =h(p)-\frac{\log_2 e}{2}\frac{m}{r(n+1)}+O(r^{-2}).        \tag{3}
$$

## 4. From a mean to one more gap

Given the earlier gaps, the final $r$ gaps are a
uniform composition of $T$. The same is true given
$A_m,T$. For $r\ge2$ and $x=T/r\in I$ compare the
first part of that composition with a geometric gap
of mean $x$. Their masses are
$$
 P(g)=\binom{T-g-1}{r-2}/\binom{T-1}{r-1},
 \qquad Q(g)=x^{-1}(1-1/x)^{g-1},
$$
taking $P$ zero off $1\le g\le T-r+1$. The ratio $P/Q$
is uniformly bounded by the sum probability estimates
of Section 3 at parameter $1/x$, with $r-1$ gaps in the
numerator and $r$ in the denominator. For $g\le r^{1/4}$
and large $r$, start at $P(1)=(r-1)/(T-1)$ and use
$$
 \frac{P(j+1)}{P(j)}=\frac{T-j-r+1}{T-j-1}.
$$
Dividing this by $1-1/x$ gives $1+O((1+j)/r)$.
Multiplication gives $P(g)/Q(g)=1+O((1+g)^2/r)$.
By the geometric tail beyond the cutoff,
$$
 0\le f(x)-H(P)=\sum_g P(g)\log_2(P(g)/Q(g))
 \le(\log_2 e)\sum_g Q(g)(P(g)/Q(g)-1)^2\ll r^{-2}.
$$
Here the cross entropy equals $f(x)$ because the means
agree. Off $I$ the loss is at most $f(X)$, so (2)
applies. Bounded $r$, including $r=1$, cost a bounded
amount by concavity and $\mathbb E_s X=\mu$. Thus
$$
 H_s(G_{m+1}\mid G_{1:m})=\mathbb E_s f(X)+O(r^{-2}).        \tag{4}
$$

Return to $p\in[.62498,p_{\max}]$. Conditioning on
$A_m$ alone can only increase (4). For an upper bound
use geometric probabilities of mean $\widehat X$, the
projection of $(s-\widehat S_m)/r$ onto $I$. These
depend only on $A_m$. Given $A_m,T$, the expected
negative log probability is
$$
          f(\widehat X)+f'(\widehat X)(X-\widehat X).
$$
On $I$ its excess over $f(X)$ is $O((X-\widehat X)^2)$,
of expectation $O(r^{-2})$ there by the second moment
in Section 2. Elsewhere the cost is $O(1+X)$. Applying
(2) and the cross entropy inequality proves
$$
 H_s(G_{m+1}\mid A_m)=\mathbb E_s f(X)+O(r^{-2}).             \tag{5}
$$

## 5. Trit entropy and fixed-distance loss

For exchangeable gaps, given $G_1=g$ the record $A_{m+1}$
is an injective image $u\mapsto2^{-g}(1+3u)$ of the
$m$-trit record for gaps two through $m+1$. Consequently
$H_s(A_{m+1}\mid G_1)=H_s(A_m\mid G_{m+1})$.
Subtract joint entropies, using $A_m=A_{m+1}\bmod 3^m$,
to obtain the identity of
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_proof|L14506, (1)]]
in the form
$$
 H_s(D_{m+1}\mid A_m)
  =H_s(G_{m+1}\mid A_m)-H_s(G_1\mid A_{m+1}).                \tag{6}
$$
Section 2 bounds the last term by $E(m+1)$. Together
with (3) and (5) this proves the trit estimate.

For fixed $r$ let $K$ count the full compositions with
the observed $A_m$. Uniformity and Section 2 give
$$
 \mathbb E_s\log_2 K=H_s(G_{1:n}\mid A_m)\le C+r h(p).
$$
Each remaining gap has mean $\mu$. Thus with probability
at least half, $K$ is at most a constant integer $M_r$.
In any such class one value among $1,\ldots,M_r+1$ is
absent from the next gap. Its marginal probability is
at least some $\eta_r>0$ uniformly for large $n$, by the
composition formula with $T=s$, $r=n$, and bounded $g$.
Grouping that value against its complement gives relative
entropy of the conditional law against the marginal at
least $-\log_2(1-\eta_r)$ on the class. Averaging gives
$I_s(G_{m+1},A_m)\ge-\tfrac12\log_2(1-\eta_r)>0$ for
mutual information. Use $H_s(G_{m+1})\le h(p)$ and (6).
