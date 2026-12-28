---
name: theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites
desc: |
  Keep one record of a decreasing iteration at
  a shifted initial allowance. The two counts by
  initial parity have a signed difference with a
  sharp change of sign. Its negative part on small
  odd terminals detects escape.
tags: []
sources: []
id: L15639
statement: |
  Use the positive shortcut T(2r)=r and T(2r+1)=3r+2.
  Let p be the final value of iterating P fixing odd
  inputs and sending even x to (3x+2^(v_2(x)))/4.
  For x through X, n_j(y) counts p(2^j x)=y and
  s_j(y) sums (-1)^x there. Use binary logs, d=2-log 3,
  B=log X, N=floor(2B/d), u=(j+1)/sqrt N, v=k/sqrt N
  and standard normal density phi. In a fixed escaping
  meeting component C with reference o, or the component
  of one with o=1, put y_k=p(2^k o). Multiply 3r/(3r+1)
  over odd departures forever or up to first visiting one
  to obtain q(x). Write mu_C for the limiting distribution
  of q(x) on C normalized by X. Put Psi(s)=d ln(2)/(1-2^(-d))
  times the integral of 2^(-((s-log(o q/q(o))) mod d))
  against mu_C(q), using remainder in [0,d).
  Set W=(phi(v-u)-phi(v+u))/u with continuous extension,
  S=(v-u)phi(v-u)+(v+u)phi(v+u). As X tends to infinity,
  N n_j(y_k)/((j+1)X)=W Psi(B+j-k)+o(1) and
  N s_j(y_k)/X=S Psi(B+j-k)+o(1) uniformly over integers
  j>=0 with bounded u and k with v in each compact
  subinterval of (0,infinity). For j/sqrt(N) tending
  to finite a>=0 and sqrt(N)=o(log Y), log Y=o(B),
  sqrt(N)/X times the sum of max(-s_j(y),0) on odd y<=Y
  tends to d_E times the integral of max(-S(a,v),0)
  over positive v, where d_E is the density of starts
  with no repetition. The integral is positive exactly
  for a>1. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13778, L13856, L14316]
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/_proof|_proof]]: Stop before the input interval becomes small,
keeping first sign and allowance. Reflect the
prefix, then integrate the overshoot against the
product law. Control omitted signed masses by a
second prefix comparison.

[[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence/_index|evidence/]]: Enumerate reflected bridges with the first
sign and compare decreasing iteration to first
crossings and terminal powers.

***

**At a single record site, the input parity bias
changes sign when the allowance crosses a threshold
on the scale of the square root of the critical time.**

## Statement

All logs except $\ln$ are binary. Use $T(2r)=r$,
$T(2r+1)=3r+2$, $J_t$ the number of odd departures
in $t$ steps, $D_t=2J_t-t$, $M_t=\max_{i\le t}D_i$.
Let $P$ fix odd inputs and send even $x$ to
$(3x+2^{v_2(x)})/4$. Use $p$ for its terminal value and $A_j(x)=p(2^j x)$. At each terminal $y$
let
$$
 n_j(y)=\#\{x\in[1,X]\cap\mathbb Z:A_j(x)=y\},\qquad
 s_j(y)=\sum_{1\le x\le X,\ A_j(x)=y}(-1)^x .
$$
Set $\theta=\log 3$, $\gamma=1-\theta/2$, $d=2\gamma$,
$B=\log X$, $N=\lfloor B/\gamma\rfloor$,
$u=(j+1)/\sqrt N$, $v=k/\sqrt N$ and use $\varphi,\Phi$
for the standard normal density and cumulative law. Put
$$
 \begin{split}
  W(u,v)&=\frac{\varphi(v-u)-\varphi(v+u)}u,\\
  S(u,v)&=(v-u)\varphi(v-u)+(v+u)\varphi(v+u).
 \end{split}
$$
At $u=0$ both are $2v\varphi(v)$. Group starts by meeting at possibly different dates.
For an escaping component $C$ fix any reference $o_C$ and put
$y_k=p(2^k o_C)$. These are the distinct odd sites
just before successive strict records. For the component
of one take $o_C=1$ and $y_k=2^k$. Use the product $q(x)$
up to the first visit to one on that component and
the infinite product on escape. Write $Q(x)=x/q(x)$, where $q(x)$ multiplies $3r/(3r+1)$
over the odd departures $r$ specified above. Let
$\mu_C$ be the weak limit of $X^{-1}\sum_{x\le X,\,x\in C}\delta_{q(x)}$
of mass the natural density $d_C$. Use
$$
 \Psi_C(s)=\frac{d\ln 2}{1-2^{-d}}
       \int 2^{-\{s-\log(Q(o_C)q)\}_d}\,d\mu_C(q),
       \qquad \{a\}_d=a-d\lfloor a/d\rfloor .
$$
It is continuous by atomlessness, periodic of mean $d_C$,
and bounded above and below by positive absolute
multiples of $d_C$.

Take $X\to\infty$, with nonnegative integer $j$ and positive integer $k$.

For every fixed such component, uniformly for
$0\le j\le K\sqrt N$ with fixed $K$ and $v$ in a
fixed compact subinterval of $(0,\infty)$,
$$
 \boxed{\begin{aligned}
  \frac{N}{(j+1)X}n_j(y_k)
       &= W(u,v)\Psi_C(B+j-k)+o(1),\\
  \frac{N}{X}s_j(y_k)
       &= S(u,v)\Psi_C(B+j-k)+o(1).
 \end{aligned}}                                               \tag{1}
$$
In particular for $u$ also bounded away from zero,
$$
          \sqrt N\frac{s_j(y_k)}{n_j(y_k)}
                   =v\coth(uv)-u+o(1).                        \tag{2}
$$
For $0\le u\le1$ the signed limiting coefficient
is strictly positive at every $v>0$, since $s\coth s>1$
for $s>0$. For fixed $u>1$ the sign is negative below
the unique positive root of $v\coth(uv)=u$, positive
above it. Indeed $v\coth(uv)$ increases strictly from
$1/u$ to infinity.

Let $E$ be the union of escaping components and $d_E$
its density. For $j/\sqrt N\to a\ge0$ and any
$\log Y=o(B)$ with $(\log Y)/\sqrt N\to\infty$,
$$
 \boxed{\displaystyle
       \frac{\sqrt N}X\sum_{y\le Y,\ y\text{ odd}}
                    (-s_j(y))_+
          \longrightarrow d_E\int_0^\infty(-S(a,v))_+\,dv.} \tag{3}
$$
For $a>1$ the integral is positive, for $a\le1$ it
is zero. This sharp threshold concerns a finite signed
sum, without testing any orbit label or cycle status.

## What it says

A more local consequence is the following. Let $l$
run through positive integers, $X_l=2^{\gamma l^2}$,
$j=2l$, and form the table $s_j$ through $X_l$. If
there is escape, there is an $\eta>0$ such that for
**every** sufficiently large $l$,
$$
 \boxed{\#\{1\le y\le 2^l:\ y\text{ odd},\quad
              s_{2l}(y)\le-\eta X_l/l^2\}\ge\eta l.}         \tag{4}
$$
Indeed use any one escaping component, and the record
indices $l/2\le k\le3l/4$. They give distinct sites
$y_k\le2^k o_C\le2^l$. For $u\to2$ the signed
coefficient on this whole range is bounded away
from zero on the negative side. Equation (1)
supplies a uniform $\eta$. Conversely (4) on any
unbounded sequence with fixed $\eta>0$ forces escape
by (3) at $Y=2^{N^{2/3}}$. Thus either a one-sided
bound $\min_{y\le2^l,\ y\text{ odd}}s_{2l}(y)\ge-o(X_l/l^2)$,
or such a bound outside $o(l)$ odd labels, along a
subsequence would exclude escape.

## What it does not give

For $a>1$ the limit in (3) determines the escape density.
Its value is unknown and the test does not force zero. Formula (1) fixes the component before taking
the limit. There is no uniform estimate for a single
moving site of a hypothetical family of cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
uses a mean terminal valuation.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]] gives
the limiting distribution of the orbit product.
[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|L15527]] uses
positive weights at a balanced count.
The present law keeps the individual terminal and an
allowance up to order $\sqrt N$ and gives the signed
as well as the positive count. The phase factor
cancels in their ratio.

**Search.** The ledger, related theory and research
on critical counts and the delayed parity library pages
were checked for decreasing map, terminal valuation,
initial parity, records, odd excess and component
product. This comparison concerns the corpus.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived
the stopped bridge proof of the shifted laws and the
negative-part test. A separate working argument on the
unsigned zero-allowance law suggested a check of the
phase factor. The proof here derives it directly.
A separate Codex (GPT-6) reader, independent of the
writer and card author, read the working argument and
checked the statement, proof and use of upstream inputs.
This second reading confers no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
supplies tilted head tightness and component densities.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
gives the trit comparison with running maximum in its
first assertion.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
supplies the positive product on escaping trajectories
and the weak component law with no atoms. These inputs
are used at tier 0. The author checked their statements
and use and takes the estimates as inputs.

## How to verify

In the [proof](_proof.md) check the moving target
in the trit comparison, the two terms with the same
sign in the reflected numerator, and the phase lift
when the residual interval has an endpoint. The final
first-norm estimate controls the omitted labels after
scaling the signed counts.
The [[theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence/_index|finite check]]
tests the represented terminal, reflected counts and
signed conditional bound.

## Roadmap

A lower bound excluding the pattern (4) on some
unbounded sequence would rule out escape. This leaves
the question of additional cycles separate.
