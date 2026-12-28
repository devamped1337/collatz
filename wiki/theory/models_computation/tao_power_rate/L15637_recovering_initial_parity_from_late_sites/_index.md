---
name: theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites
desc: |
  Predict the first parity bit from a later site with
  or without the total odd count. The late site alone
  retains a fraction of the quadratic bias equal to the
  escape density. Its value remains open.
tags: []
sources: []
id: L15637
statement: |
  Use positive T(2r)=r and T(2r+1)=3r+2. Take x uniform
  through X, B=log_2 X, theta=log_2 3, gamma=1-theta/2,
  N=floor(B/gamma), c=theta/(2 gamma), D_t twice the
  odd count in t steps minus t, Y_t=T^t x, Z_t=(D_t,Y_t),
  e=(-1)^x. Let R_t and S_t be sqrt(N) times the
  conditional means of e given Y_t and Z_t respectively.
  Let E mean no state repeats, d_E its natural density,
  t0=N-ceil(N^(3/4)), G_X=-D_t0/sqrt(N). As X tends
  to infinity G_X tends to a standard normal independent
  of the meeting component, with all absolute moments.
  For each fixed 1<=q<infinity, sup over integers t>=t0
  of abs(S_t-G_X) and sup over t>=N+a_X sqrt(N) of
  abs(R_t-1_E G_X) tend to zero in L^q for any a_X
  tending to infinity. For t=N+floor(a sqrt(N)) with
  fixed real a, R_t agrees up to o(1) in L^q with G_X
  replaced on E complement and G_X>-a/c by phi(a/c)/Phi(a/c)
  using standard normal density and CDF. At every sequence
  of late dates (t-N)/sqrt(N) tending to infinity,
  E R_t^2 tends to d_E, E abs(R_t) to sqrt(2/pi) d_E,
  and N times the mutual information in bits between e
  and Y_t tends to d_E/(2 ln 2). With Z_t and S_t these
  limits hold with d_E replaced by one at every t>=t0.
  At t=N, E R_t^2 tends to 1/2+1/pi+(1/2-1/pi)d_E.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L15091]
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/_proof|_proof]]: Split off a long fair prefix. The excess and
arrival clocks recover its scaled fluctuation.
Use reverse martingales and describe the truncation
on reaching a cycle.

[[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence/_index|evidence/]]: Check posterior averages under both observation
maps, the final clocks and a finite fair prefix
with a continuation depending on the count.

***

**The late site gives an exact limit for $N$ times the
information it retains about the initial parity.**

## Statement

Use $T(2r)=r$, $T(2r+1)=3r+2$ on positive integers. Take
$x$ uniform through $X$, $B=\log_2 X$, $\theta=\log_2 3$,
$\gamma=1-\theta/2$, $c=\theta/(2\gamma)$ and
$N=\lfloor B/\gamma\rfloor$. Rounding the number of
starts changes none of the limits. Let $J_t$ count odd
departures in $t$ steps. Write
$$
 Y_t=T^t x,\qquad D_t=2J_t-t,\qquad Z_t=(D_t,Y_t),
 \qquad e(x)=(-1)^x.
$$
For the two observations define the conditional biases
on scale $\sqrt N$ by
$$
       S_t=\sqrt N\,\mathbf E[e(x)\mid Z_t],
       \qquad R_t=\sqrt N\,\mathbf E[e(x)\mid Y_t].
$$
Thus $S_t$ on a given label is $\sqrt N$ times its
even-minus-odd count divided by its multiplicity. The
same convention applies to $R_t$ at a given site. All dates are integers.

Write $C$ for the meeting component of $x$ and $E$
for the union of escaping components. Write $d_E$
for its natural density. Let $G$ be standard normal,
independent of a component drawn with the natural
densities $d_C$. A meeting component groups starts whose
orbits meet at possibly different dates. Escape means
no site repeats. Take $X\to\infty$.

Set $t_0=N-\lceil N^{3/4}\rceil$ and
$G_X=-D_{t_0}/\sqrt N$. Then $(G_X,C)$ converges in
law to $(G,C)$ with convergence of every fixed
absolute moment of the real coordinate. For every
fixed $1\le q<\infty$,
$$
 \boxed{\mathbf E\sup_{t\ge t_0}|S_t-G_X|^q\to0.}             \tag{S1}
$$
For any sequence $a_X\to\infty$,
$$
 \boxed{\mathbf E\sup_{t\ge N+a_X\sqrt N}
                 |R_t-[x\in E]G_X|^q\to0.}                   \tag{S2}
$$
At a bounded displacement $t=N+\lfloor a\sqrt N\rfloor$
the site-only formula is
$$
 R_t=G_X+
    [x\notin E,\ G_X>-a/c]\!
          \left(\frac{\varphi(a/c)}{\Phi(a/c)}-G_X\right)
         +o_{L^q}(1),                                         \tag{S3}
$$
where $\varphi,\Phi$ are the standard normal density
and distribution function.

For instance take $t=2N$ and denote the counts of even
and odd starts at $Y_t=y$ by $u_y,v_y$. The two limits
$$
 \boxed{\frac N X\sum_{u_y+v_y>0}
              \frac{(u_y-v_y)^2}{u_y+v_y}\to d_E,\qquad
             N I(e(x);Y_t)\to\frac{d_E}{2\ln2}}             \tag{S4}
$$
use no observations of the odd count. Here $I$ is mutual
information in bits. Both limits are unchanged at any
late dates in (S2). At $t=N$ the corresponding first
limit is
$$
                  \frac12+\frac1\pi+
                        \left(\frac12-\frac1\pi\right)d_E.
                                                               \tag{S5}
$$
The first limit at every $t\ge t_0$ with labels $Z_t$
in place of $Y_t$ is one, even under full convergence.
Thus replacing the site by the site and count in (S4)
would erase the difference between the two cases.

The other two versions, at any late date as in (S2), are
$$
 \mathbf E|R_t|\to \sqrt{2/\pi}\,d_E,\qquad
 N I(e(x);Z_t)\to 1/(2\ln 2).
$$
In fact the second holds throughout $t\ge t_0$, as does
$\mathbf E|S_t|\to\sqrt{2/\pi}$.

## What it says

The information about one specified input bit admits both
a quadratic and a classification test. For example the
extra success probability over a fair guess given the
site is $\mathbf E|R_t|/(2\sqrt N)$. The limits in (S1)
and (S2) concern the largest error along a single sampled
orbit, evaluating each posterior under its full fixed-date law.

## What it does not give

There is no estimate here forcing $d_E=0$. The late site
test treats convergence to one and entry into any other
cycle alike. It gives no exclusion of another cycle.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry/_index|L15092]] and
[[theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_index|L15093]]
describe the sampled count given a site, joint information
and site entropy. [[theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/_index|L15461]]
compares information in several ordinary sites.
[[../library/freund_2026_delayed_parity/information|Freund's late entropy formula]]
concerns the site itself. His
[[../library/freund_2026_delayed_parity/one_bit|one-bit test]]
uses parity at the arrival date. Here the bit is at date
zero. Its posterior given a later site and the difference
made by keeping the count are determined in every fixed
finite moment.

**Search.** The ledger, theory and research pages on
critical counts and the delayed parity library results
were checked for initial parity, first bit, site entropy,
conditional information and mutual information. This
comparison is local to the corpus.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived
the argument including the conditional estimates and the
uniformity in future dates.
A separate Codex (GPT-6) reader, independent of the
writer and card author, read the working argument and
checked the statement, proof and use of upstream inputs.
This second reading confers no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the limiting component law and its tightness.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof §§1–2]]
supplies the local split and whole-path coupling, including
the error before the stop and exact agreement afterwards.
[[theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_index|L15091]] supplies
cycle phase uniformity by taking a sufficiently late date.
The author checked these interfaces at tier 0 and takes
the upstream estimates as inputs.

## How to verify

In the [proof](_proof.md) check the short continuation
after splitting, the two clocks determined by the limiting
partitions, and truncation before applying conditional
Jensen. At cycle entry condition on the phase before
restricting the normal variable.
The [[theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence/_index|finite check]]
compares posterior averages and the two eventual partitions.

## Roadmap

It would suffice for exclusion of escape to prove
$I(e(x);Y_{2N})=o(1/N)$ on an unbounded sequence.
The count-augmented analogue fails even under convergence.
