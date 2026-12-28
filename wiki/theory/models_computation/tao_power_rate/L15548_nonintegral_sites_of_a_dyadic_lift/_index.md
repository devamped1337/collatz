---
name: theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift
desc: |
  If the reflected series converges, the lift agreeing with
  the ternary coordinates has a unique positive parameter.
  Its nonintegral sites have count exponent log base three
  of three halves. A separate cycle test decides uniform
  positivity relative to height.
tags: []
sources: []
id: L15548
statement: |
  Take odd C>=3, B=3/2, y_n=C B^n-1, R, V_t and H_* as in
  L15547. Assume H_*<infinity. On pairs (b,z) with b odd
  2-adic and z 3-adic let E consist of (-1,y_n), n>=0, and
  the pairs obtained by finitely many steps applying P_g(w)=
  (2^g w-1)/3 to both coordinates for an integer g>=1 with
  2^g z=1 mod 3.
  Use g=v_2(3b+1) and S(b,z)=((3b+1)/2^g,(3z+1)/2^g).
  Let B_j be the product of the first j forward factors 3/2^g,
  B_0=1, H=lim_j R(z(S^j x))/B_j and L=sum_(j>=0) 1/(3 B_j).
  Both are finite and positive. For a=C/H_*>0 the lift
  u=aH-L is positive dyadic and equals z in Z_3 everywhere.
  It satisfies u(Sx)=(3u(x)+1)/2^(g(x)). Agreement as a dyadic
  at even one vertex forces that a.
  Nonintegral vertices correspond bijectively to t>=0,
  v in V_t and k>=1, with b=-v, H=H_* 3^t B^k and
  u=C 3^t B^k-v of reduced denominator 2^k.
  Count pairs (x,e) in E times the nonnegative integers with
  2^e H(x)<=Y. Let M count 2^e u(x) nonintegral, N those with
  dist(2^e u(x),Z)>1/16, J those with e=0, z prime to three
  and u in Z+1/2. M is the sum of #V_t over t>=0, k>=1,
  0<=e<k with H_* 3^t B^k 2^e<=Y. As Y grows all three counts
  are Y^(tau+o(1)), tau=log_3 B. In particular N is
  o(Y ln ln Y / sqrt(ln Y)). The sum over E of
  (dist(u,Z)/H)^s converges for s>tau and diverges for
  0<s<tau. The infimum of u/H on E is positive iff no
  C 2^t-v with v in V_t is periodic under the positive shortcut
  T of L15547. [map: simultaneous odd return S and shortcut T]
status: proved
tier: 0
depends_on: [L14150, L15547]
created: 2026-12-26T11:37:09Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_proof|_proof]]: Follow each vertex to the ray. Before the dyadic denominator
clears, the reflected first visit and that denominator
identify the vertex. On the remaining paths a product over
odd departures controls the ratio to height.

[[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence/_index|evidence/]]: Enumerate formal sites by individual inverse shortcuts and
by reflected first visits. Compare their exact values and
relative heights and check the repeated laps at two.

***

**If the height is finite, a unique dyadic lift agrees with
the prescribed ternary coordinates. Its nonintegral vertices
can be listed exactly.**

## Statement

Use $C,B,y_n,R,V_t$, and $H_*$ from
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|the reflected series]].
In particular $C\ge3$ is odd, $B=3/2$, and $y_n=CB^n-1$.
Assume throughout that
$$
 H_*=\sum_{t\ge0}2^{-t}\sum_{v\in V_t}R(C2^t-v)<\infty .
$$

A vertex $x=(b,z)$ has an odd binary integer $b\in\mathbb Z_2$
and a ternary integer $z\in\mathbb Z_3$. Start with the ray
$x_n=(-1,y_n)$ for $n\ge0$. Let $E$ consist of the ray and
all vertices reached by finitely many inverse steps
$$
 (b,z)\longmapsto (P_g(b),P_g(z)),\qquad
 P_g(w)=\frac{2^g w-1}{3},\quad g\ge1,\quad 2^g z\equiv1\bmod3.
$$
The gap $g$ is an integer. Identify vertices only when both
coordinates agree. For $x\in E$ let $g(x)=v_2(3b+1)$ and
$$
 Sx=\left(\frac{3b+1}{2^{g(x)}},\frac{3z+1}{2^{g(x)}}\right),
 \qquad B_j(x)=\prod_{i=0}^{j-1}\frac3{2^{g(S^i x)}} ,
 \qquad B_0=1.
$$
Write $z(x)$ for the second coordinate. The height and the sum
$$
 H(x)=\lim_{j\to\infty}\frac{R(z(S^j x))}{B_j(x)},
 \qquad L(x)=\frac13\sum_{j\ge0}\frac1{B_j(x)}
$$
are both finite and positive.

**Agreement.** For the positive parameter $a=C/H_*$, put
$u=aH-L$. Every $u(x)$ is a positive dyadic rational with
image $z(x)$ in $\mathbb Z_3$. It obeys
$u(Sx)=(3u(x)+1)/2^{g(x)}$. If $a'H(x)-L(x)$ is dyadic
and has image $z(x)$ at any one vertex, then $a'=a$.

**Nonintegral vertices.** They are in bijection with the triples
$t\ge0$, $v\in V_t$, $k\ge1$ for integer $t,k$. Their values are
$$
 b=-v,\qquad H(x)=H_*3^t B^k,\qquad
 u(x)=C3^t B^k-v .                                               \tag{1}
$$
The reduced denominator is $2^k$.

**Counts.** A formal site is a pair $(x,e)$ with $x\in E$
and integer $e\ge0$. Its height and value are $2^eH(x)$ and
$2^e u(x)$. Count distinct pairs separately even if the values
coincide. Put $\|w\|=\operatorname{dist}(w,\mathbb Z)$ and
$\tau=\log_3 B$. Among sites of height at most $Y$, let $M(Y)$
count nonintegral values and $N(Y)$ count those with
$\|2^e u(x)\|>1/16$. Let $J(Y)$ count those with $e=0$,
$3\nmid z(x)$, and $u(x)\in\mathbb Z+1/2$. Then
$$
 \begin{aligned}
 M(Y)&=\sum_{\substack{t\ge0,\ k\ge1,\ 0\le e<k\\
                       H_*3^t B^k 2^e\le Y}}\#V_t,\\
 J(Y)&\le N(Y)\le M(Y),\\
 F(Y)&=Y^{\tau+o(1)}\quad(F\in\{J,N,M\},\ Y\to\infty).
 \end{aligned}                                                   \tag{2}
$$
In particular $N(Y)=o(Y\ln\ln Y/\sqrt{\ln Y})$. The sum
$$
                \sum_{x\in E}\left(\frac{\|u(x)\|}{H(x)}\right)^s
                                                                    \tag{3}
$$
converges for $s>\tau$ and diverges for $0<s<\tau$.

**Uniform positivity.** With the usual positive shortcut $T$,
$$
 \inf_{x\in E}\frac{u(x)}{H(x)}>0
 \quad\Longleftrightarrow\quad
 C2^t-v\text{ is nonperiodic under }T
 \text{ for every }t\ge0,\ v\in V_t .                            \tag{4}
$$
The right side fails for $C=3$ since $3-1=2$ lies on a cycle.

## What it says

The half-integers at odd vertices with ternary unit coordinate
already give the full exponent. The lower bound holds for every
sufficiently large height cutoff. The count does not need the
uniform lower bound in (4).

## What it does not give

The convergence assumption is unproved here for every choice
of $C$. The calculation gives no example meeting both that
assumption and (4). It leaves (3) at $s=\tau$ undecided.
Parameter uniqueness uses dyadic agreement with the ternary
coordinate. No converse from a small count alone is claimed.
The binary coordinate of the root is $-1$, while its real
value is $C-1$. These implications do not produce an escaping
positive integer.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/_index|L15312]]
uses the same inverse branches with weight exponent $8/7$
and describes the mass on positive odd integers of a law
fixed by the dual kernel. [[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_index|L14202]]
studies the sum of inverse weights over all lengths for
exponents above one. Here the height uses the first power
along a prescribed ray. The denominator determines the
remaining index $k$ in (1), giving the exact sum in (2).
After the denominator clears, ordinary periodicity decides
whether the ratio in (4) stays bounded away from zero.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending pages were searched for dyadic
lifts, formal sites, the negative fixed point, odd binary and
ternary coordinates, $CB^n-1$, $C2^t-v$, and $3^t B^k$.
The comparison concerns these records. No outside literature
search was made or priority inferred.

## Standing

Recorded at tier 0. Astra working texts gave the inverse family
and the finite extension used to define its height. A separate
Astra reader independent of the writers and the card author
checked both arguments, including the possible even target
in (4). The Astra card author read both texts in full, took
the definitions of the map and statistics from the relevant
sections of the general arguments, and derived (1) through
(4) on this family. No general result on simultaneous
components is assumed. No independent verification record
is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547]]
supplies the pointwise limits, the reflected tree, and the
two row exponents. The elementary finite-segment estimate of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the product on ordinary integer paths in (4).
These tier 0 estimates are used as stated. The stronger
conditional exponent in L14150 is unnecessary.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_proof|proof]]
check consistency at different meetings with the ray, the
padding of the reflected path, and the endpoint of the last
gap at an even integer. The [[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/evidence/_index|finite comparison]]
counts the sites by two methods in units of the root height
and checks extra laps at the target two.

## Roadmap

The conditional assertions are proved. To exhibit a lift
with a uniform positive lower bound one needs a common $C$
for which the reflected series converges and the cycle test
in (4) holds.
