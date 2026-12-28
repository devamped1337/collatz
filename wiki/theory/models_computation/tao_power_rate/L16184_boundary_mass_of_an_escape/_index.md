---
name: theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape
desc: |
  A series of inverse multipliers gives a binary test for an
  integer start and the squared norm of a boundary state on
  escape. On escape a positive spectral gap forces logarithmically
  many recurring mass bins. These tests do not exclude escape.
tags: []
sources: []
id: L16184
statement: |
  Use the positive integer shortcut T(x)=x/2 on evens and
  (3x+1)/2 on odds. For any infinite bit string b_i, i>=0,
  set m_i=(3^(b_i))/2, J(i,t)=sum_(0<=j<t) b_(i+j),
  h(i,t)=2^t/3^(J(i,t)), H_i=sum_(t>=0) h(i,t), possibly infinite.
  Write Hhat_i for the stable sum modulo every power of two.
  (a) The string gives the departure parities from a positive
  integer x iff Hhat_0=-4x-1. For these strings, H_0 is finite
  iff x_i=T^i x tends to infinity. On escape H_i/x_i tends
  to zero and ln(1+(H_i+1)/(4x_i)) equals the sum over j>=i
  with x_j odd of ln(1+1/(3x_j)). On bounded orbits every H_i
  is infinite.
  (b) For any string with finite H_0 let M=sup_i H_i. On l2 of
  nonnegative indices let (A_i f)_t=f_t-sqrt(m_(i+t)) f_(t+1).
  Its kernel is spanned by (sqrt(h(i,t)))_t with normalized
  endpoint mass mu_i=1/H_i. A gap norm(A_0 f)^2>=g norm(f)^2
  for all f orthogonal to the kernel and some g>0 exists iff
  M is finite. Then g=(1-sqrt(1-1/M))^2/M works.
  (c) On an escape, k(e) counts bins [je,(j+1)e), j>=0 integral,
  visited infinitely often by mu_i, e>0. For M finite,
  2 M^2 e 54^(2k(e))>=1. For M infinite but liminf H_i finite,
  k(e)>=c ln(1/e) for all sufficiently small e with some c>0.
  Otherwise H_i tends to infinity, mu_i tends to zero,
  liminf ln(x_n)/n=0 and liminf J(0,n)/n=ln 2/ln 3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16182]
created: 2026-12-27T10:47:17Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/_proof|_proof]]: Telescope the delay equation at a cut, read the same sum modulo
powers of two, and test the spectral gap with normalized tails.
Recurring transitions constrain the boundary masses.

[[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/_index|evidence/]]: Test the binary and real prefix identities, periodic readings,
a fixed odd trap and congruence-preserving changes.

***

**On an escaping positive integer orbit the normalized
mass at the endpoint of the half-line cannot converge to a
positive number.**

## Statement

Let $T(x)=x/2$ for even positive integers and $(3x+1)/2$ for
odd ones. For an infinite bit string $(b_i)_{i\ge0}$ set
$$
 m_i=3^{b_i}/2,\quad J(i,t)=\sum_{0\le j<t}b_{i+j},\quad
 h_{i,t}=\frac{2^t}{3^{J(i,t)}},\quad H_i=\sum_{t\ge0}h_{i,t}.
$$
Allow $H_i=\infty$. Write $\widehat H_i$ for the compatible
residues of the same sum modulo every power of two. Modulo
$2^k$ only $t<k$ contributes.

**(a) Integer starts.** For a positive integer $x$, the bits are
the departure parities of $x_i=T^i x$ exactly when
$\widehat H_0=-4x-1$. On such a string $H_0<\infty$ exactly
when $x_i\to\infty$. In that case $H_i/x_i\to0$ and
$$
 \ln\left(1+\frac{H_i+1}{4x_i}\right)
 =\sum_{\substack{j\ge i\\ x_j\text{ odd}}}
 \ln\left(1+\frac1{3x_j}\right).
$$
On a bounded orbit all $H_i$ are infinite.

**(b) Gap.** For any string with $H_0<\infty$, put
$M=\sup_i H_i$. On square-summable sequences indexed from
zero let $(A_i f)_t=f_t-\sqrt{m_{i+t}}f_{t+1}$.
The kernel is spanned by $(\sqrt{h_{i,t}})_{t\ge0}$, whose
squared norm is $H_i$. Its normalized mass at $t=0$ is
$\mu_i=1/H_i$. A constant $g>0$ satisfying
$$
 \|A_0 f\|_2^2\ge g\|f\|_2^2\qquad(f\perp\ker A_0)
$$
exists exactly when $M<\infty$. In this case one may take
$g=(1-\sqrt{1-1/M})^2/M$.

**(c) Recurrence.** On an escape from a positive integer, for
$\epsilon>0$ let $k(\epsilon)$ count the half-open bins
$[j\epsilon,(j+1)\epsilon)$, integers $j\ge0$, containing
$\mu_i$ for infinitely many $i$.

* If $M<\infty$, then $2M^2\epsilon\,54^{2k(\epsilon)}\ge1$.
* If $M=\infty$ and $\liminf H_i<\infty$, then
  $k(\epsilon)\ge c\ln(1/\epsilon)$ for some $c>0$ and all
  sufficiently small $\epsilon$.
* Otherwise $H_i\to\infty$, $\mu_i\to0$,
  $\liminf_{n\to\infty}(\ln x_n)/n=0$, and
  $\liminf_{n\to\infty}J(0,n)/n=\ln2/\ln3$.

## What it says

In the bounded $M$ case the observed transitions between bins
give short closed walks. Their periodic repetitions cannot all
read the same bits. The binary residues separate the resulting
rational values, while the error from joining the observed
transitions is controlled by the bin width.

## What it does not give

The all-odd string has squared norm three at every cut, a gap,
and one recurring bin. Its binary sum is three, which would
require $x=-1$. A gap alone cannot test a positive start.
The last alternative gives no upper speed bound.

## What was on file and what is new

The [[theory/g2_divergence/L14449_parity_prediction_and_moment_balance/_proof|tail identity in the proof of L14449]]
in equation (4) gives $H_i=4R_i-1$ in its notation and relates bounded $R_i$
to uniform expansion on escape. Here the operator gap has
an explicit lower bound, and the binary reading controls the
number of recurring endpoint masses at each resolution.

## Standing

Proved, tier 0. The source is a working argument on the boundary
state of an open acoustic chain. The card author derived the
real and binary recursions, both gap implications, the periodic
separation estimate, and the two unbounded cases. A GPT-6.3
Astra reader examined the source independently of its writer
and the card author. The card author read the edited path
examples without replaying their finite enumeration. This is
a source reading only.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_index|L16182]]
gives the affine delay law and finite cost on a ray, including
the treatment of a start divisible by three. L14449 is a
comparison only.

## How to verify

Check the initial term in the [telescoping proof](_proof.md),
the extra bit needed before division by two, and the error at
each join of a closed walk. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/main.py
~~~

The [finite checks](evidence/_index.md) compare truncated sums,
periodic readings, and altered odd successors. They do not
instantiate an infinite positive integer escape.

## Roadmap

To deduce [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
one still needs to exclude simultaneous real summability and
the binary reading of a positive integer.
