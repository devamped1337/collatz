---
name: theory/g2_divergence/L16142_odd_runs_and_discounted_depth/_proof
desc: |
  Follow a long odd run and then a path returned to a
  residue class by changing each image by at most 2^k.
  Two finite parity words force incompatible changes in
  the discounted maximum during the first run.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16142_odd_runs_and_discounted_depth/_proof

***

Use (1) of [L16142](_index.md). Fix a lower bound $-B$ for
$u$, with $B\ge0$. Write $a(x)=v_2(x+1)$ and $\alpha=\log_2 3$.

## 1. Two points in the same run

For odd $x$ we have
$$
 Tx+1=\tfrac32(x+1),\qquad a(Tx)=a(x)-1 .
$$
For even $x$ we have $a(x)=0$. Thus $a(x)$ is exactly the
number of consecutive odd departures from $x$ before the
first even one. In particular
$$
 T^i(2^k-1)=3^i 2^{k-i}-1\qquad(0\le i\le k).
$$
All $k$ odd sites are at least $x_k=2^k-1$. For large $k$
they satisfy (1). Summing first over the entire run, then
over its first $j=\lfloor k/2\rfloor$ steps, gives
$$
 u(x_k)\ge ck-B,\qquad u(x_k)-u(y_k)\ge cj.
$$
Put $P=\log_2 x_k$ and $Q=\log_2 y_k$. Then
$P/k\to1$, $Q/k\to(1+\alpha)/2$ and $Q>P>0$. We have
$$
 V(x_k)\ge\frac{ck-B}{P},\qquad
 V(x_k)-V(y_k)\ge
 \left(1-\frac P Q\right)V(x_k)+\frac{cj}{Q}.
$$
Substitute the first lower bound on the right of the second.
Its limit is $c(\alpha-1)/(1+\alpha)+c/(1+\alpha)$.
This proves both lower limits without any upper bound on $V$.
Both starts tend to infinity and are $-1$ modulo $2^{k-j}$.
Thus if $V=A+o(1)$ and $A$ has a finite limit at $-1$ along
such sequences, the second difference tends to zero,
contradicting the positive gap.

## 2. A jump in either direction

Fix $k\ge0$, a sign $\sigma$ and $c'<c$. If (b) fails, some
threshold $Y$ gives
$$
 u(z+\sigma2^k)\le u(z)+c'
 \quad\text{whenever } z\ge Y,\quad z\equiv 2^k-1\pmod{2^{k+1}} .
$$
Enlarge $Y$ beyond $2^{k+1}$ and the threshold in (1).
Take $x\ge Y$ with $x\equiv-1\pmod{2^{k+1}}$. It is odd,
and $Tx+1=3(x+1)/2$ is divisible by $2^k$. Hence $Tx$ lies
in one of two classes modulo $2^{k+1}$. Define a successor
$$
 Sx=\begin{cases}
 Tx,&Tx\equiv-1\pmod{2^{k+1}},\\
 Tx+\sigma2^k,&Tx\equiv2^k-1\pmod{2^{k+1}}.
 \end{cases}
$$
This returns to the starting class for either sign. Also
$Sx\ge(3x+1)/2-2^k>x$, so iteration never leaves the range of
the inequalities. With $s=\max(c',0)<c$, each step gives
$$
 u(Sx)\le u(Tx)+s\le u(x)-(c-s).
$$
Arbitrarily many such steps contradict the global lower bound.
This proves the assertion, including $k=0$. For the positive
sign only bit $k$ changes, counting from bit zero, so omission
of that bit is impossible. For any fixed $k$,
$\log_2(z+2^k)-\log_2 z\to0$. Uniform continuity of $\Phi$
would force the corresponding jumps to tend to zero, also
impossible by taking $c'=c/2$.

## 3. Two incompatible changes of the maximum

For every positive $x$,
$$
 \log_2(Tx+1)\le\log_2(x+1)+\alpha-1.
$$
The odd case is equality and the even case follows by
halving $x$. Consequently
$$
 a(T^i x)-ri\le\log_2(x+1)+(\alpha-1-r)i\longrightarrow-\infty .
$$
The maximum exists and splitting off the first term gives
$$
 D_r(x)=\max\{a(x),D_r(Tx)-r\}.                            \tag{2}
$$
Suppose $u=\lambda D_r+\mu\log_2 x+g(x)$ with $g=o(\log x)$.
Starting from $2^k$ gives $k$ even steps followed by the cycle
of $1,2$, so $D_r(2^k)=\max(0,1-rk)$. The lower bound on $u$
forces $\mu\ge0$ upon division by $k$ and passage to the limit.

We will prescribe the first few parities, using $1$ for odd
and $0$ for even. A word of length $\ell$ specifies exactly
one residue modulo $2^\ell$. Indeed, if $x$ gives that word
then adding $2^\ell m$ preserves the first $\ell$ parities
and adds $3^J m$ to the final value, with $J$ the number of
ones. This follows step by step, since at each step the
difference is halved and is also multiplied by three for an
odd departure. Taking $m=0,1$ at the least nonnegative
representative gives opposite next bits. Starting with the
empty word proves the residue assertion by induction.

Take two families of words beginning with $1^k0$. In each
case choose the least nonnegative representative $x$ and
write $w_i=T^i x$. It is positive, and $a(x)=k$ shows
$x\ge2^k-1$. Both word lengths are $O_r(k)$, so
$\log_2 x,\log_2 w_k=O_r(k)$, by the representative bound
and the growth bound above. All initial $k$ departures are
odd with $w_i\ge x$. Hence (1) gives for all large $k$
$$
 \lambda\big(D_r(x)-D_r(w_k)\big)
 \ge ck+\mu\log_2(w_k/x)-g(x)+g(w_k)
 \ge \big(c+\mu(\alpha-1)\big)k+o(k),                   \tag{3}
$$
using $w_k\ge(3/2)^k x$ and $\mu\ge0$.

**First word.** Take $1^k0^M$, where
$M=\lceil(\alpha k+2)/r\rceil$. As $x+1\le2^{k+M}$,
$$
 w_k=3^k(x+1)/2^k-1<3^k2^M,\qquad
 w_{k+M}=w_k/2^M<3^k .
$$
Thus $w_{k+M}+1\le3^k$. For $i\ge0$,
$$
 a(w_{k+M+i})-r(M+i)
 \le\alpha k-rM+(\alpha-1-r)i < 0.
$$
The $M$ preceding sites from time $k$ are even. Therefore
$D_r(w_k)=0$, and (2) gives $D_r(w_i)=k-i$ for $0\le i\le k$
by backward induction. Dividing (3) by $k$ and taking limits
gives $\lambda\ge c+\mu(\alpha-1)$.

**Second word.** Take $1^k0\,1^M0$, where
$M=\lfloor k+r(k+1)\rfloor+1$. The site $w_{k+1}$ has depth
$M$. For $0\le i<k$ it contributes
$$
 M-r(k+1-i)>k\ge a(w_i)
$$
to the maximum starting from $w_i$. Thus (2) gives
$D_r(w_i)=D_r(w_{i+1})-r$ throughout these $k$ odd steps.
Now $D_r(x)-D_r(w_k)=-rk$, and (3) forces
$-r\lambda\ge c+\mu(\alpha-1)$. This contradicts the first
word since $r>0$ and $c+\mu(\alpha-1)>0$, proving (c).
