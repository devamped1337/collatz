---
name: theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target
desc: |
  In a binary transfer program, refine an allowed target class
  by one bit and introduce a small uniform error. The change
  in the optimum separates a visit to one, entry into another
  cycle, and escape. Its required sign remains open.
tags: []
sources: []
id: L15753
statement: |
  On positive integers let T(2u)=u and T(2u+1)=3u+2.
  Fix a positive integer z prime to 3. Use binary logs.
  Let h be the first date at z including zero, infinite on
  a miss, and d the natural density visiting z. Take K>=2
  integral, X=2^K, r=5K and Pr uniform on X/4<x<=X.
  On residues mod 2^r use p=p(y) the least positive
  representative of (2y-1)/3 and
  Ag(y)=g(2y)/2+(3/2+1/(2p))g(p).
  For integer 1<=l<=r and e>=0 let V(l,e) maximize E b
  for g>=0, 0<=b<=1, b zero off the sample, and
  Ag(y)+b(y)<=g(y)+e+2z[y=z mod 2^l] everywhere.
  The results also hold with b binary throughout.
  Set theta=log 3, gamma=1-theta/2, s=theta/(2 gamma^(3/2)).
  On eventual entry of z into a cycle of odd fraction P
  let k=1-theta P, otherwise k=0.
  (a) Uniformly for K/10<=l<=r and real a>=sqrt K,
  V(l,2^(-a))=Pr(h<=r-min(l,(a-(log K)/2)/k))+O_z(K^(-1/2)),
  with the quotient infinite for k=0.
  (b) Use e_1=2^(-ceil(K/50)), e_2=2^(-ceil(sqrt K)),
  delta_1=2^(-K/55), delta_2=K 2^(-sqrt K).
  Success for j=1 means z reaches one, for j=2 it means
  z eventually cycles. V(r,e_j) tends to d on success and
  to zero otherwise. Uniformly for integer n with
  |n-K/gamma|<=M sqrt K for fixed M>0 set l=r-n and
  Delta=V(l,0)-V(l+1,e_j). On success Delta equals
  -d(1-Phi((n-K/gamma)/(s sqrt K)))+o(1) with Phi
  the standard normal distribution function. On failure
  Delta=Pr(h=n)+O_z(delta_j) and is comparable to K^(-1/2)
  with constants depending on z and M. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14131, L14158]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/_proof|_proof]]: Transport early sources to their target. Bound late
arrivals by lifting the first-visit tree to a root whose
parity sequence avoids the allowed class. For a cyclic
target redistribute the cost of each omitted binary class.

[[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/_index|evidence/]]: Certify descent through 65536. Check two-octave
subtraction, the lifted tree, transport, and the cost
of finer target classes using exact rational arithmetic.

***

**One extra bit of target precision together with a small
error budget gives a sign test at a single date.** If the
target fails the test of visiting one or entering a cycle,
the difference measures the fraction arriving on that date.

## Statement

On positive integers use $T(2u)=u$ and $T(2u+1)=3u+2$.
Fix $z\ge1$ prime to three. Let $h(x)$ be the first
$t\ge0$ with $T^t x=z$, infinite if there is none. Let
$d_z>0$ be the natural density of visitors to $z$.
Write $\log=\log_2$. For integers $K\ge2$ put
$$
 X=2^K,\quad r=5K,\quad I=(X/4,X]\cap\mathbb N,\quad
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 s=\theta/(2\gamma^{3/2}).
$$
Use $\Pr_K$ and $\mathbb E_K$ for the uniform law on $I$.

Work on $\mathbb Z/2^r\mathbb Z$. Take $p(y)$ to be the
least positive representative of $3^{-1}(2y-1)$. Define
$$
 Ag(y)=\tfrac12g(2y)+
 \left(\tfrac32+\frac1{2p(y)}\right)g(p(y)).
$$
For $1\le\ell\le r$ integral and $\epsilon\ge0$ let
$V_z(\ell,\epsilon)$ maximize $\mathbb E_K b$ over
nonnegative real functions $g,b$ on the ring with
$b\le1$, $b=0$ off $I$, and at every residue $y$
$$
 Ag(y)+b(y)\le g(y)+\epsilon+2z[y\equiv z\bmod 2^\ell].
 \tag{1}
$$
There is no cap on $g$. All assertions hold also when
every optimization restricts $b$ to values zero and one.

**(a) Time cutoff.** If $z$ eventually enters a cycle,
let $P$ be the fraction of sites on that cycle which are
odd and set $\kappa=1-\theta P>0$. Otherwise put
$\kappa=0$. As $K\to\infty$, uniformly for
$K/10\le\ell\le r$ and real $a\ge\sqrt K$,
$$
 \begin{aligned}
 L&=\min\left(\ell,\frac{a-\tfrac12\log K}{\kappa}\right),\\
 V_z(\ell,2^{-a})&=\Pr_K(h\le r-L)+O_z(K^{-1/2}).
 \end{aligned}                                                     \tag{2}
$$
Take the quotient as infinity at $\kappa=0$.

**(b) Signs.** Put
$$
 \epsilon_1=2^{-\lceil K/50\rceil},\quad
 \epsilon_2=2^{-\lceil\sqrt K\rceil},\quad
 \delta_1=2^{-K/55},\quad \delta_2=K2^{-\sqrt K}.
$$
Success for $j=1$ means that $z$ reaches one. Success for
$j=2$ means that $z$ eventually cycles. At full precision
$V_z(r,\epsilon_j)$ tends to $d_z$ on success and zero on
failure.

Fix $M>0$. Uniformly for integers $n$ with
$|n-K/\gamma|\le M\sqrt K$, put $\ell=r-n$ and
$u=(n-K/\gamma)/(s\sqrt K)$. With $\Phi$ the standard
normal distribution function,
$$
 \begin{aligned}
 \Delta_j(n)&=V_z(\ell,0)-V_z(\ell+1,\epsilon_j)\\
 &=\begin{cases}
 -d_z(1-\Phi(u))+o_{z,M}(1)&\text{on success},\\
 \Pr_K(h=n)+O_z(\delta_j)&\text{on failure}.
 \end{cases}
 \end{aligned}                                                     \tag{3}
$$
On failure $\Delta_j(n)\asymp_{z,M}K^{-1/2}$.

## What it says

At the integer nearest $K/\gamma$, success gives limit
$-d_z/2$ and failure gives a positive difference tending
to zero. Thus for each test, success is equivalent to a
nonpositive difference infinitely often. The subsequence
may depend on $z$. Both precision and tolerance change.
Holding the tolerance fixed would make the difference
nonnegative by inclusion of feasible sets.

For a cyclic target when the quotient determines $L$
and $r-L$ is central, replacing $r-L$ by $r-a/\kappa$
loses order $(\log K)/\sqrt K$ in probability. Indeed
there are order $\log K$ extra central dates, each of
mass comparable to $K^{-1/2}$ by the local estimate in
the proof.

## What it does not give

Neither test has the required sign established for all
targets. The argument gives no onset of the sign
uniform in $z$. No bound on the time to decide
the outcome follows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15443_finite_poisson_programs/_index|L15443]]
tests feasibility on ternary classes with a prescribed
start. [[theory/models_computation/tao_power_rate/L15494_cost_of_a_prescribed_start/_index|L15494]]
bounds the cost there by sums and peaks along paths.
[[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_index|L15555]]
uses an inequality on positive integers with biased
coefficients. Here the target is a binary class in a
finite program. Lifting a first-visit tree to a different
root bounds all late arrivals at once. This gives the
one-date difference and the logarithmic shift in (2).

**The search behind "new".** A search of the ledger,
research, theory, and library cards on 2026-12-26 for
target precision, one extra target bit, binary transfer
and source programs, finite Poisson tests and programs,
corrected odd coefficients, and first-visit atoms and
amplitudes found no such comparison. No external literature
search was made.

## Standing

Proved at tier 0, recorded by Plasma AI.
The working note *Changing one bit of the allowed target*
supplied the program, estimates, and argument. A second
reader, independent of its writer and of the card author,
examined the transport, the avoidance argument, the lifted
tree, the shell costs, and the conversion of the exact-date
law. Both used GPT-6.3 Astra. The reader supplied the
uniform success profile in *One extra target bit and the
first-visit law* and checked the visitor-density factor in
a further reading. The card author derived the comparisons
and timing bounds, using the image count also for the
one-orbit product estimate. The arrival laws are used as
stated without rederiving their proofs. Two further
GPT-6.3 Astra readers checked both signs and the timing
estimates in this proof. These readings give no formal
verification.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the positive density and modulated local law used
in both parts.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the cumulative probability for a singleton in (b).
Both are tier 0. The program comparisons above are contextual.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/_proof|proof]]
track the two directions of the representative inequality,
the precision at each tree depth, and the total cost per
omitted date. The [[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/_index|finite checks]]
include the small-site descent used in (b). Run from the
repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/main.py
~~~

## Roadmap

Can one prove the nonpositive sign infinitely often at
the nearest date for each fixed $z$ prime to three?
For $j=1$ this suffices for the full conjecture and for
$j=2$ it excludes escape. Every positive start reaches
a unit modulo three by initial halvings and one odd step.
