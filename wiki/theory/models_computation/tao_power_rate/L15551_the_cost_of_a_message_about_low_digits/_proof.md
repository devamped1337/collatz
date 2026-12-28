---
name: theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_proof
desc: |
  Reveal the low odd count and resample within a message.
  The amount left unspecified forces many moves of the
  count gap. Sending a rounded endpoint matches the
  resulting lower bound at one cut.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/_index|L15551]],
the [[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|two row estimates]]
with their absolute $\delta$, and the
[[theory/models_computation/tao_power_rate/L15551_the_cost_of_a_message_about_low_digits/moves|fair-bit estimates (3) to (7)]].
Write $L(z)$ for the limiting expected absolute count gap
and $P_M(z)$ for the chance of no counted meeting by $M$
on fair bits for the pair $x,x+z$.

## 1. A typical endpoint carries nearly H bits

Compute $j=J_a(r)$, $t=T^a(r)$, allowing $T(0)=0$ here,
and put $l=b+j$. The affine lift gives
$$
             f(Au+r)=f(3^l u+t),\qquad 0\le t<3^l .
$$
Indeed the first $a$ steps stay at least $u$, above all
defects, and the strict bound on $t$ follows by updating
$r<2^a3^b$ one step at a time. The first $a$ parities
are fair since $r$ is uniform modulo $2^a$. Write
$t=3^j2^{-a}r+E$. The additive term $E$ is nonnegative
with mean $a/4$ as in the row estimates. Except on
probability $o(1)$,
$$
              |j-a/2|\le k^{2/3},\qquad E\le k^2 .           \tag{8}
$$
For fixed $(j,t)$ on this event, $r$ lies in an interval
of length $k^2 2^a/3^j$. Thus its total unconditional mass
for that pair is at most
$$
               A^{-1}+k^2 3^{-(b+j)}\le2^{-H+o(k)}
$$
since $\log_2 A\ge H$. This covers either $a=0$ or $b=0$.

## 2. Resampling a message

Fix all coins for the lower bound. The estimates below
are uniform in deterministic encoders, so they apply also
to mixtures. Give $j$ to the decoder by refining the message
to $W=(\text{message},j)$, with at most $q(a+1)$ values.
Draw $r'$ independently from the conditional law of $r$
given $W$ and write $t'=T^a(r')$. The optimal real decoder
is the conditional mean given $(W,u)$. Its mean squared
error is
$$
         \tfrac12\Pr\bigl(f(3^l u+t')\ne f(3^l u+t)\bigr),   \tag{9}
$$
by the conditional variance identity and independence of $u$.
This is a lower bound on the original loss.

Let $z=t-t'$ and $M=\lfloor(U+\theta l)/\gamma\rfloor$.
Both draws have the original marginal law. The row estimates,
summed over the two directions, give (9) as
$$
 \begin{aligned}
 (2V\sqrt{\gamma/\pi}+o(1))\,\mathbb E L(z)/\sqrt U
                   &\qquad (k=o(U)),\\
 V\mathbb E P_M(z)+o(1)
                   &\qquad (k\le\delta U).
 \end{aligned}                                               \tag{10}
$$
Terms with $z=0$ vanish exactly. This argument does not
transfer a mark through a meeting after a possible visit to
a defect.

## 3. Forcing moves

Pass to subsequences where $k/U$ and $(H-R)/k$ converge.
First suppose $(H-R)/k$ tends to a positive limit. Fix
$\lambda>0$ smaller than a quarter of this limit.
For a separate experiment on fair bits take
$$
 n=\begin{cases}
 \lceil(\theta+1)k/\gamma\rceil & k/U\to0,\\
 M & \lim k/U>0 .
 \end{cases}
$$
In both cases $n\asymp k$, and (3) holds with some fixed
$\epsilon>0$ for every $|z|<3^l$. Indeed $l\le k$ in
the first case, and $\gamma M=U+\theta l+O(1)$ in the
second. Given $W$, choose a fresh uniform $x$ on $2^n$
consecutive integers above $3^k$, independently of both
draws. Run the fair pair $x,x+z$ with $A_n$ active dates
and $Q_n$ moves.

We claim that with probability tending to one,
$$
  A_n>(H-R-\lambda k)/\gamma,\qquad
  Q_n\ge m=\left\lfloor\frac{H-R-2\lambda k}{2\gamma}\right\rfloor .
                                                               \tag{11}
$$
The bad histories of §2 of the fair-bit estimates have
probability $o(1)$ uniformly for each $z$. On the good
histories, fixing $W,x,t'$ leaves at most
$2^{H-R-\lambda k+o(k)}$ possibilities for $t$ violating
the first inequality by (4). On (8) their unconditional
mass within this message is at most
$$
               2^{-H+o(k)}2^{H-R-\lambda k+o(k)}.
$$
For the conditional probability given $W$ divide this bound
by $\Pr(W)$, then average over $x,t'$ given $W$. The
weight of $W$ cancels the denominator. Summing over at most
$q(a+1)\le2^{R+o(k)}$ messages gives $o(1)$, and the
failure of (8) also has mass $o(1)$. Now (5) gives
$Q_n-A_n/2=o(k)$ in probability, proving (11).

## 4. The lower bounds

For $k=o(U)$, stop the count gap at the $m$th move or
at date $n$, whichever comes first. Its absolute value
is a submartingale, and at the $m$th move it is $|S_m|$
for the simple walk in §1 of the fair-bit estimates. Thus
$$
 \mathbb E L(z)\ge\mathbb E|D_n|
 \ge\mathbb E|S_m|-\sqrt{m\Pr(Q_n<m)}
 =\sqrt{2m/\pi}+o(\sqrt k).
$$
Here the limiting mean dominates every finite one for
each $z$. The last step uses the normal limit and
$\mathbb E S_m^2=m$. Substitution in (10) and then
$\lambda\downarrow0$ give (2).

If $\lim k/U>0$, then $\gamma M=U+H+o(k)$ with probability
tending to one by (8). Since $A_M\le M$, (5) and (11)
give, with probability tending to one,
$$
      m\le Q_M\le m'=\left\lceil
             \frac{U+H+\lambda k}{2\gamma}\right\rceil .
$$
If the simple walk avoids zero at all dates $m,\ldots,m'$,
then on this event $D_M\ne0$, sufficient for survival.
Both endpoints of the walk interval are deterministic.
No independence of $Q_M$ and the walk is required.

For a simple symmetric walk starting at $h>0$, reflection
at the first zero gives probability
$\Pr(-h<S_j\le h)$ of avoiding zero for $j$ further steps,
with $S$ started at zero. The same formula gives zero
at $h=0$. Take $h=|S_m|$ and an independent walk for the
next $m'-m$ steps. By the normal limit for the two increments
and the uniform angle calculation in (7), the probability
of avoidance is
$$
                     \frac2\pi\arcsin\sqrt{m/m'}+o(1).
$$
This bounds $\mathbb E P_M(z)$ from below up to $o(1)$.
Use (10) and send $\lambda$ to zero for (1).

When $(H-R)/k\to0$ both required lower bounds follow from
nonnegative loss at their respective precisions. When
$k/U\to0$, (1) at absolute precision is automatic.

## 5. Attainment

Send $j$ and the index of the bin of $t$ among
$2^{\lfloor R\rfloor}$ equal half-open intervals partitioning
$[0,3^l)$. Use the conditional mean. Now (9) is exactly
the loss. On $|j-a/2|\le k^{2/3}$ every pair in a bin
satisfies
$$
                  \log_2(2+|z|)\le H-R+o(k).
$$
For fixed small $\lambda>0$ set
$n=\lceil(H-R+\lambda k)/\gamma\rceil$. Then $n\asymp k$,
(3) holds for some fixed $\epsilon>0$, and $n/M$ is
bounded away from one on these counts. Reduce $\epsilon$
if necessary to apply (7).

For $k=o(U)$ use $L(z)\le\sqrt{n/\pi}+o(\sqrt k)$.
On the exceptional counts $L(z)=O(\sqrt k)$ by the
expected departure bound for all $|z|<3^k$. Their
contribution is $o(\sqrt k)$. Substituting in (10) and
then sending $\lambda$ to zero gives the upper bound
matching (2). For $\lim k/U>0$ the second estimate of (7)
gives the upper bound matching (1), since
$\gamma M=U+H+o(k)$ on the typical counts. Exceptional
counts cost $o(1)$. This also covers $(H-R)/k\to0$.
The subsequences cover every allowed sequence.

## 6. A full pass

Decrease $\delta$ to at most $1/4$ if necessary and set
$k=\lfloor\delta N/4\rfloor$. Take the reader state after
$k$ digits as the message. In base two take
$(a,b)=(k,0)$ and $U=N-k-1$. In base three take
$(a,b)=(0,k)$ and $U=(N-k-1)\theta$. These octaves of
high blocks give canonical inputs and occupy at least
one third of either full domain. In both cases
$k\le\delta U$ eventually. Choose $R=\theta\delta N/32$.
Since $H\ge\theta k/2$, the ratio $(H-R)/(U+H)$ stays
bounded below by a positive constant. A reader using
at most $2^R$ states therefore has mean squared error
bounded away from zero by (1), first on the restriction
and hence also on the whole domain.
