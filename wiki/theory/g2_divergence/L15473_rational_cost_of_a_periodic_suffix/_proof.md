---
name: theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_proof
desc: |
  At the date when the denominator loses its last three, apply
  the distinct-input estimate to the remaining preperiod. The
  inverse recurrence then recovers the original height.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_proof

***

For [[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_index|L15473]],
write $X_i=T^i(X)$ with $X=x/q$. We use
[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|L15472]]
for necessity. The construction from a cut works for every word.

## 1. Making a periodic continuation

For a word $U$ of length $d$ with $k$ ones, let $J_j(U)$ count
ones in its first $j$ letters and put
$$
     N(U)=\sum_{j<d,\,U_j=1}2^j3^{k-J_{j+1}(U)} .
$$
Starting from an endpoint $Y$ of odd denominator, the unique
preimage with word $U$ is
$$
                   \frac{2^dY-N(U)}{3^k}.                    \tag{3}
$$
Indeed the inverse branches $Y\mapsto2Y$ and
$Y\mapsto(2Y-1)/3$ force the specified parity, and composing
in reverse chronological order gives (3). Thus the initial
point for a repeated nonempty block $V$ of length $p$ with
$v$ ones is
$$
                   Y=\frac{N(V)}{2^p-3^v}.                  \tag{4}
$$
The denominator is nonzero and odd. The numerator is at most
$3^p-2^p$ by summing the bound $2^j3^{p-1-j}$, so
$h(Y)=O(p+1)$, also for any rotation of the block.

For a cut in (iii), take the first $p$ bits of the suffix as
$V$ in (4). Repetition gives the prescribed suffix even if
the last period is incomplete. Pull back by (3) with
$U=w[0,l)$ and $k=J_l$. From (1) on the card,
$$
 B(l)\ge\max(l,\theta k),\qquad N(U)\le l\,2^{B(l)} .         \tag{5}
$$
Indeed each term of $N(U)$ is $2^{j+\theta(k-J_j)-\theta}$.
If $Y=A/D$ in lowest terms, use the integer numerator
$2^l A-DN(U)$ and denominator $D3^k$ before reduction.
Since $h(Y)=o(n)$, we obtain $h(X)\le B(l)+o(n)$ and
$\log(q_*)\le\log D=o(n)$. This proves (i), which gives (ii)
because $c\le h(X)$.

## 2. Locating the actual period

Take any witnesses as in (ii). By L15472(b) for all sufficiently
large $n$ they have a true preperiod $l\le c+o(n)$ and least
period $p=o(n)$. In particular $l+p<n$ for all sufficiently
large $n$. Use $Y=X_l$ and $k=J_l$ from this actual entry.
By (4), every cyclic site has height $o(n)$ uniformly.
L15472(a) at $t=l$ gives $v_s(x)=o(n)$ for each fixed odd
prime $s$ on nonzero starts. Hence $\log|x|=c+o(n)$ there.

At a reduced state $a/d$, $d>0$ odd, a zero step leaves the
denominator unchanged. At a one step the only possible
cancellation from $d$ has size
$\gcd(3a+d,d)=\gcd(3,d)$. Thus each one removes exactly one
factor of three while one is present. No cyclic site can have
such a factor, since a lap with a one would remove it and a lap
of zeros fixes only zero. Put $r=v_3(q)$. It follows that
$r\le k$ and the reduced denominator at entry is $q/3^r$.
In particular $\log(q/3^r)=o(n)$.

## 3. Odd departures after cancellation

Take the first $i$ with $J_i=r$, including $i=0$ if $r=0$.
Write $L=l-i$. We show $k-r=o(n)$. If it failed, pass to a
subsequence with $k-r$ bounded below by a fixed positive
multiple of $n$, so $L$ is also at least this large.

The $L$ inputs from $X_i$ through $X_{l-1}$ are distinct,
since a repeat gives earlier cycle entry. Their restricted
word satisfies (C) relative to $L$ by copying both boundary
cuts and scaling the tolerance by a fixed lower bound on $L/n$.
The reduced denominator of $X_i$ is $q/3^r$ and has $o(L)$
bits. Its height is $O(L)$ by the unreduced recurrence
$|x_{j+1}|+q\le(3/2)(|x_j|+q)$. Thus L15472(b) gives
$$
                       h(X_i)\ge L-o(n).                     \tag{6}
$$
On the other hand, dividing (3) through by its powers of three
on the remaining segment gives
$$
     X_i=2^L 3^{-(k-r)}Y
               -\sum_{i\le j<l,\,w_j=1}2^{j-i}3^{-(J_{j+1}-r)} .
$$
Set $M=\max_{i\le j\le l}(j-i-\theta(J_j-r))\ge0$.
The real size is at most $2^M(|Y|+L)$, and the reduced
denominator costs $o(n)$ bits, so $h(X_i)\le M+o(n)$.
For a maximizing $j$, (6) implies
$$
              (l-j)+\theta(J_j-r)=L-M=o(n).
$$
Both terms are nonnegative, hence $k-r\le(l-j)+(J_j-r)=o(n)$,
a contradiction. In particular
$$
                       \log q=\theta k+o(n).                 \tag{7}
$$

## 4. Height and uniqueness

As in §1, $h(X)\le B(l)+o(n)$. To prove the reverse comparison
with $c$, we already have $c\ge l-o(n)$. If $B(l)-c$ were at
least a fixed positive multiple of $n$ on a subsequence, so
would be $B(l)-l$ after decreasing that multiple. A maximizing
$j$ in (1) would then be less than $l$ and start with a one.
Indeed at a zero increasing the index by one increases the
expression. Its term gives $N(U)\ge 2^{B(l)-\theta}$, which
dominates $|2^lY|$ by an exponential factor. Therefore $x\ne0$
and (3) and (7) give
$$
       \log|x|=\log q-\theta k+\log|2^lY-N(U)|
                         \ge B(l)-\theta-o(n).
$$
Since $\log|x|=c+o(n)$, this contradicts the proposed gap.
Thus $B(l)\le c+o(n)$, and $c\le h(X)$ proves (2) and (iii).

For two sequences as in (ii), compare at the later of their
entries. Both reduced states have $o(n)$ bits, with at least
$(1-b)n-o(n)$ common departure bits left. Their integer cross
difference is divisible by two to the number of common bits,
by [[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_proof|the divisibility argument in L15472]].
It has size at most $2^{o(n)}$ and hence vanishes eventually.
Pulling back by the same prefix proves eventual equality of the
original starts.

## 5. Sublinear denominator size

If $\log q=o(n)$, (7) forces $J_l=o(n)$ for the true entry.
Then $l\le B(l)\le l+\theta J_l$ gives $h(X)=l+o(n)$.
Conversely for any cut with $l\le bn+o(n)$ and $J_l=o(n)$,
the periodic construction has $\log q\le\log D+\theta J_l=o(n)$
and $h(X)\le l+o(n)$. This proves the final assertion.
