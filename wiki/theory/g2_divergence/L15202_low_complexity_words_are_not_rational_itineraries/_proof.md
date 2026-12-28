---
name: theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_proof
desc: |
  Follow the numerators of the orbit under 3x+q. Two equal
  factors make the two numerators agree modulo a power of two,
  while the numerators grow at most by the factor 3/2.
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_proof

[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|..]]

***

This is the proof of
[[theory/g2_divergence/L15202_low_complexity_words_are_not_rational_itineraries/_index|L15202]].
It uses no other claim and no outside theorem. The notation is the
statement's: $x=r/q$ with $q\ge1$ odd, $w_t$ the parity of $T^t(x)$,
binary logarithms and $\beta=\log3-1$. A word $w$ is eventually
periodic when there are $s\ge0$ and $v\ge1$ with $w_{t+v}=w_t$ for
every $t\ge s$.

## 1. Numerators

Put $n_t=q\,T^t(x)$. Then $n_0=r$ and
$$
 n_{t+1}=\begin{cases} n_t/2 & n_t\text{ even},\\
 (3n_t+q)/2 & n_t\text{ odd}.\end{cases}
$$
Indeed, if $T^t(x)=n_t/q$ with $n_t$ even, then
$T^{t+1}(x)=(n_t/2)/q$; if $n_t$ is odd, then
$T^{t+1}(x)=(3n_t/q+1)/2=((3n_t+q)/2)/q$. Since $q$ is odd, $3n_t+q$
is even when $n_t$ is odd, so every $n_t$ is an integer. The parity
of $T^t(x)$ is the parity of the numerator of $n_t/q$ in lowest
terms, which is the parity of $n_t$ because the common factor of
$n_t$ and $q$ is odd. So $w_t=n_t\bmod2$.

If $n_s=n_{s+v}$ for some $s\ge0$ and $v\ge1$, then
$n_{t+v}=n_t$ for every $t\ge s$, by induction on $t$, since $n_{t+1}$
is a function of $n_t$. Hence $w_{t+v}=w_t$ for every $t\ge s$.

## 2. Repeated factors

Let $u=u_0\cdots u_{L-1}$ be a word with $k$ letters 1 and define
integers $c_j$ by $c_0=0$, $c_{j+1}=c_j$ if $u_j=0$ and
$c_{j+1}=3c_j+q2^j$ if $u_j=1$. Write $k_j$ for the number of letters
1 among $u_0,\ldots,u_{j-1}$. If $w_{s+j}=u_j$ for $0\le j<L$, then
$$
 2^j n_{s+j}=3^{k_j}n_s+c_j\qquad(0\le j\le L).
$$
This holds at $j=0$. If it holds at $j$ and $u_j=0$, then
$2^{j+1}n_{s+j+1}=2^jn_{s+j}$; if $u_j=1$, then
$2^{j+1}n_{s+j+1}=2^j(3n_{s+j}+q)=3^{k_j+1}n_s+3c_j+q2^j$.

Now suppose $w_{s+i}=w_{s+v+i}$ for $0\le i<L$, and let $u$ be this
common factor. The display at $j=L$, written at the starts $s$ and
$s+v$, gives
$$
 3^k(n_{s+v}-n_s)=2^L(n_{s+v+L}-n_{s+L}).
$$
As $3^k$ is odd and the right side is an integer multiple of $2^L$,
$$
 2^L\mid n_{s+v}-n_s .\tag{1}
$$

## 3. Growth

Put $y_t=|n_t|+q$. On an even step $|n_{t+1}|=|n_t|/2\le|n_t|$, so
$y_{t+1}\le y_t$. On an odd step $|n_{t+1}|=|3n_t+q|/2\le(3|n_t|+q)/2$,
so
$$
 y_{t+1}\le\frac{3|n_t|+q}{2}+q=\frac32\,y_t .
$$
Both bounds hold whatever the signs of $n_t$ and $n_{t+1}$. Hence
$$
 |n_t|+q\le\Big(\frac32\Big)^t(|r|+q)\qquad(t\ge0).\tag{2}
$$

## 4. Clause (a)

Let $s,v,L$ be as in (a). If $n_{s+v}=n_s$, Section 1 gives
$w_{t+v}=w_t$ for every $t\ge s$, the first alternative. Otherwise
$n_{s+v}-n_s$ is a nonzero multiple of $2^L$ by (1), and by (2),
since $(3/2)^t$ increases with $t$,
$$
 2^L\le|n_{s+v}-n_s|\le|n_s|+|n_{s+v}|
 \le2\Big(\frac32\Big)^{s+v}(|r|+q)-2q<2\Big(\frac32\Big)^{s+v}(|r|+q).
$$
Taking logarithms gives $L<1+\beta(s+v)+\log(|r|+q)$.

The first alternative holds only when $n_{s+v}=n_s$. If
$w_{t+v}=w_t$ for every $t\ge s$, then (1) holds for every $L$, so
$n_{s+v}-n_s$ is divisible by every power of 2 and is 0.

## 5. Clause (b)

Let $w$ be not eventually periodic and fix $m\ge1$. Put $P=p_w(m)$,
which is finite since $P\le2^m$. The $P+1$ factors
$w_t\cdots w_{t+m-1}$ with $0\le t\le P$ take at most $P$ values, so
two coincide: there are $0\le s<s'\le P$ with $w_{s+i}=w_{s'+i}$ for
$0\le i<m$. Apply (a) with $v=s'-s$ and $L=m$. Its first alternative
would make $w$ eventually periodic, so
$$
 m<1+\beta s'+\log(|r|+q)\le1+\beta P+\log(|r|+q).
$$

## 6. Clause (c)

Let $w$ be not eventually periodic with $\liminf_m p_w(m)/m<1/\beta$,
and suppose that $x=r/q$, $q\ge1$ odd, has parity word $w$. Choose
$\epsilon>0$ with $p_w(m)\le(1/\beta-\epsilon)m$ for infinitely many
$m$. For each such $m$, (b) gives
$$
 m<1+(1-\beta\epsilon)m+\log(|r|+q),\qquad\text{so}\qquad
 \beta\epsilon\,m<1+\log(|r|+q).
$$
This fails for large $m$, a contradiction. So no such $x$ exists.

**Words with $m+1$ factors.** An eventually periodic word, with
$w_{t+v}=w_t$ for $t\ge s$, has at most $s+v$ factors of each length:
the factor starting at $t\ge s$ equals the one starting at the unique
$t'\in[s,s+v)$ with $t'\equiv t\pmod v$. So a word with $p_w(m)=m+1$
for every $m$ is not eventually periodic, and
$\liminf_m p_w(m)/m=1<1/\beta$, because $\beta<1$.

**Mechanical words.** Let $\alpha\in(0,1)$ be irrational, $\rho$
real, and $w_t=\lfloor(t+1)\alpha+\rho\rfloor-\lfloor t\alpha+\rho\rfloor$.
Each $w_t$ is 0 or 1 since $0<\alpha<1$. With $\theta=\{t\alpha+\rho\}$
the fractional part, the integer part of $t\alpha+\rho$ cancels and
$$
 w_{t+i}=\lfloor\theta+(i+1)\alpha\rfloor-\lfloor\theta+i\alpha\rfloor
 \qquad(i\ge0),
$$
so the factor of length $m$ at $t$ is a function of $\theta\in[0,1)$
alone, through the integers $\lfloor\theta+i\alpha\rfloor$,
$0\le i\le m$. The term $i=0$ is 0. For $1\le i\le m$ the value
$\lfloor\theta+i\alpha\rfloor$ changes only where $\theta+i\alpha$ is
an integer, that is, at the point $\theta\equiv-i\alpha\pmod1$. These
are at most $m$ points of $[0,1)$, and they cut it into at most $m+1$
intervals of the form $[a,b)$ on each of which every
$\lfloor\theta+i\alpha\rfloor$ is constant. Hence $p_w(m)\le m+1$.
The number of letters 1 among $w_0,\ldots,w_{N-1}$ is
$\lfloor N\alpha+\rho\rfloor-\lfloor\rho\rfloor$, so their frequency
tends to the irrational $\alpha$. An eventually periodic word has a
rational frequency of ones, so $w$ is not eventually periodic, and
$\liminf_m p_w(m)/m\le1<1/\beta$. For the ceiling word
$\lceil(t+1)\alpha+\rho\rceil-\lceil t\alpha+\rho\rceil$ put
$\theta=t\alpha+\rho-\lceil t\alpha+\rho\rceil+1\in(0,1]$. Then
$w_{t+i}=\lceil\theta+(i+1)\alpha\rceil-\lceil\theta+i\alpha\rceil$,
the term $\lceil\theta\rceil$ is 1, and $\lceil\theta+i\alpha\rceil$
changes only at $\theta\equiv-i\alpha\pmod1$. These points cut
$(0,1]$ into at most $m+1$ intervals of the form $(a,b]$, so again
$p_w(m)\le m+1$, and the count of ones is
$\lceil N\alpha+\rho\rceil-\lceil\rho\rceil$.
Both kinds of words are therefore covered by the first sentence of
(c). $\square$

## 7. The same argument for other maps

For $3x-1$ the numerators follow $n_{t+1}=(3n_t-q)/2$ on odd steps,
and $|3n_t-q|\le3|n_t|+q$, so (1), (2) and the whole proof hold with
the same constant.

For $5x+1$ the numerators follow $(5n_t+q)/2$ on odd steps. Section 2
holds with 5 in place of 3, so (1) holds. On an odd step
$$
 |n_{t+1}|+\frac q3\le\frac{5|n_t|+q}2+\frac q3
 =\frac52\Big(|n_t|+\frac q3\Big),
$$
and $|n_t|+q/3$ does not increase on an even step, so
$|n_t|+q/3\le(5/2)^t(|r|+q/3)$ replaces (2). Section 4 then gives, in
place of the inequality of (a),
$$
 L<1+(\log5-1)(s+v)+\log(|r|+q/3),
$$
and Sections 5 and 6 give the slope $1/(\log5-1)=0.7564...$ in place
of $1/\beta$, which is less than 1.
