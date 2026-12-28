---
name: theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_proof
desc: |
  Decode successive blocks at their local residues.
  Splitting a block controls all moments of the cost
  from its mean. A random unit from intermediate gaps
  supplies the required power bound on that mean.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_proof

***

For [[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_index|L15780]]
we use elementary probability, Shannon entropy in bits
and arithmetic modulo powers of three. Write $\log$
for the binary logarithm. Constants may depend on $p_0$.
Take $p<1$ since $p=1$ gives a single list.

## 1. Assigning probabilities within a class

Let $Q$ give independent gaps of mass $p(1-p)^{g-1}$
at $g\ge1$. For a block of length $l$ start the sums
$S,Y$ over at zero. Write $Z_l$ for minus the log of
the conditional $Q$ probability of the actual block
given its own $A_l$. We prove below that for some
$0<\eta<1/2$ uniformly over $p_0\le p<1$,
$$
 V_l=\mathbb E_Q Z_l
 =H_Q(G_{1:l}\mid A_l)\ll l^{1-\eta}.                     \tag{2}
$$
First we turn this mean estimate into a tail bound.

Partition a list of length $n$ into consecutive blocks.
For each fixed $A_n$,
$$
 \sum_{\text{lists giving }A_n}
              2^{-\sum_{\text{blocks}} Z_l}\le1.          \tag{3}
$$
Indeed, after reading $j$ gaps the next $l$ must give
the local residue
$$
 \left[2^{S_j}(A_n-Y_j)/3^j\right]_{3^l}.
$$
At a compatible prefix draw this block from its own
conditional law given that residue. Stop a branch if
the prefix is incompatible or the residue has zero
probability. The product in (3) is the probability of
the indicated full list in this procedure. Deleting
lists by either duration rule preserves the inequality.

## 2. Moments under independent gaps

Split a block of length $l\ge2$ into $a=\lfloor l/2\rfloor$
and $b=l-a$. The local costs $Z_a,Z'_b$ are independent
under $Q$. By (3),
$$
 \mathbb E_Q[2^{Z_l-Z_a-Z'_b}\mid A_l]\le1,
$$
since $2^{Z_l}$ cancels the conditional probability of
each list. Thus $R=(Z_l-Z_a-Z'_b)_+$ has tail at most
$2^{-x}$ above $x\ge0$, giving $\|R\|_k\le(k!)^{1/k}/\ln2$.

We claim for suitable $C>0$, $0<\rho<1$ and all integers
$l,k\ge1$ that
$$
 B_l=\frac{Z_l}{C l^{1-\eta}},\qquad
 \mathbb E_Q B_l^k\le\rho k!.                               \tag{4}
$$
For $1/3\le x\le2/3$ put $v=x^{1-\eta}$ and
$w=(1-x)^{1-\eta}$. The maximum $\chi$ of
$(v^2+w^2)^{1/2}$ is below one since $2(1-\eta)>1$.
Take $\rho$ so $r=\chi(1+\rho)<1$. Increase $C$ to
cover $k=1$ by (2). It also suffices to increase $C$
once for all $k$ at $l=1$. Indeed $Z_1$ is at most
minus the log of the gap probability, so
$\mathbb E_Q 2^{Z_1/2}\le\sqrt p/(1-\sqrt{1-p})$
is uniformly bounded. Expand this exponential.

Induct on $l$ simultaneously for all $k\ge2$. Take
$x=a/l$. Independence and the binomial expansion give
$$
 \begin{aligned}
 \mathbb E_Q(vB_a+wB'_b)^k
 &\le\rho k!\left(v^k+w^k+\rho
                  \sum_{i=1}^{k-1}v^iw^{k-i}\right)\\
 &\le\rho k!\chi^k(1+(k-1)\rho)\le\rho k!r^k .
 \end{aligned}
$$
Here $v^k+w^k\le\chi^k$. In the $L^k$ triangle
inequality the additional term $R/(Cl^{1-\eta})$
costs at most $(k!)^{1/k}/(C\ln2)$. Require
$1/(C\ln2)\le(1-r)\sqrt\rho$ and use
$\rho^{1/k}\ge\sqrt\rho$. This proves (4) without
any independence of $R$. In particular
$\mathbb E_Q\exp(B_l/2)\le1+\rho$.

## 3. Two halves under the uniform law

Let $P$ denote either uniform law in the statement.
For $n\ge6$, on any $j\le\lceil n/2\rceil$ specified
gaps its marginal is dominated by a constant times
that of $Q$. To see this, take a possible tuple of
sum $d$ and write $b(m,i)=\Pr\{\mathrm{Bin}(m,p)=i\}$.
Counting completions of the tuple, the ratios of the
two $P$ probabilities to the $Q$ probability are
$$
 \frac{b(s-d-1,n-j-1)}{b(s-1,n-1)},\qquad
 \frac{b(s-d,n-j)}{b(s,n)}                                  \tag{5}
$$
for exact and bounded total respectively. The denominators
agree since $p=n/s$. Stirling bounds them below by
a constant times $(1+n(1-p))^{-1/2}$. Each numerator
is at most a constant times this quantity by the
binomial maximum bound $O((1+mp(1-p))^{-1/2})$,
since $m\ge n-j-1\gg n$. The maximum bound follows
from Stirling at a mode when both expected counts
are at least two, and from one otherwise.

Write $u=t n^{1-\eta}$. We may assume $u\le s\le n/p_0$
since there are at most $2^s$ lists. Take
$$
 L=\left\lceil(Dn/u)^{1/\eta}\right\rceil
$$
for a sufficiently large constant $D$. It suffices
to consider $t$ above a large constant, so $n\ge6$
and $L\le n/4$. Cut each half into blocks of length
$L$ with at most one shorter final block in each.
On either half separately (5), independence under
$Q$ and (4) give
$$
 \begin{aligned}
 P\left\{\sum_{\text{half}} Z_l\ge u/4\right\}
 &\ll \exp\left(-\frac{u}{8C L^{1-\eta}}+C'\frac nL\right)\\
 &\le \exp\left(-\frac{u}{16C L^{1-\eta}}\right).
 \end{aligned}
$$
Indeed $uL^\eta\ge Dn$ and we use at most $2n/L$
blocks per half. Also $L\ll(n/u)^{1/\eta}$, whence
$u/L^{1-\eta}\gg t^{1/\eta}$.

In any class of size at least $2^u$, (3) allows at
most $2^{u/2}$ lists of cost below $u/2$. Conditional
on the class, $P$ is uniform. The exceptional fraction
$2^{-u/2}$ and the two half estimates prove (1)
of the statement. Taking $t=n^{\eta-\epsilon}$
works since $1-\epsilon/\eta>\epsilon$. Taking a
large constant $t$ keeps at least half the lists in
classes of size at most $2^{t n^{1-\eta}}$. The two
sample sizes are $p\binom{s}{n}$ and $\binom{s}{n}$,
giving the claimed count of residues by Stirling.

For sharpness at the upper end fix rational $p<1$
as in the statement and let $n,s$ grow in this ratio.
Put $d=s-n$. Since $p_*>1/2$, we have $0<d<n$.
Fix the first $n-d$ gaps to one and take the last $d$
of total $2d$. These $\binom{2d-1}{d-1}$ choices vary
only the top $d$ trits. Some class in either model
has log size at least $(2-\theta)d-O(\log n)$.
It has probability at least $2^{-s}$. At $t=c' n^\eta$
for small fixed $c'>0$, any larger power than $1/\eta$
in (1) would make the upper bound smaller than this.

## 4. Entropy gain at one precision

For the rest of the proof work under $Q$. We first give
the finite information inequality used to obtain (2).
Let $X,W,C$ be mutually independent modulo $3^k$,
with $C$ a unit. Number trits from one, low end first.
Assume for fixed $\delta>0$ that
$$
 H(W_i\mid W_{<i})\le\theta-\delta \qquad(1\le i\le k)
$$
and for one sufficiently large $b\le k$ that the largest
mass of $C$ modulo $3^b$ is at most $K3^{-b}$ with $K$
fixed. For $Z=W+CX$ we claim
$$
 H(Z\mid C)-H(W)=I(X;Z\mid C)
 \ge c H(X)-O(b+k2^{-\delta b/16}),                         \tag{6}
$$
where constants and the threshold on $b$ may depend
on $\delta,K$. Write $I$ for mutual information. The
equality follows by conditioning also on $X$.

At any prefix $X_{<i}=u$ of positive mass put
$L_i(u)=I(X_i;Z\mid u,C)$ and let $p_a$ be the conditional
probability of digit $a$ given $u$. Ignore zero masses.
The chain rule gives $\sum_i\mathbb E L_i=I(X;Z\mid C)$.
When at least $b$ trits remain counting the current one,
write
$$
 J_a=\mathbb E\left[\sum_{r=i+1}^{i+b-1}L_r(X_{<r})
                        \ \middle|\ X_{\le i}=ua\right].
$$
For digits with
$$
 2^{-\delta b/8}\le p_a\le1/2,\qquad J_a<\delta b/2,
$$
we show that their terms in $L_i(u)$ each contribute
at least a constant times $p_a\log(1/p_a)$.

Retain the data $C,W_{<i},Z_{i:i+b-1}$. These are
available from $u,C,Z$. Given $u$, the first two have
the same law for every next digit. For fixed values
of those two, let $q_a$ be the output block law at $ua$.
Write $Q_a$ for the law of all retained data at $ua$
and $\bar Q=\sum_d p_d Q_d$. The term for $a$ is at
least $p_a D(Q_a\Vert\bar Q)$ by data processing for
relative entropy.

Revealing $X_{i+1:i+b-1}$ as well leaves a translated
noise block with known carry. The entropy decrease
averaged over $C,W_{<i}$ is at most $J_a$ by the chain
rule and data processing. Hence
$$
 \mathbb E H(q_a)\le b(\theta-\delta)+J_a
                        \le b(\theta-\delta/2).
$$
The event $E$ that the observed block has $q_a$ mass
at least $3^{-b}2^{\delta b/4}$ has
$Q_a(E)\ge\delta/(4\theta)$. Indeed $\log(3^b q_a(Z_{i:i+b-1}))$
has mean at least $\delta b/2$ and upper bound $b\theta$.

For $d\ne a$ the mean inner product of $q_a,q_d$
is at most $K3^{-b}$. Share the lower noise and draw
two independent continuations given it. Independently
draw inputs with the two respective prefixes. The low
outputs through $i-1$ agree, so collision of the next
blocks requires
$$
 C\frac{X-X'}{3^{i-1}}\equiv
       \frac{W'-W}{3^{i-1}}\pmod{3^b}.
$$
This fixes a single residue for $C$ since the input
difference after division is a unit. The draws were
independent of $C$. Thus $Q_d(E)\le K2^{-\delta b/4}$
by the definition of $E$. For sufficiently large $b$,
$$
 \bar Q(E)\le p_a Q_a(E)+K2^{-\delta b/4}
             \le (3p_a/2) Q_a(E).
$$
Put $z=3p_a/2\le3/4$. The binary relative entropy on
this event is at least
$Q_a(E)(\ln(1/z)-1+z)/\ln 2$. This follows by increasing
the second probability to $z Q_a(E)$, then bounding
the complementary term by $x\ln(x/y)\ge x-y$.
The ratio of $\ln(1/z)-1+z$ to $\ln(1/p_a)$ is positive
and continuous on $0<p_a\le1/2$ and tends to one
at zero. This proves the claimed contribution.

Read the input starting at digit one. At each visited
prefix with at least $b$ trits left, read one digit.
Skip the following $b-1$ trits exactly when the digit
has $2^{-\delta b/8}\le p_a\le1/2$ and $J_a\ge\delta b/2$.
We count the expected sum of all digit costs
$\log(1/p_a)$ including skips, which equals $H(X)$.

At a visited prefix it suffices up to a constant to
count the current costs for $p_a\le1/2$. Any larger
probability contributes at most $(1-p_a)/\ln2$ to
entropy and the other digits contribute at least
$1-p_a$. The probabilities below $2^{-\delta b/8}$
cost $O(2^{-\delta b/16})$ in expectation there.
For the remaining digits of mass at most half without
a skip, the preceding argument bounds the expected
cost by $O(L_i(u))$. Given a digit initiating a skip,
its own cost is at most $\delta b/8$ and the skipped
cost has conditional mean at most $b\theta$. Together
these are $O(J_a)$. Visiting a prefix is determined by
that prefix. Thus conditional expectation charges the
$L_r$ at disjoint positions, either visited or skipped.
Fewer than $b$ final trits remain with expected cost
at most $b\theta$. Summing proves (6).

## 5. Mixing provided by geometric gaps

The gap entropy is $h=H_2(p)/p$. It decreases in $p$
since its derivative is $\log(1-p)/p^2$. Thus
$\delta=\theta-H_2(p_0)/p_0>0$. The identity
$$
 V_j=jh-H(A_j),\qquad
 V_j-V_{j-1}=H(G_1\mid A_j)
$$
follows since given $G_1$, $A_j$ encodes exactly the
first $j-1$ trits of the remaining sequence. The
increments decrease weakly by nesting, so $V$ is
nondecreasing and concave with $V_0=0$. Every successive
conditional trit entropy in $A_k$ is at most $h$.

Take $m$ gaps, then $t=\lceil\sqrt m\rceil$, then
$k=Dm$ more, with $D$ a fixed large integer. Use primes
and double primes on sums for the middle and last blocks.
Set $b=\lfloor(\log m)/(8\theta)\rfloor$.

If $1-p<m^{-1/8}$ then $h=O(m^{-1/8}\log m)$ and the
bound $V_j\le jh$ suffices for $j=O(m)$. Otherwise
$C=2^{S'_t}$ has largest mass $O(3^{-b})$ modulo $3^b$.
Indeed the order of two is $d=2\cdot3^{b-1}$, by
repeated cubing starting with $4=1+3$. For frequencies
$1\le a<d$ the geometric series gives
$$
 |\mathbb E \exp(2\pi\mathrm i aG_1/d)|^2
 =\frac{p^2}{p^2+4(1-p)\sin^2(\pi a/d)}
 \le \exp(-c(1-p)/d^2).
$$
Raising to the power $t$ gives exponential decay in
$m^{1/8}$ since $d\ll m^{1/8}$. Fourier inversion
modulo $d$ gives the required bound.

Put $u=[Y_m]_{3^{m+t}}$ and define
$$
 U=(u,S_m),\qquad
 X=\left[\frac{2^{S_m}(Y_m-u)}{3^{m+t}}\right]_{3^k}.
$$
We have
$$
 H(X\mid U)\ge V_m-t\theta-O(\log m).                       \tag{7}
$$
Beyond $A_m$, $U$ reveals at most $t$ further trits and
a total of entropy $O(\log m)$ by comparison with a
geometric law of the same mean. Also $X,U$ determine
$M_m=2^{S_m}Y_m$ modulo $3^{m+t+k}$. This positive
integer is less than $2^{S_m}3^m$, so is known exactly
if $S_m\le k$. The odd integers $M_j$ satisfy $M_1=1$
and $M_j-3^{j-1}=2^{G_j}M_{j-1}$ for $j>1$. Valuations
recover all gaps except the first and the total gives
that one. On the remaining event the entropy cost is
at most $\mathbb E[S_m 1_{\{S_m>k\}}]$ by counting
compositions at each total. This is exponentially small
for large fixed $D$ since the geometric laws have a
common exponential moment. This proves (7).

In computing the entropy of the last $k$ trits given
the low $m+t$, further condition on $U$ and the middle
gaps. They determine the low trits since
$$
 Y_{m+t+k}=Y_m+3^m2^{-S_m}Y'_t+
                    3^{m+t}2^{-S_m-S'_t}Y''_k.
$$
Subtract $u+3^m2^{-S_m}Y'_t$ before dividing by
$3^{m+t}$, then multiply by $2^{S_m+S'_t}$. These
known operations give a bijection of the upper trits
to $CX+A''_k$ modulo $3^k$. At each fixed $U$ the
three variables $C,X,A''_k$ are mutually independent.
The transformed law given the middle word depends on
it only through $C$. Therefore averaging over that
word gives exactly the conditioning in (6). Apply
(6), then average over $U$ and use (7) to obtain
$$
 \begin{aligned}
 V_{m+t}+V_k-V_{m+t+k}
 &=H(A_{m+t+k})-H(A_{m+t})-H(A_k)\\
 &\ge c V_m-O(m^{1-c_0})
 \end{aligned}
$$
for some $0<c_0<1/8$, since $k2^{-\delta b/16}$
is $O(m^{1-\delta/(128\theta)})$.

With $B=D+1$ this implies
$$
 V_{Bm}\le (B-c)V_m+O(m^{1-c_0})
$$
by monotonicity, $V_{Dm}\le D V_m$ and
$V_{m+t}\le V_m+th$. Decrease $c$ if necessary.
The small $1-p$ case satisfies the same recurrence
by its direct estimate. Choose $0<\eta<c_0$ so
$B-c<B^{1-\eta}$. Dividing by $(Bm)^{1-\eta}$ gives
a contraction with bounded error. Iterating on powers
of $B$ and using monotonicity proves (2).
