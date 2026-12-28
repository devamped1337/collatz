---
name: theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/_proof
desc: |
  At the pairs (8+3n,13+5n) the floors are ceil(5t/3)-1, so the
  coefficients and the exponents near the largest gap do not depend
  on n, and the nine-term sum cancels. The orbit of 8 closes. The
  censuses reduce to the lists with q=1 by L15013 (i). The companion
  lists are rotations of the family, with return 4.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/_proof

***

For [[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/_index|L15215]].
Parts 1 and 2 are direct computations from the definitions of
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013, which defines the coefficients, marks and integer $M$]].
Parts 3 and 4 use its clause (i) to reduce two exhaustive searches
to the lists with $q=1$; the searches are carried out by the
[[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence/_index|exact census]].

## 1. The pairs and their floors

Let $n\ge1$, $k=8+3n$ and $\ell=13+5n$. Then

$$
 5k-3\ell=1 ,
$$

so $\gcd(k,\ell)=1$. Also $\ell-k=5+2n>0$ and $2k-\ell=3+n>0$.

For $1\le t\le k$ one has $t\ell/k=5t/3-t/(3k)$ with
$0<t/(3k)\le1/3$. The largest integer below $5t/3$ is
$\lceil5t/3\rceil-1$, and three times it is at most $5t-1$, so it
is at most $5t/3-1/3\le t\ell/k<5t/3$. Hence

$$
 E_t=\lceil5t/3\rceil-1\qquad(1\le t\le k),\qquad E_0=0,
 \qquad E_{t+k}=E_t+\ell .
$$

In particular $E_0,\dots,E_{11}=0,1,3,4,6,8,9,11,13,14,16,18$ as far
as these indices are at most $k$. For $1\le t<k$ the increment
$E_{t+1}-E_t$ is $2,2,1$ for $t\equiv0,1,2\pmod3$, and
$E_1-E_0=1$. Since $k\equiv2\pmod3$, the values near $k$ are

$$
 E_{k-3}=\ell-5,\quad E_{k-2}=\ell-4,\quad E_{k-1}=\ell-2 .
$$

Next, $(k-3)\ell=k\ell-3\ell=k\ell-5k+1\equiv1\pmod k$, so
$h=k-3$ and $t-h\equiv t+3\pmod k$. As $h\ell=k(\ell-5)+1$, it
follows that $b=\ell-5$ and $\nu=1$. Thus $\chi_t=1$ exactly when
$t\ell\equiv0\pmod k$, that is when $t\equiv0\pmod k$.

## 2. The coefficients

The list is $d_0,\dots,d_7=0,-1,-1,-1,0,-1,0,1$, and for
$8\le t\le k-1$ it is $d_t=0$ if $3\mid t$ and $d_t=1$ otherwise.
The first eight entries contain five values $\pm1$ and each copy of
$(1,0,1)$ adds two, so there are $5+2n$ in all.
With $c=4$ the coefficients
$B_t=4(2^{d_t}-2^{d_{t+3}-\chi_t})$ are integers, since every
exponent is at least $-2$. They are:

- $B_0=4(1-2^{-2})=3$, $B_1=4(2^{-1}-1)=-2$, $B_2=4(2^{-1}-2^{-1})=0$;

- $B_3=4(2^{-1}-1)=-2$, $B_4=4(1-2)=-4$, $B_5=4(2^{-1}-2)=-6$,
  using $d_6=0$, $d_7=1$ and $d_8=1$;

- $B_6=4(1-2^{d_9})=0$ and $B_7=4(2-2^{d_{10}})=0$, since
  $9,10\le k-1$ for $n\ge1$;

- $B_t=0$ for $8\le t\le k-4$, since $t$ and $t+3$ lie in
  $[8,k-1]$ in the same class modulo three;

- $B_{k-3}=4(2-2^{d_0})=4$, $B_{k-2}=4(1-2^{d_1})=2$ and
  $B_{k-1}=4(2-2^{d_2})=6$, since $k-3,k-2,k-1$ are congruent to
  $2,0,1$ modulo three and $t+3\equiv0,1,2\pmod k$.

So $B$ is $(3,-2,0,-2,-4,-6)$, then $3n-1$ zeros at
$t=6,\dots,k-4$, then $(4,2,6)$. The marks are
$0,1,3,4,5,k-3,k-2,k-1$. The distance ending at $s=k-3$ is
$G=k-8=3n$, and the other seven distances are $1,1,2,1,1,1,1$.
So $G=3n\ge3$ is the unique largest distance, and $m=k-G=8$.

## 3. The vanishing sum

In window order the times are $k-3,k-2,k-1,k,k+1,\dots,k+5$. Their
coefficients are $4,2,6,3,-2,0,-2,-4,-6$. By section 1 their
exponents $E_{s+i}-E_s$ are

$$
 0,\ 1,\ 3,\ 5,\ 6,\ 8,\ 9,\ 11,\ 13,
$$

using $E_{k+t}=\ell+E_t$ with $E_1,\dots,E_5=1,3,4,6,8$ and
$E_s=\ell-5$. None of these numbers depends on $n$. Hence

$$
\begin{aligned}
 M&=4\cdot3^8+2\cdot3^7\cdot2+6\cdot3^6\cdot2^3+3\cdot3^5\cdot2^5
   -2\cdot3^4\cdot2^6-2\cdot3^2\cdot2^9-4\cdot3\cdot2^{11}-6\cdot2^{13}\\
  &=(26244+8748+34992+23328)-(10368+9216+24576+49152)\\
  &=93312-93312=0 .
\end{aligned}
$$

## 4. The gaps and the return

From $e_t=E_{t+1}-E_t+d_{t+1}-d_t$ and section 1:

- for $0\le t\le7$ the gaps are $0,2,1,3,1,2,3,2$;

- for $8\le t\le k-2$ they are $0,3,2$ for $t\equiv2,0,1\pmod3$,
  since the increments $1,2,2$ meet $d_{t+1}-d_t=-1,1,0$; this
  gives $n-1$ copies of $(0,3,2)$ followed by $0,3$;

- $e_{k-1}=\ell-E_{k-1}+d_0-d_{k-1}=2+0-1=1$.

Start at $x_0=8$ and apply $x_{t+1}=(3x_t+1)/2^{e_t}$:

$$
 8\xrightarrow{0}25\xrightarrow{2}19\xrightarrow{1}29
 \xrightarrow{3}11\xrightarrow{1}17\xrightarrow{2}13
 \xrightarrow{3}5\xrightarrow{2}4 ,
$$

then $n-1$ times $4\xrightarrow{0}13\xrightarrow{3}5\xrightarrow{2}4$,
and finally $4\xrightarrow{0}13\xrightarrow{3}5\xrightarrow{1}8$.
One lap composes to $x\mapsto(3^kx+C)/2^\ell$ for a rational $C$,
and $3^k\ne2^\ell$, so the periodic rational solution is unique.
It is the orbit of $8$, so $x_0=8$ and $q=1$. The zero gaps are
$e_0$ and one in each of the $n$ copies of $0,3$ or $0,3,2$, so
there are $n+1$. This proves part 1.

## 5. The values at $(11,18)$

At $n=1$, $D=2^{18}-3^{11}=262144-177147=84997$ and $h=8$. For each
mark $s$ the table gives the coefficients $B_{s+i}$ and exponents
$E_{s+i}-E_s$ for $0\le i\le m$, with
$E_0,\dots,E_{11}=0,1,3,4,6,8,9,11,13,14,16,18$. The integer is
$M=\sum_iB_{s+i}3^{m-i}2^{E_{s+i}-E_s}$.

| $s$ | $G$ | coefficients | exponents | $M$ |
|---|---|---|---|---|
| 0 | 1 | 3,-2,0,-2,-4,-6,0,0,4,2,6 | 0,1,3,4,6,8,9,11,13,14,16 | $254991=3D$ |
| 1 | 1 | -2,0,-2,-4,-6,0,0,4,2,6,3 | 0,2,3,5,7,8,10,12,13,15,17 | $509982=6D$ |
| 3 | 2 | -2,-4,-6,0,0,4,2,6,3,-2 | 0,2,4,5,7,9,10,12,14,15 | $169994=2D$ |
| 4 | 1 | -4,-6,0,0,4,2,6,3,-2,0,-2 | 0,2,3,5,7,8,10,12,13,15,16 | $339988=4D$ |
| 5 | 1 | -6,0,0,4,2,6,3,-2,0,-2,-4 | 0,1,3,5,6,8,10,11,13,14,16 | $169994=2D$ |
| 8 | 3 | 4,2,6,3,-2,0,-2,-4,-6 | 0,1,3,5,6,8,9,11,13 | $0$ |
| 9 | 1 | 2,6,3,-2,0,-2,-4,-6,0,0,4 | 0,2,4,5,7,8,10,12,13,15,17 | $169994=2D$ |
| 10 | 1 | 6,3,-2,0,-2,-4,-6,0,0,4,2 | 0,2,3,5,6,8,10,11,13,15,16 | $169994=2D$ |

The [[theory/g0_cycles/L15215_vanishing_lifted_sum_for_seven_unit_displacements/evidence/_index|evidence]]
evaluates every row exactly. This proves part 2.

## 6. Reduction of the censuses

Take any coprime pair with $2\le k<\ell<2k$, the inverse length
$h\ell\equiv1\pmod k$ and any list with entries in $\{-1,0,1\}$.
Then $h\ell=kb+1$, so $\nu=1$. The factor $c=4$ is a power of two
that makes every $B_t$ integral, and the marks contain every time
with $B_t\ne0$. These are the hypotheses of
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013 (i)]],
which states that $|D|/\gcd(|D|,M)=Q$ with $Q=q$ when $\nu=1$. If
$M=0$ at some distance then $\gcd(|D|,0)=|D|$, so $q=Q=1$.

At least one time is marked. Along the single cycle of addition of
$h$ modulo $k$ the differences $d_t-d_{t-h}$ sum to zero while the
$\chi_t$ sum to one, so $d_t=d_{t-h}-\chi_t$ fails somewhere.

The return is $x_0=S/(2^{d_0+1}D)$ with

$$
 S=\sum_{t=0}^{k-1}3^{k-1-t}2^{E_t+d_t+1}\in\mathbb Z ,
$$

since $E_t+d_t+1\ge0$. As $D$ is odd, $q=|D|/\gcd(|D|,S)$, so $q=1$
exactly when $|D|$ divides $S$.

Hence to find every list with $M=0$ somewhere it suffices to find
every list with $|D|\mid S$ and to evaluate $M$ at each of its
distances. The evidence does this by exact integer arithmetic.

For part 3 it enumerates, at each coprime pair with $3\le k\le18$,
all $3^k$ lists with entries in $\{-1,0,1\}$. It splits each list
into its first $\lfloor k/2\rfloor$ entries and the rest and matches
the residues of the two partial sums of $S$ modulo $|D|$. The lists
with $q=1$ number $5,20,6,4,2,2,89,2,12,2$ at the pairs
$(3,5),(5,8),(7,11),(8,13),(9,14)$,
$(11,18),(12,19),(14,23),(17,27),(17,28)$ and none elsewhere.
Among their distances $M$ vanishes exactly at the six listed in
part 3. Section 7 gives the returns of the companion lists.

For part 4 it tests every list with three entries $\pm1$ at every
coprime pair with $3\le k\le30$. Exactly the ten lists of part 4
satisfy $|D|\mid S$, and $M\ne0$ at each of their distances. The
gaps of $(1,1,0,0,0,0,-1)$ at $(7,11)$ are $(1,1,1,2,1,1,4)$, and
the orbit
$-17\to-25\to-37\to-55\to-41\to-61\to-91\to-17$ closes under
$x\mapsto(3x+1)/2^{e}$ with these gaps, so $x_0=-17$ and
$D=2^{11}-3^7=-139$.

As a check that does not use this reduction, the evidence also
evaluates $M$ at every distance of every list with entries in
$\{-1,0,1\}$ for $k\le10$ and at $(11,18)$, and of every list with
three unit changes for $5\le k\le16$. It finds vanishing only at the
two lists of part 3 at $(11,18)$.

## 7. The companion lists

Let $n\ge1$, let $k$, $\ell$, $d_t$, $e_t$ and $x_t$ be as in
sections 1 to 4, and let $d'$ be the list
$(1,0,1,1,-1,-1,-1,0,-1,0,1)$ followed by $n-1$ copies of
$(1,0,1)$. Write $\theta_t=1$ if $t\equiv3\pmod k$ and
$\theta_t=0$ otherwise. Then

$$
 d'_t=d_{t-3}+\theta_t .
$$

Indeed $d_{k-3},d_{k-2},d_{k-1}=1,0,1$ are the first three entries
of $d'$. Next, $d_0+1=1$ and $d_1,\dots,d_7=-1,-1,-1,0,-1,0,1$ are
the following eight, and $d_8,\dots,d_{k-4}$ are the remaining
$n-1$ copies of $(1,0,1)$.

By section 1, $h=k-3$ and $h\ell=k(\ell-5)+1$. Hence

$$
 E_{t-3}=E_{t+h}-\ell
 =\Bigl\lfloor\frac{t\ell+1}k\Bigr\rfloor-5
 =E_t-5+\theta_t ,
$$

since the floor exceeds $E_t$ exactly when
$t\ell\equiv-1\equiv-h\ell\pmod k$, that is when
$t\equiv-h\equiv3\pmod k$. The two displays together give
$E_t+d'_t=E_{t-3}+d_{t-3}+5$. So the gaps of $d'$ are
$e'_t=e_{t-3}$, a rotation of the gaps of $d$. The periodic rational
solution is unique, so its states are $x'_t=x_{t-3}$. In the orbit
of section 4 the state is $4$ at the times $8,11,\dots,k-3$. The
return of $d'$ is therefore $x'_0=x_{k-3}=4$. At $n=1$ the orbit is

$$
 4\to13\to5\to8\to25\to19\to29\to11\to17\to13\to5\to4 .
$$

With section 6 this proves part 3.
