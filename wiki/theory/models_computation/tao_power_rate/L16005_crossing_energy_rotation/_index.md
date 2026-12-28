---
name: theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation
desc: |
  Contract shortcut arrows and give each even bridge from
  x to 3x+c weight 1/x. Separating two qualifying components
  costs a diverging energy for real voltages and powers
  below five, even with the specified sparse edits.
tags: []
sources: []
id: L16005
statement: |
  On positive integers use F(2x)=x and F(x)=(3x+c)/2 on odds,
  c in {-1,1,5,7,17}, allowing finitely many positive integer
  odd-row replacements preserving membership and nonmembership
  in S={x:gcd(x,|c|)=1}. For c=1 allow also bounded changes
  of the odd numerator on a subset of finitely many chains
  z_(i+1)=(3z_i+O(1))/2 >= 4z_i/3 of positive integers,
  still with positive integral outputs. Components use forward
  meetings at possibly unequal times. For fixed real p>=1 put
  D(x)=f(3x+c)-f(x), E_p(f,N)=sum over even x<=N of |D(x)|^p/x.
  A qualifying component contains some x in S prime to three.
  (a) For bounded real f with f(2x)=f(x) and f(Fx)-f(x)=O(1/x)
  off the changed rows, the natural mean and the signed limit
  L=lim sum over even x<=N of D(x)/x exist. E_p=O(sqrt(log N)).
  For a 0,1 component label the two masses of even x<=N with
  D(x)=+1 or -1, weighted by 1/x, are (E_p +/- L)/2 + o(1).
  If both labels occur on qualifying components then eventually
  E_p >= sqrt(M) exp(-10^6 sqrt(ln M)), M defined below,
  hence E_p >= (log log N)^(1/2-o(1)).
  (b) For 1<=p<5 the minimum energy with voltages zero and
  one on two fixed vertices in distinct qualifying components,
  equal along all F edges and otherwise free, has the same
  lower and upper bounds. Also for both edges and bridges
  restricted to endpoints in [1,N]. At p=2 the resistance
  tends to zero. These bounds also hold working on S alone.
  For the same range of p take f on [1,N], |f|<=1, satisfying
  (a)'s relations on internal rows with uniform error constant.
  For some integer j in [J,2J], J=floor(log_2(N)/10), the
  conditional variance on S in [2^j,2^(j+1)), with weights
  1/x normalized to sum to one, is at most
  o(1)+exp(30000 sqrt(ln M)) (E/sqrt M)^min(1,2/p),
  where E uses internal bridges and M=floor(log_2(J)/2^10000).
  (c) Let u be bounded and real with u(2x)=u(x) at every
  positive integer x and 2F(x)u(F(x))=3x u(x) at every odd
  positive integer x. Let d_p be the natural mean of
  |u|^p. Then sum_(x<=N) x^(p-1)|u(Fx)-u(x)|^p equals
  |c|^p d_p ln(N)/(2*3^p) plus a constant and o(1). Such u
  vanish on cyclic components. Each escaping component admits
  such a solution supported there, bounded away from zero there.
  A nonzero value on a component containing a vertex prime to
  three implies d_p>0. For c=1 with 1 periodic and
  d_p>0 the two energy bounds apply to E_p(u,N) for 1<=p<5.
  [map: positive shortcut and specified odd edits]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-27T06:35:53Z
updated: 2026-12-27T06:52:18Z
---

# theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/_proof|_proof]]: Bound the overlap of failed mergers under rotations.
Stop each dyadic resolution near its own scale and charge
the variance to the energy of even crossings.

[[theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence/_index|evidence/]]: Check the rotation polynomial, finite crossing sums, merger
masks and exact conductances on fourteen internal graphs.

***

**Two fixed components can force a growing cost even when
every other component can choose its own real voltage.**
The lower estimate also applies when only the dynamical
connections inside a growing box are known.

## Statement

Use the positive shortcut $T_c(2n)=n$, $T_c(x)=(3x+c)/2$
for odd $x$, with $c\in\{-1,1,5,7,17\}$. Write $d=|c|$,
$\mathcal S=\{x\ge1:(x,d)=1\}$. The actual map $F$ can
replace finitely many odd rows by positive integral outputs
with $x\in\mathcal S$ iff $Fx\in\mathcal S$. For $c=1$
also allow bounded changes of the odd numerator on any subset
of a finite union of sequences of positive integers with
$$
 z_{i+1}=(3z_i+b_i)/2,\qquad |b_i|\le C,\qquad
 z_{i+1}\ge4z_i/3 .
$$
Outputs must still be positive integers. Write $Z$ for all
changed departures. The native map is $T_1$ without edits. A component consists of starts whose
forward paths under $F$ meet, allowing different meeting dates.
Call it qualifying if some member belongs to $\mathcal S$ and
is prime to three. Every native component qualifies since
an odd departure eventually occurs and gives such an output.

Keep the base bridges, joining even $x$ to $3x+c$. For real
$f$ and fixed $1\le p<\infty$ put
$$
 D(x)=f(3x+c)-f(x),\qquad
 E_p(f,N)=\sum_{2\mid x,\ 1\le x\le N}|D(x)|^p/x .
$$
Use binary $\log$ and natural $\ln$. The bounds on an energy
$E$ below mean that eventually
$$
 \mathcal L(N)\le E\ll\sqrt{\log N},                         \tag{1}
$$
where
$$
 \begin{aligned}
 C_0&=2^{10000},\quad J=\lfloor(\log N)/10\rfloor,\quad
 M_0=\lfloor(\log J)/C_0\rfloor,\\
 \mathcal L(N)&=\sqrt{M_0}\exp(-10^6\sqrt{\ln M_0}).
 \end{aligned}                                                \tag{2}
$$
Thus each fixed exponent below $1/2$ on $\log\log N$
works eventually. The threshold may depend on the map,
the separation, the function and $p$.

**(a) Crossings.** A bounded real function is admissible
if $f(2x)=f(x)$ and $|f(Fx)-f(x)|\le K/x$ off $Z$ for
some fixed $K$. It has a natural mean, the even signed sum
of $D(x)/x$ has a finite limit $L$, and the upper estimate
of (1) holds for $E_p(f,N)$. For a binary label constant
on each component, the mass of even $x\le N$ of sign
$D(x)=\pm1$, weighted by $1/x$, is
$(E_p(f,N)\pm L)/2+o(1)$. If both values occur on qualifying
components, both bounds (1) hold. This includes the indicator
of missing 1 for the native law if some start misses 1.

**(b) Capacity.** Prescribe values zero and one at fixed
vertices in distinct qualifying components. Require equality
on dynamical edges $x,Fx$. Minimize the bridge energy over
all other real values. Use either the full graph with
departures through $N$ for the bridges, or $[1,N]$ keeping
only dynamical edges and bridges with both endpoints inside.
For $1\le p<5$ both minima satisfy (1). This also holds on
$\mathcal S$ alone. At $p=2$ the effective resistance after
contracting dynamical edges tends to zero. For the same range
of $p$ let $|f|\le1$ satisfy the admissibility conditions on
internal rows, with $K$ uniform in $N$. Let $E$ be its
internal energy. For some integer $j\in[J,2J]$ the variance
of $f$ on $\mathcal S\cap[2^j,2^{j+1})$, with weights $1/x$
normalized to sum to one, is at most
$$
 o(1)+\exp(30000\sqrt{\ln M_0})
 \left(E/\sqrt{M_0}\right)^{\min(1,2/p)}.
$$
The error is uniform for these functions at fixed $p,K,F$.

**(c) Displacements.** A bounded real normalized displacement
satisfies $u_{2x}=u_x$ at every positive integer $x$ and
$2Fx\,u_{Fx}=3x\,u_x$ on all odd departures including edits.
It vanishes on cyclic components.
On each escaping component a bounded solution supported there
exists with absolute value bounded below there. With $d_p$
the natural mean of $|u|^p$,
$$
 \sum_{x\le N} x^{p-1}|u_{Fx}-u_x|^p
 =\frac{|c|^p d_p}{2\cdot3^p}\ln N+K_p+o(1)
$$
for the constant in (20) of the [proof](_proof.md).
A nonzero value in a component containing a vertex prime
to three implies $d_p>0$. For $c=1$ with 1 periodic and
$d_p>0$, (1) holds for $E_p(u,N)$ when $1\le p<5$.
No uniform lower bound on nonzero amplitudes is required.

## What it says

The edges used to measure voltage differences start at even
integers. The original dynamics constrain the voltage without
charging for those constraints. A prescribed binary cut gives
only an upper estimate on the least energy. The proof of the
lower estimate averages over rotations of each octave and
bounds the overlap of failed mergers at different angles.

## What it does not give

Two components separated only by divisibility can have no
bridges between their two residue types. Even with qualifying
pins these estimates do not give matching orders. The control
examples in Section 2 of the proof allow both additional cycles
and escape. Neither behavior is established for the native map.

## What was on file and what is new

[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_index|L15209]]
classifies finite reciprocal losses between $n$ and $2n\pm c$
for unedited invariant cuts.
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
gives invariant densities for signed offsets without edits.
For a fixed native binary invariant the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pair estimate in L15549, Section 1]]
on $x,3x+1$ already gives a sharper directional count on
octaves. Here the rotation argument gives a quantitative
variance estimate for real functions, allows the specified
odd changes, and treats free voltages in finite boxes.
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]]
uses conductances on the dynamical arrows to reach a high
boundary within a component. Here bridges carry the current
between contracted components.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra for the statement and proof.
Two separate readers using GPT-6.3 Astra examined the source
arguments independently of the writers and the card author.
One checked Sections 3 through 8, including pin density,
the rotation estimate and the stopped comparison. The other
checked the hypotheses and examples, the rotation estimate,
the variance argument, capacity and the displacement formula.
These readings cover the source arguments only.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the probability of failure to merge with equal counts.
Section 5 applies it after multiplying residues by the odd
offset. The density, rotation and energy arguments are given
in the proof.

## How to verify

Read the [proof](_proof.md), especially the pin density
argument in Section 4 and the change of resolution in
Sections 7 to 9. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence/main.py
```

The [evidence page](evidence/_index.md) states the finite
ranges and the limitations of the examples.

## Roadmap

No mathematical obligation remains for this statement.
The native cycle question
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
and escape question
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
both remain open.
