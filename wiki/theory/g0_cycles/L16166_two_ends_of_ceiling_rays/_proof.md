---
name: theory/g0_cycles/L16166_two_ends_of_ceiling_rays/_proof
desc: |
  Charge both ends of a variable horizon on each lap. A centered walk
  estimate on disjoint end blocks and a local bound in the middle
  control distinct words. Sum first over excess shells, then over
  reduced denominators.
tags: []
sources: []
created: 2026-12-27T10:45:57Z
updated: 2026-12-27T10:47:00Z
---

# theory/g0_cycles/L16166_two_ends_of_ceiling_rays/_proof

***

For [[theory/g0_cycles/L16166_two_ends_of_ceiling_rays/_index|L16166]] we count
primitive positive rational shortcut returns with odd
denominator, up to cyclic rotation. Write $S$ for the least period,
$p$ for its odd count, $w_i$ for its parity word, $q$ for its
reduced denominator and $v_i=qx_i$ for the positive integer labels.
Use $\lg=\log_2$, $\lambda=\lg3$, $\eta=S-p\lambda$,
$D=2^S-3^p$, $\delta=2^\eta-1=D/3^p$ and
$H_2(x)=-x\lg x-(1-x)\lg(1-x)$.
In [[theory/g0_cycles/L16164_height_and_mechanical_edits/_proof|the proof of L16164]],
(1) gives $v_i\ge q/(3\delta)$ and (2) gives
$$
\ln(1+\delta)=\sum_{w_i=1}\ln(1+q/(3v_i)).
$$
There $q\mid D$, distinct primitive necklaces have disjoint states,
and the argument for (3) shows that a length-$n$ parity prefix
determines its initial label modulo $2^n$ on the fixed grid $q$.

## A bound at fixed denominator

Let $\kappa=1/\lambda$, $h=H_2(\kappa)$, $\tau=\lg(\kappa/(1-\kappa))/\lambda$. We use
$$
 0.6309<\kappa<0.6310,\quad 0.94<h<0.9501,\quad 2/5<\tau<1/2.
$$
To check the entropy inequalities clear the rational exponents in $2^{H_2(x)}$ at the
two endpoints and use $H_2'(x)=\lg((1-x)/x)<0$ there and between. For the last
comparison bound the odds between $3^{2/5}$ and $\sqrt3$.

**Shell estimate.** For $0<u\le1$ and fixed $q$, count every primitive native rational
necklace of reduced denominator $q$ with $u/2<\delta\le u$, across all periods.
Then
$$
 N_q(u)\le 2^{37}\frac{(q/u)^h}{(1+\lg(q/u))^{3/2}}.             \tag{4}
$$
We first use any finite family with $S\ge32$ and sum over their shortcut dates. Let
$a_i=1/v_i$, $P=\sum_{w_i=1}a_i$. The evens just before each odd contribute less than
that odd by the geometric series of previous doublings. Thus
$\sum_{\rm all}a_i\le2P$. Equation (2) and $\ln(1+\delta)\ge\delta/2$ give at
least $3u/(4q)$ of $P$ per lap.

Put $R=q/u$, $L=\max(0,\lfloor\lg(R/3)\rfloor)$, $n_i=\lfloor\lg v_i\rfloor$. We
have $n_i\ge L$ by (1) and $L\le S$ on each lap because $q\le D$ and
$q/u\le3^p$. The dates $i+n_i$ are nondecreasing, constant on even steps and strictly
increasing at odd departures, with total increment $S$. Both arcs
between two distinct odd dates have strictly positive increment.
Consequently
$i\mapsto i+n_i-k$ on odd dates is injective modulo the lap for fixed $k$, as is
$i\mapsto i+k$. The sum of the positive remainders
$$
 E_i=\left[a_i-\frac1{16}\sum_{k=0}^{n_i}
             \frac{a_{i+k}+a_{i+n_i-k}}{(1+k)^2}\right]_+
$$
over odd dates is at least $P/2$. Indeed each fixed $k$ can charge each date at most
twice, and $\sum_{k\ge0}(1+k)^{-2}\le2$ by integration. This use of a variable horizon
does not require independence of overlapping factors.

Take $n=n_i=L+j$. For $0\le t\le n$ write $J_t$ for the ones in the first
$t$ bits and $W_t'=\lambda J_t-t$. By the product formula the correction to
$W_t'$ in $\lg(v_{i+t}/v_i)$ is at most $\lceil n/S\rceil\eta\le1+j/32$. This
bound follows by cutting the segment into at most $\lceil n/S\rceil$
pieces of length at most $S$, each with nonnegative corrections
summing to at most the full lap correction. If $E_i>0$, keeping the
debit with $k=\min(t,n-t)$ gives
$v_{i+t}/v_i>1/(16(1+k)^2)$. Thus
$$
 W_t'\ge-b-2\lg(1+\min(t,n-t)),\qquad b=5+j/32.                \tag{5}
$$
Each length-$n$ word occurs at most once among all starts with this $n$ in the family.
Its starting labels lie in $[2^n,2^{n+1})$, and (3)'s difference argument fixes them
modulo $2^n$. This counts on one reduced grid at a time.

## Two elementary walk estimates

Use independent bits of bias $\kappa$. The increments of $W'$ have mean zero,
magnitude at most one and variance $\lambda-1>1/2$. For $V=W'$ or $-W'$, $b\ge0$ and
$m\ge1$,
$$
 \Pr\{V_i\ge-b-2\lg(1+i)\text{ for }1\le i\le m\}
 \le\frac{10(b+25)}{\sqrt m}.                                 \tag{6}
$$
First take the constant boundary $-b$ and stop on the first strict lower crossing, on
reaching $\sqrt m$ or higher, or at $m$, whichever occurs first. For the
stopping time $T$,
$\mathbb E V_T=0$ and
$\mathbb E V_T^2=(\lambda-1)\mathbb E T$. Indeed in the sum of
increments stopped by indicators of reaching each step, each indicator depends only on
preceding increments. The linear terms and off-diagonal products have zero
expectation. The diagonal terms give the formula. The positive and negative parts have
equal expectations at most $b+1$. For $b\le\sqrt m$ both are bounded by
$2\sqrt m$, hence $\mathbb E T\le8\sqrt m(b+1)$. Survival
requires an upper exit or $T=m$, giving probability at most $9(b+1)/\sqrt m$,
also valid for larger $b$.

Use the moving lower boundary in (6) with the same upper exit and horizon. Reaching
$2^l$ for $l\ge1$ requires survival for $2^l-1$ steps above the constant boundary
$-b-2l$. Hence
$$
 \Pr(T\ge2^l)\le13(b+1+2l)2^{-l/2}.
$$
Since $\lg(1+T)\le\sum_{l\ge0}1_{T\ge2^l}$, the expected negative part is bounded by
$$
 b+1+2\left(16+\frac{13}{256}\sum_{r\ge0}(b+33+2r)(3/4)^r\right)
 \le 2b+50.
$$
For $m<4096$ or $b>\sqrt m/8$ the right side of (6) exceeds one. Otherwise the
maximum negative part is below $0.55\sqrt m$, using $2\lg(1+4096)<26$ and the
decrease of $\lg(1+x)/\sqrt x$ for $x\ge4096$ by differentiation. The positive
part is below $1.02\sqrt m$. Thus
$\mathbb E T\le 2(1.57)\sqrt m(2b+50)$. Bounding upper exit by
$(2b+50)/\sqrt m$ and the event $T=m$ by $\mathbb E T/m$ proves (6).

The maximum mass of a sum of $m$ bits is at most $2/\sqrt m$. Independently at
each site choose a fair bit with probability $p_0=2(1-\kappa)>2/3$ and otherwise force
a one. Given the number $N$ of fair bits, the largest mass is at most
$\sqrt{2/(N+1)}$. For $N=2l$ the central probability is
$\prod_{j=1}^l(1-1/(2j))\le(l+1)^{-1/2}$ by taking logarithms and integrating the
harmonic sum. An additional fair bit cannot increase the maximum. Now use
Cauchy-Schwarz and $\mathbb E[1/(N+1)]\le1/((m+1)p_0)$ from integrating
$(1-p_0+p_0 x)^m$ on $[0,1]$.

## Counting the eligible words

Place $W_n'$ in intervals $[-b+l,-b+l+1)$ for integers $l\ge0$. For $n\ge9$ put
$m=\lfloor n/3\rfloor\ge(n+1)/4$. The first $m$ steps must pass (6) with $b$.
Read the last $m$ backwards with reversed sign. By (5), $W'_{n-i}-W'_n$ must pass (6)
with $l+1$. These tests use disjoint bits. Given both pieces, the spacing of the
possible middle sums is $\lambda>1$, so the probability to land in the interval is at
most $4/\sqrt{n+1}$. Thus the probability of the interval and (5) is at most
$$
 400\cdot4(b+25)(l+26)(n+1)^{-3/2}.
$$
Each word has probability $2^{-hn}2^{\tau W_n'}$ by expanding the Bernoulli
product. Inverting costs at most $2^{hn}6\cdot2^{j/64}(4/5)^l$. As
$\sum_{l\ge0}(l+26)(4/5)^l=150$, the count is bounded by
$$
 400\cdot4\cdot6\cdot150\,(30+j/32)
 \frac{2^{hn+j/64}}{(n+1)^{3/2}}.
$$
This also holds at $0\le n<9$ by the trivial $2^n$ count.

Each contribution $E_i$ is at most $2^{-n}$. Since $1-h-1/64>1/30$ and
$2^{-1/30}<50/51$, summing gives
$$
 \sum E_i\le 2^{32}\frac{2^{-(1-h)L}}{(1+L)^{3/2}}.
$$
Indeed the coefficient uses $400\cdot4\cdot6\cdot150(30\cdot51+50\cdot51/32)<2^{32}$.
To count the laps multiply by $8R/3$ using the bound for $P$. We have
$\lg R-L<3$ and $(1+\lg R)/(1+L)\le4$. Thus the loss in replacing $L$ by
$\lg R$ is below $8\cdot2^{3(0.06)}<10$. The omitted $S<32$ contribute fewer
than $2^{32}$ words. For $t\ge0$, $\lg(1+t)/(1+t)\le1/(\mathrm e\ln2)<0.6$ by
differentiation and $\mathrm e>5/2$. Hence $R^h/(1+\lg R)^{3/2}\ge1/2$.
The combined coefficient is below $2^{37}$. Taking suprema over finite families proves
(4).

## Pooling the rays

Every primitive ceiling cycle with $\eta\ge\epsilon>0$ has
$\delta\ge\epsilon\ln2>\epsilon/2$. Pool (4) at $u=2^{-j}$ for
$0\le j\le J=\lfloor\lg(2/\epsilon)\rfloor$. Writing $l=J-j$, the ratio
$(1+\lg q+J)/(1+\lg q+j)$ is at most $1+l$. Also $2^{-h}<11/20$,
$2^J\le2/\epsilon$ and $J\ge\lg(1/\epsilon)$. Thus for fixed $q$ the number is at most
$$
 2^{43}\frac{(q/\epsilon)^h}{(1+\lg(q/\epsilon))^{3/2}},        \tag{7}
$$
since $2\sum_{l\ge0}(1+l)^2(11/20)^l<36$. In particular (7) at $q=1$ bounds the entire
integer population in this excess range.

For inverse-square weights sum $\sum_{q\ge1}q^{h-2}\le1+1/(1-h)<22$ by integration.
For weight $q^{-1-h}$ put $A=1+\lg(1/\epsilon)$. The remaining sum is at most
$$
 \sum_{q\ge1}\frac1{q(A+\lg q)^{3/2}}
 \le A^{-3/2}+2\ln2\, A^{-1/2}<4 A^{-1/2}.
$$
Consequently for the whole population with $\epsilon\le\eta<1$,
$$
\sum_C q_C^{-2}\le 2^{48}\epsilon^{-h}A^{-3/2},\qquad
\sum_C q_C^{-1-h}\le 2^{45}\epsilon^{-h}A^{-1/2}.
$$
In the first sum we used $1+\lg(q/\epsilon)\ge A$.
For a reduced direction $a/n$ put $\epsilon=a-n\lambda\in(0,1)$.
On a fixed ray use $\eta=m\epsilon$ for $1\le m<1/\epsilon$. Any lower
multiplicity cutoff $m\ge M$ permits replacing $\epsilon$ on the right by
$M\epsilon<1$. The estimates charge each primitive orbit once and do not imply that
the integer contribution is zero.
