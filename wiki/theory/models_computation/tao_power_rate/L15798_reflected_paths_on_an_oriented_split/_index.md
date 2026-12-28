---
name: theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split
desc: |
  On an oriented split, the counts of two affine starts
  have a Brownian path between them. Tests at powers of
  three locate that path at fixed times. Occupation sums
  give the two reflection terms.
tags: []
sources: []
id: L15798
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on Z_2, with J_n counting odd
  departures before n. Use the split measure mu, distance
  d and upper class indicators p of L15796 and L15797.
  Fix g(u)=3^a u+I different from the identity e, a in Z,
  I in Z[1/3]. The event A={p_e=0,p_g=1} has mass
  (d(e,g)+a)/2>0. Use normalized mu on A.
  Set S(u)=3u, b(u)=sum over j in Z of (p_(S^j)(u)-[j>=0]),
  E_i={p_e=i}, x_0=u, x_1=gu and take f_i in L^1(E_i,mu).
  At n=floor(Nt) set Y_N=(J_n(u)-n/2)/sqrt(N),
  Z_N=(a+J_n(gu)-n/2)/sqrt(N), U_N=-b(T^n u)/sqrt(N),
  V_N=b(T^n(gu))/sqrt(N), and
  A_N^i=sum_(0<=j<n) f_i(T^j x_i)/sqrt(N).
  Take independent Brownian motions B_-, X, B_+ from zero
  of variance rate 1/4. Put R_- and R_+ equal to the running
  maxima of B_- minus X and X minus B_+ respectively.
  Put Y=B_- minus R_- and Z=B_+ plus R_+.
  As N tends to infinity, jointly,
  (Y_N,Z_N,A_N^0,A_N^1) tends in law to
  (Y,Z,4 mu(f_0) R_-,4 mu(f_1) R_+), with mu(f) the
  integral of f, after linear
  interpolation, uniformly on compact time intervals.
  At any finite list of positive times (U_N,V_N) tends
  jointly to (X-Y,Z-X). Given Y,Z on [s,t], 0<s<t,
  X(t) is uniform between their endpoints and X runs
  backwards with a fresh Brownian driver of variance
  rate 1/4 reflected between those paths.
  [map: shortcut T on binary integers]
status: proved
tier: 0
depends_on: [L15796, L15797]
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof|_proof]]: Carry every probe to the same cut. Reverse a pair of
killed paths with a reflected point between them by an
exact transpose on a staggered lattice. Occupation at
the two faces identifies the two reflection terms.

[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/_index|evidence/]]: Check the transpose of the two walk kernels at adjacent
and separated sites. Compare forward absorption against
a common reflected cut for every short sequence of moves.

***

**Two centered counts and two occupation sums recover
the independent drivers of the outer paths.** This needs
both integrals to be nonzero. Tests at powers of three
recover the independent middle motion at fixed times.

## Statement

Take the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on
$\mathbb Z_2$. Let $J_n$ count odd departures before
date $n$. Use the singular measure $\mu$ of
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796]]
with the normalization in
[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|L15797]].
Write $p_h(u)$ for the indicator that row $hu$ belongs
to the upper class. Rows agree upon simultaneous equality
of site and adjusted count. For $g(u)=3^a u+I$ the
adjusted count is $a+J_n(gu)$, with $a\in\mathbb Z$ and
$I\in\mathbb Z[1/3]$. The distance $d(e,g)$ from the
identity is the limiting fair mean absolute difference
of adjusted counts.

Fix $g\ne e$. Take $u$ of law $\mu$ restricted to
$A=\{p_e=0,p_g=1\}$ and divided by its mass
$m_A=(d(e,g)+a)/2>0$. Write $x_0=u$, $x_1=gu$,
$E_i=\{p_e=i\}$, $Sv=3v$ and
$$
 b(v)=\sum_{j\in\mathbb Z}(p_{S^j}(v)-\mathbf1_{j\ge0}).
$$
With $n=\lfloor Nt\rfloor$ and $f_i\in L^1(E_i,\mu)$ put
$$
\begin{aligned}
 Y_N&=(J_n(u)-n/2)/\sqrt N,&
 Z_N&=(a+J_n(gu)-n/2)/\sqrt N,\\
 U_N&=-b(T^n u)/\sqrt N,&
 V_N&=b(T^n(gu))/\sqrt N,\\
 A_N^i&=N^{-1/2}\sum_{0\le j<n} f_i(T^j x_i).
\end{aligned}
$$

Take independent Brownian motions $B_-,X,B_+$ from zero,
each of variance rate $1/4$. Write $\mu(f)=\int f\,d\mu$.
Put
$$
\begin{aligned}
 R_-(t)&=\sup_{s\le t}(B_-(s)-X(s)),&Y&=B_- - R_-,\\
 R_+(t)&=\sup_{s\le t}(X(s)-B_+(s)),&Z&=B_+ + R_+ .
\end{aligned}
$$
As $N\to\infty$ we have joint weak convergence
$$
\begin{aligned}
 (Y_N,Z_N,A_N^0,A_N^1)&\Longrightarrow
 (Y,Z,4\mu(f_0)R_-,4\mu(f_1)R_+),\\
 (U_N,V_N)&\Longrightarrow (X-Y,Z-X).
\end{aligned}                                                    \tag{1}
$$
Use the uniform topology on compact time intervals after
linear interpolation on the first line. On the second
use any finite list of positive times. Given the outer
paths on $[s,t]$, $0<s<t$, draw $X(t)$ uniformly on
$[Y(t),Z(t)]$. Going backwards, reflect a fresh Brownian
motion of variance rate $1/4$ from that position between
the given paths.

In particular $Y_N+U_N$ and $Z_N-V_N$ give the same
middle motion in the limit. If both integrals are nonzero,
$$
 \left(Y_N+\frac{A_N^0}{4\mu(f_0)},
       Z_N-\frac{A_N^1}{4\mu(f_1)}\right)
 \Longrightarrow (B_-,B_+).
$$

## Scope

The fair conditional law in
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
retains the signs and lifetimes of surviving differences.
Here the oriented measure weights a fair prefix by its
remaining split mass. We retain the two centered count
positions, their occupation sums and one
common cut for all tests. No path tightness is asserted
for the two power readings. This singular law gives no
pointwise assertion for positive integers.

## Standing

Recorded by Plasma AI at tier 0. The working argument
*The gap between two Collatz paths contains a third
Brownian path* supplied the result. *Audit of the
interlacing law and finite simultaneous returns* checks
the entrance law, intercept deletion, simultaneous tests,
Brownian reversal and occupation factor under the stated
inputs. Its model and independence are undocumented here.
The GPT-6 card author derived the proof below, including
a lattice proof of reversal and a direct calculation of
the regulator factors. The source reading does not cover
these replacements. No tier review is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed oriented entrance, reversal
and occupation at a common cut from the working proofs at the
stated inputs.

**Dependency roles.** L15796 gives the measure, binary
normalization and oriented section. L15797 gives fair
signed survival, the translation estimate, transferred
densities and occupation limit. The proposition
[Coalescing rows](../../../../../paper/parts/p02_two_starts/several_tracks.tex)
is used for a single uniform word with every coefficient
one. These results are inputs. The proof derives their
applications to moving rows and a shared terminal cut.
The limiting reflection law is the two-level case in
[Warren, Propositions 2 and 3 and (10)](https://arxiv.org/abs/math/0509720)
at one quarter speed. The proof establishes the required
duality directly.

## How to verify

In the
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof|proof]]
check the change of measure at both ends of the interval,
the lowest simultaneous test, and the diagonal entries
in the lattice transpose. The
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/_index|finite checks]]
enumerate transitions and test the cut law. Run from the
repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/main.py
~~~

## Roadmap

Can the readings at powers of three be controlled between
the observation dates? This would require a maximal
estimate on the errors of the translated step profiles.
