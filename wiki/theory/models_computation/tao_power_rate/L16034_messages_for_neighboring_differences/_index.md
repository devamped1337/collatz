---
name: theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences
desc: |
  A message predicting a difference of neighboring
  odd counts or marks needs the full leading site
  entropy on surviving prefixes. For a signed mark
  the best single bit reports the sign of the count
  gap. More generally there is a sharp curve for
  prescribed leading digits with sublinear advice.
tags: []
sources: []
id: L16034
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on nonnegative integers,
  J_t the odd count before t, logs in bits, a=(log 3)/2,
  gamma=1-a. For integer B let x=2^u m+v be uniform
  in [2^B,2^(B+1)), v the low u bits. Write j_i=J_u(v+i),
  t_i=T^u(v+i) for i=0,1. Let A mean the pairs (j_i,t_i)
  differ. An encoder sees v, a decoder sees m and a
  finite message M and predicts a real. Both know B,u,
  can use shared coins C independent of all inputs, and
  have no computation limit. Fix Boolean f invariant off
  a finite set with natural mean p in (0,1), V=p(1-p).
  (1) Take u=U or independent uniform U<=u<2U, integers
  U tending to infinity, U=o(B). For J_(2u)(x+1)-J_(2u)(x)
  with mean squared error o(sqrt U), or f(x+1)-f(x)
  or its absolute value with error o(1/sqrt B), the
  minimum first-order H(M|u,C) is a E[u 1_A]+o(sqrt U),
  of order sqrt U. The minimum first-order log alphabet
  size is a max(u)+o(U). Each is a lower bound attained
  to the stated order. The count case needs no mark.
  If f is the indicator of visiting one, the same costs
  at error o(1/sqrt B) hold for these further targets.
  Set N=floor(B/gamma), R(y)=3y+2^v_2(y), L_i(y)=
  floor(log R^i(y)), D_i=L_i(x+1)-L_i(x), V_i=D_(i+1)-D_i.
  Predict D_N/N, V_I or V_I V_(I+2), with independent
  uniform index floor(B/8)<=I<=N-3 given to the decoder
  only after the message.
  (2) For deterministic u tending to infinity condition
  on A. Take Y=f(x+1)-f(x), u=o(B), decoder data m.
  Alternatively take B>=5u, independent uniform integer
  h from 1 through 5u, F(y)=1{J_(5u)(y)>=h},
  Y=F(x+1)-F(x), decoder data (m,h), no f needed.
  Let c be the mean square of the conditional mean of Y
  given these data, M,C, divided by E Y^2 under this law.
  Without a message c tends to zero. A binary message
  gives limsup c<=sqrt(gamma)/2, attained by the sign
  of j_1-j_0. Give also the top floor(r u) bits P of v
  for fixed 0<=r<=a. With I(v;M|P,C,A=1)=o(u) bits,
  limsup c<=c_r=(2/pi) atan sqrt(gamma/(a-r)), c_a=1.
  Sending both counts attains c_r. At r=0 any diverging
  alphabet size suffices for c_0. Without free digits,
  log alphabet size <=r u+o(u) for fixed 0<=r<a gives
  liminf (1-c)>=const sqrt(a-r) with absolute const>0.
  (3) In the mark case of (2) let S(m) average
  sign(j_1-j_0) Y over all v without conditioning,
  using either sign at ties. For L=lim_t E|J_t(y+1)-J_t(y)|
  on fair low bits, sqrt(uB) E_m S(m)^2 tends to
  4 gamma L^2 V/pi. For visiting one this limit also
  holds replacing f by 1{L_(N+3)-L_N=6}.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14401, L15406, L15549, L16009, L16033]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_proof|_proof]]: On survival, follow two candidate pairs through the
same suffix. A small stopped difference of their gaps
forces agreement on most parities and hence leaves
few choices for the initial site.

[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence/_index|evidence/]]: Check four rows through a common stopping time.
Test the late lifts, the six unsigned products,
and all binary partitions for short threshold tests.

[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/prediction|prediction]]: Convert posterior prediction to a Gaussian integral
over two oriented intervals. Optimize one bit even
for unequal class sizes. Stopping the four counts
gives a bound without prescribed digits.

***

**Predicting a neighboring difference to smaller order
costs as many bits on surviving low words as specifying
the reached site to first order. For partial prediction
of a signed mark, the sign of the odd-count gap is the
best single bit.**

## Statement

Use binary logs, $T(2x)=x$, $T(2x+1)=3x+2$ on nonnegative
integers, and let $J_t$ count odd departures before date
$t$. Set $a=(\log 3)/2$, $\gamma=1-a$. Take integers
$0<u<B$ and an integer $x$ uniform in $[2^B,2^{B+1})$.
Write
$$
 x=2^u m+v,\qquad 0\le v<2^u,\qquad
 (j_i,t_i)=(J_u(v+i),T^u(v+i))\quad(i=0,1).
$$
Let $A$ mean that the two records differ. Call this
survival. An encoder sees $v$ and sends a finite message
$M$. A decoder knows $m,M$ and makes a real prediction.
Both know $B,u$ and may use arbitrary tables and shared
coins $C$ independent of the inputs. Log alphabet size
means the log of the maximum number of messages available
at fixed cut and coins.

When a mark is used, fix a Boolean $f$ on positive
integers with $f(Ty)=f(y)$ off a finite set, natural
mean $0<p<1$, and $V=p(1-p)$.

### Small errors

Take $u=U$ or $u$ uniform on the integers in $[U,2U)$
independently of $x$, with $U\to\infty$, $U=o(B)$.
Consider the following separate targets and mean squared
error requirements under the full law.

| Target | Required error |
| --- | --- |
| $J_{2u}(x+1)-J_{2u}(x)$ | $o(\sqrt U)$ |
| $f(x+1)-f(x)$ or its absolute value | $o(B^{-1/2})$ |

For the mark of ever visiting one, including date zero,
there are three further targets with error $o(B^{-1/2})$.
Write $v_2$ for the exponent of two and set
$$
 \begin{aligned}
 N&=\lfloor B/\gamma\rfloor,\quad R(y)=3y+2^{v_2(y)},
 &L_i(y)&=\lfloor\log R^i(y)\rfloor,\\
 D_i&=L_i(x+1)-L_i(x), &V_i&=D_{i+1}-D_i .
 \end{aligned}
$$
Predict $D_N/N$, $V_I$, or $V_I V_{I+2}$, with $I$
an independent uniform integer from $\lfloor B/8\rfloor$
through $N-3$ revealed only to the decoder after the
message.

For each target the minimum first-order costs are
$$
 \begin{aligned}
 H(M\mid u,C)&=a\mathbb E[u\mathbf1_A]+o(\sqrt U)
                  =\Theta(\sqrt U),\\
 \log\text{ alphabet size}&=a\max(u)+o(U).
 \end{aligned}                                                  \tag{1}
$$
Here $\max(u)$ is the largest allowed cut. Each expression
is a lower bound with a matching construction. The odd
count target needs no mark hypothesis.

### Partial prediction on survival

Now take deterministic $u\to\infty$ and condition on
$A$, denoting expectation by $\mathbb E_*$. In the mark
experiment $u=o(B)$, $Y=f(x+1)-f(x)$, and the decoder's
extra data are $D=m$. In a finite experiment without
mark assumptions take $B\ge5u$, draw an independent uniform
integer $h$ from one through $5u$, and set
$$
 F(y)=\mathbf1_{\{J_{5u}(y)\ge h\}},\quad
 Y=F(x+1)-F(x),\quad D=(m,h).
$$
In either experiment define the fraction of mean square
saved by optimal prediction as
$$
 c=\frac{\mathbb E_*\left[(\mathbb E_*(Y\mid D,M,C))^2\right]}
         {\mathbb E_* Y^2},
$$
where the outer expectation averages the square. With no
message $c\to0$. With a single bit $\limsup c\le\sqrt\gamma/2$,
attained in the limit by the sign of $j_1-j_0$ with either
choice at ties.

For fixed $0\le r\le a$ also give the decoder the top
$\lfloor ru\rfloor$ bits $P$ of $v$, conditioning on
them in the numerator. With $I_*(v;M\mid P,C)=o(u)$
bits of conditional mutual information,
$$
 \limsup c\le c_r=\frac2\pi\arctan\sqrt{\frac{\gamma}{a-r}},
 \qquad c_a=1 .                                                \tag{2}
$$
Sending both counts attains the limit. At $r=0$ any
diverging number of available messages suffices to attain
$c_0$. Without free digits, an arbitrary alphabet of log
size at most $ru+o(u)$ for fixed $0\le r<a$ satisfies
$$
              \liminf(1-c)\ \ge\ c_*\sqrt{a-r}                  \tag{3}
$$
with an absolute constant $c_*>0$.

### A signed average

In the mark experiment write $s_v$ for the sign bit with
values $\pm1$ and put $S(m)=2^{-u}\sum_{0\le v<2^u}s_v Y$.
This uses **all** low words. With $L$ the limiting mean of
$|J_t(y+1)-J_t(y)|$ on uniform residues $0\le y<2^t$,
$$
       \sqrt{uB}\,\mathbb E_m S(m)^2\ \longrightarrow\
                     4\gamma L^2 V/\pi.                        \tag{4}
$$
For the mark of visiting one, one may also use
$\mathbf1_{\{L_{N+3}(y)-L_N(y)=6\}}$ in its place
on the left.

## What it says

On most prefixes the two records already agree. This
explains why entropy over the full law and log alphabet
size have different orders. On surviving prefixes a
single binary choice accounts for a positive fraction
of the signed contrast, even when the unconditional
average over the low word nearly cancels.

## What it does not give

The visiting results with positive variance do not show
that any start misses one. The curve (2) specifies which
digits are given. The estimate (3) gives only the order
of the residual loss near the full rate for arbitrary
codes. None of the estimates gives cancellation in a
sum of late products.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]]
prices prediction of a single mark. Subtraction can remove
that target entirely after a merger. The lower bound here
recovers the site from two possible neighboring pairs
despite that cancellation.
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/pair|L15487, pair, Section 1]]
gives the joint center and unsigned gap on fair survival.
Here an oriented version feeds a calculation of the
optimal one-bit message.
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
gives a short detector for visiting mismatch. We use it
to price prediction before the index is known.

**The search behind "new".** The comparison covers the
ledger, related theory and research pages, and library
indexes for messages, odd-count prediction, survival,
one-bit codes, and neighboring length differences.
It makes no outside priority claim.

## Standing

Author-recorded, tier 0. The card author (GPT-6) derived
the stopping argument, the oriented law, and the kernel
estimates from working arguments on random cuts and
one-bit prediction. The proofs below use the stated
parts of the following inputs without rederiving them.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives survival for fair bits only.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
bounds the affine metric and controls the clock of
parity differences.
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]]
gives the relative comparison on an octave in
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|pairs, Section 1]].
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
supplies the six-product detector and the arrival
estimates in its proof.
[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_index|L16033]]
supplies the small-ball estimate in Section 2 of its
proof. The parts used do not require a hypothesis on
permanent labels.

## How to verify

Check the common unread bits at the stopping time in
the [proof](_proof.md). In the [prediction argument](prediction.md)
check the posterior atom bound,
the two signs of the interval kernel, and the unequal
bit probabilities. The
[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence/_index|finite checks]]
test stopped identities, late products, and every binary
partition in short finite experiments.

## Roadmap

The optimum at intermediate rates for unrestricted
alphabets remains open here.
