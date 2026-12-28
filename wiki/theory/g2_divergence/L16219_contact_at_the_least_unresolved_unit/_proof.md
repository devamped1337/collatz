---
name: theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_proof
desc: |
  Vary Subbarao's initial multiplier and detect an excursion
  by one tilted parity count. A separate lifting argument
  gives a longer delay at an individual ceiling.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_proof

[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|..]]

***

For [[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|L16219]]
put $\rho=3/2$, $r=\log_2\rho$, $\theta=1+r$, and
$\gamma=r/\theta$. Let $X=3^N$. We first use Muralidhara
Subbarao's protection argument from
[[../library/subbarao_2026_collatz_companion/theorem_18_3|Theorem 18.3]].

## How a high site gives a delay

Every smaller unit reaches one while staying inside $X$.
A meeting while the prefix of $A_N$ is inside would give
such a completion for $A_N$ too. Since $Sx+1\le\rho(x+1)$,
contact at odd index $k+W_N$, if finite, requires
$$
             \rho^{k+W_N}(A_N+1)>3^N.
$$
Writing $L=\log_2(A_N+1)$ and using $k\le L$ gives
$$
             W_N>(N-L)/\gamma .
$$
It suffices therefore to find any unit with an odd site
above $X$. This unit bounds $A_N$ from above.

## Many multipliers

Take $b=\lfloor d/75\rfloor$, $B=2^b$, $D=d+b+1$, and set
$$
  J=\left\lceil\log_{27/16}(2\cdot3^D/B)\right\rceil,\qquad
  n=4J,\qquad M=(27/16)^J .
$$
For large $d$ we have $8d\le n\le9d$, since
$(27/16)^2<3$ and $(27/16)^{9/4}>3\rho^{1/75}$.
In particular $600b\le n\le700b$.

Use the half of the ceiling indices with $q=N-D$ even.
Here $q\ge2$. For each $B\le v<2B$ congruent to 15
modulo 24 put $x=v2^q-1$. This is a unit. The first
$q-1$ rises multiply $x+1$ by $\rho$ at each step.
Since $v3^q\equiv7\bmod8$, the next gap is two, giving
$$
 y=S^q x=(v3^q-1)/2\equiv3\pmod4.
$$
Let $T$ be the shortcut. After two more shortcut steps,
$$
 z_v=T^2 y=(9v3^q+1)/8=(9v+1)/8+9vZ,\quad Z=(3^q-1)/8.
$$
As $q$ ranges through the consecutive even indices, $Z$
is uniform modulo $2^n$. Indeed $\nu_2(9^k-1)=3+\nu_2(k)$
by squaring, so the powers of nine run exactly through
the class one modulo eight in a period of length $2^n$
modulo $2^{n+3}$. The sample has $2^{9d}$ such indices.

The event in [[theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/_index|L16221]]
depends only on this residue of $Z$. On that event some
$v$ gives
$$
 T^n z_v\ge M z_v > M B3^q\ge2\cdot3^N .
$$
The last odd departure before this value is above $3^N$:
its shortcut image, possibly followed by halvings, has
to reach the displayed size. Thus $A_N+1\le v2^q<2^{N-d}$.
There are $\gg B$ choices of $v$. Including the restriction
to even $q$, the proportion obtained is
$$
  \gg\frac{B}{n^2 2^{b/4}M}
  \gg 3^{-d}\frac{(4/3)^b}{n^2 2^{b/4}}
  \ge 3^{-d}2^{d/500}
$$
after absorbing constants for large $d$, since
$\log_2(4/3)>0.41$. For comparison, if the multiplier $v$
were fixed, a prescribed rise factor of order $3^d$ would
cost at most $O(3^{-d})$ in probability for this test:
the mean of the parity multiplier is one.

## A single multiplier

For $H$ large put $f=\lfloor\log_2 H\rfloor-2$,
$D=\lfloor\gamma f\rfloor$. In the interval choose
$N=q+D$ with $q\ge2$ even and
$$
                   15\cdot3^q\equiv-1\pmod{2^{f+3}}.
$$
Such $q$ form one class modulo $2^{f+1}$ by the power
calculation above. Removing $N<D+2$ leaves at least a full
period. Put $x=15\cdot2^q-1$. After the gap of two,
$S^q x+1=(15\cdot3^q+1)/2$ is divisible by $2^{f+2}$.
There are at least $f$ more rises. Hence
$$
 S^{q+f}x+1=\rho^f(15\cdot3^q+1)/2>3^N+1
$$
since $\rho^f\ge3^D$. It follows that $A_N+1\le15\cdot2^{N-D}$
and $W_N>(D-\log_2 15)/\gamma$. This gives (2).

## The means

Take $d=\lfloor(\log_2 H-2)/9\rfloor$. After omitting
$N<d+\lfloor d/75\rfloor+3$ there remains a full interval
of $2^{9d+1}\asymp H$ indices. On the favorable indices
of (1), each quantity in (3) is $\gg3^d$ by $2^\theta=3$,
$\rho^{1/\gamma}=3$, and
[[theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/_index|L16216]].
The means are therefore $\gg2^{d/500}\gg H^{1/4500}$.
