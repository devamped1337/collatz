---
name: theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape
desc: |
  On a fixed escaping component, power saving for half-integer
  ratios of completed heights is equivalent to a logarithmic
  bound on positive leads. Subexponential growth forces count
  exponent one at every large scale, even with density zero.
  No escaping component is exhibited.
tags: []
sources: []
id: L16060
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, binary logs,
  theta=log 3 and J_t the odd count before t. Suppose x_n=T^n a
  tends to infinity. In its meeting component C define
  l(y)=n-t and q(y)=J_n(a)-J_t(y) at any T^t y=x_n, t,n>=0.
  Then F(y)=lim_t 2^t T^t(y)/3^J_t(y) exists, y<F(y)<<y
  and F(y)/F(a)=3^q(y)/2^l(y). For y in C through X let D_s
  count l(y)>=s, A_s count l(y)=s, and B count F(y)/F(a)
  in Z+1/2, equivalently l(y)=1 and q(y)>=0.
  Put L=log X and let Psi(r) sum 1/z over z in C prime to three
  with l(z)>=r and i-theta J_i(z)<i/16 for every i>=1.
  Psi is finite and tends to zero at infinity. For some absolute
  c,b,delta>0, uniformly for integers s>=0 and X large,
  D_s/X>=c Psi(s+bL)-O(X^(-delta)). Restricting D_s,A_s to
  any set of classes modulo 2^p of fraction v, 0<=p<=cL integral,
  (D_s+sqrt(L) A_s)/X << v Psi(s+L/4)+X^(-delta).
  Thus D_0=o(X), B=o(X/sqrt(L)). Among x in [X,2X) where
  (T^r,J_r) differs at x and x+1, r=floor(L/8), the number
  with either start in C of lead >=0 is o(X/sqrt(L)).
  The following are equivalent for fixed a. Positive leads are
  O_a(log(2y)) on C. D_0 has a power saving O_a(X^(1-e))
  for some e>0. B has such a saving. If liminf (log x_n)/n=0,
  limsup (log B)/L=1. If log x_n=o(n), equivalently J_n(a)/n
  tends to 1/theta, then B=X^(1-o(1)) and for every large
  integer q at least 3^(q-o(q)) starts of lead one with q(y)=q
  lie strictly below Z_q=3^q F(a)/2 with y/Z_q=1-o(1).
  They first enter the ray at time (1+o(1))q/(1/theta-1/2).
  If x_n=O_a(n^A) for fixed A>0, the latter count is
  >>_a 3^q/q^A and D_0 >>_a X/L^(A-1), allowing dependence
  on A and the growth bound. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14147, L15410]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_proof|_proof]]: Split a trajectory at a maximum of its tilted count.
Compare the strict arrival counts in odd residue classes
and sum the resulting binomial convolution. Select many
first entries by crossing successive half-integer levels.

[[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence/_index|evidence/]]: Count strict suffixes forward and backward, check
the residue test after removing a prefix, and compare
disjoint first entries on a segment starting at 27.

***

**Counting only starts one step ahead of a fixed escaping
start suffices to test a logarithmic bound on all positive
leads in its component.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$ and
write $J_t(y)$ for the number of odd departures from $y$
before date $t$. Logs are binary and $\theta=\log 3$.
Suppose $x_n=T^n a$ tends to infinity. Let $C$ consist
of all positive integers $y$ with $T^t y=x_n$ at some
nonnegative integers $t,n$. At any such meeting put
$$
              \ell(y)=n-t,\qquad q(y)=J_n(a)-J_t(y).
$$
The lead $\ell$ and count difference $q$ are well defined.
The completed height satisfies
$$
 F(y)=\lim_{t\to\infty}2^t3^{-J_t(y)}T^t y,\qquad
 y<F(y)\ll y,\qquad
 \frac{F(y)}{F(a)}=\frac{3^{q(y)}}{2^{\ell(y)}}.                \tag{1}
$$
For $y\in C$ with $y\le X$ count
$$
 \begin{aligned}
 D_s(X)&=\#\{y:\ell(y)\ge s\},&
 A_s(X)&=\#\{y:\ell(y)=s\},\\
 B(X)&=\#\{y:F(y)/F(a)\in\mathbb Z+1/2\}.
 \end{aligned}
$$
The last condition is precisely $\ell(y)=1$ and $q(y)\ge0$.

**Bounds in terms of a summable series.** Call $z\in C$
a head if $i-\theta J_i(z)<i/16$ for every integer $i\ge1$.
Put $L=\log X$ and
$$
 \Psi(r)=
      \sum_{\substack{z\ \text{a head},\ 3\nmid z\\ \ell(z)\ge r}}
                       \frac1z .
$$
Then $\Psi(r)$ is finite and tends to zero as $r\to\infty$.
There are absolute $c,b,\delta>0$ such that uniformly in
integers $s\ge0$ and all sufficiently large $X$,
$$
         D_s(X)/X\ge c\Psi(s+bL)-O(X^{-\delta}).              \tag{2}
$$
For $0\le p\le cL$ integral and any fraction $v$ of the
classes modulo $2^p$, restrict both counts to the chosen
classes, writing a superscript $*$ for this restriction.
Then uniformly
$$
    \frac{D_s^*(X)+\sqrt L\,A_s^*(X)}{X}
       \ll v\Psi(s+L/4)+X^{-\delta}.                           \tag{3}
$$
In particular $D_0(X)=o(X)$ and $B(X)=o(X/\sqrt L)$.
For $r=\lfloor L/8\rfloor$, among integers $X\le x<2X$
with different pairs $(T^r,J_r)$ at $x$ and $x+1$, only
$o(X/\sqrt L)$ have either start in $C$ with nonnegative
lead.

**Power saving.** The following are equivalent for fixed $a$.

* $\ell(y)\ll_a\log(2y)$ on the positive leads of $C$.
* $D_0(X)=O_a(X^{1-e})$ for some $e>0$.
* $B(X)=O_a(X^{1-e})$ for some $e>0$.

**Subexponential growth.** If $\liminf_n(\log x_n)/n=0$,
then $\limsup_{X\to\infty}(\log B(X))/L=1$.
Suppose further that $\log x_n=o(n)$, equivalently
$J_n(a)/n\to1/\theta$. Then $B(X)=X^{1-o(1)}$.
For every sufficiently large integer $q$ at least
$3^{q-o(q)}$ starts satisfy
$$
 \ell(y)=1,\qquad q(y)=q,\qquad
 y<Z_q=\frac{3^q F(a)}2,\qquad y/Z_q=1-o(1).                 \tag{4}
$$
They can be chosen with first entry into the ray
$\{x_i:i\ge0\}$ at time $(1+o(1))q/(1/\theta-1/2)$.
The errors are uniform over the chosen starts for each $q$.
If $x_n=O_a(n^A)$ for some fixed $A>0$, the count in (4)
is $\gg_a 3^q/q^A$ and $D_0(X)\gg_a X/L^{A-1}$, with
constants also allowed to depend on $A$ and the growth bound.

## What it says

A bound on one exact denominator in the ratio of completed
heights would control leads everywhere in the component.
The power saving excludes even a subsequence of subexponential
growth on the given ray. Density zero alone allows counting
exponent one.

## What it does not give

The argument assumes an escaping start. It neither establishes
the power saving nor gives a positive proportion in the short
interval below $Z_q$. The estimate for neighbors leaves
negative leads unrestricted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|L15489]]
counts one fixed odd level, allowing the shortcut duration
to vary. [[theory/models_computation/tao_power_rate/L15548_nonintegral_sites_of_a_dyadic_lift/_index|L15548]]
counts formal sites under a convergence hypothesis on
a reflected series. Here the sources are positive integers
ordered by size. The one-step condition fixes the difference
of shortcut times, and (4) also prescribes every large
odd count difference.

**The search behind "new".** The ledger, theory, research,
and library were searched for half-integer ratios, completed
heights, clock leads, fixed leads, odd levels, dyadic lifts,
and critical growth. This is a comparison with the records
found. No outside priority is claimed.

## Standing

Author-recorded at tier 0. A working text on one-step leads
provided the statements and a method using strict suffixes.
The GPT-6 card author read the text in full and derived the
proof here, including a different comparison of residue
classes for the upper bounds. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
gives the endpoint and count comparison in odd classes on
consecutive integers.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
supplies central arrivals with height exponent $1/16$,
uniform in the target prime to three.
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
is used only for the two fixed shifts on fair low bits in
the neighbor assertion. Its integer limit law is unnecessary.
All three estimates are taken at their stated scope at
tier 0, without rederiving them.

## How to verify

In the [[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/_proof|proof]]
check the discarded suffix tests, the uniform error after
summing the binary classes, and the disjoint first entries
in (4). The
[[theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence/_index|finite checks]]
compare forward and inverse counts and test the first entries
on a finite segment of distinct sites.

## Roadmap

The implications are complete. The counting estimates leave
the positive-lead bound itself undecided.
