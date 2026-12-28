---
name: theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof
desc: |
  Compare descents after exposing a linear number of
  bits. Tilt the signs of the count changes to control
  their clock even on the rare event of an early tie.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof

***

For [[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|L15788]]
let $T(x)=(3^i x+i)/2$ for parity $i$, and let $J_t$
count the odd departures before $t$. Use Haar $U$ on the
binary integers and $V=3^d U+r$, $d\ge0$, $r=z/3^b$
reduced, with $b=0$ at zero. Put
$$
 D_t=d+J_t(V)-J_t(U),\quad L_t=\mathbb E|D_t|,\quad
 L=\lim_t L_t,\quad e(d,r)=L(d,r)-d.
$$

## 1. Restarting at a level

At any prefix of $t$ bits of $U$ the two sites have
odd unit slopes in the unread Haar variable. Order them
by adjusted count, putting $V$ above at ties. Write the
upper site as $3^g$ times the lower plus $I$, where
$g=g_t=|D_t|$, $I=I_t$. The next parities $i,j$ of the
upper and lower sites are both fair. Their agreement
is known from $I$ before the next bit. Thus $D_t$ is
a martingale with increments zero or fair signs. We
call these steps holds and moves. While $g>0$, the
conditional probability of at least $\ell$ holds in a
row is at most $4g2^{-\ell}$. Indeed equal parity
words require equal inputs modulo $2^\ell$ by the odd
slopes at each step. For the lower input $x$ this
requires $(3^g-1)x=-I$ modulo $2^\ell$. Repeated
squaring gives $v_2(3^g-1)=1$ for odd $g$ and
$2+v_2(g)$ otherwise.

Before reordering, the new gap and intercept are
$$
 g'=g+i-j,\qquad I'=(3^i I+i-3^{g'}j)/2 .
$$
Swapping leaves $|I'|/(1+3^{g'})$ unchanged. With
$\Gamma_t=\sqrt{|I|/(1+3^g)}$ we have
$$
 \mathbb E(\Gamma_{t+1}\mid\text{prefix})
 \le \alpha\Gamma_t+1,\qquad
 \alpha=\frac{1+\sqrt3}{2\sqrt2}<1.                         \tag{1}
$$
The additive contribution is at most one. The mean
multiplier in the equal case is $\alpha$. In the
opposite case it averages $\sqrt{3/(4\pm2v)}$ for
$v=(3^g-1)/(3^g+1)$, bounded by $\alpha$ by convexity
on $[-1,1]$.

For integral $I$ we use the estimate in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401, section 1]]
and the counted meeting bound in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
For a fresh pair with gap $g\ge0$ they give
$$
 \begin{split}
 0\le e(g,I)&\ll1+\sqrt{\ln(2+|I|/(1+3^g))},\\
 \Pr(\text{no meeting in site and count by }s)
 &\ll (1+g+\sqrt{\ln(2+|I|)})/\sqrt s\qquad(s\ge1).
 \end{split}                                                \tag{2}
$$
Here counts include the initial gap. The identity
pair is immediate. One may lift to positive starts
in a complete block modulo $2^s$, with the same
parities and the same intercept at each tie.

Write $k_W=J_t(W)$ and
$2^t T^t W=3^{k_W} W+C_W$ for $W=U,V$. The word
numerator $C_W$ is a nonnegative integer. If $V$
is upper,
$$
 2^t I_t=3^{k_V}r+C_V-3^g C_U .
$$
If $U$ is upper it is $C_U-3^g(3^{k_V}r+C_V)$.
The intercept belongs to $\mathbb Z[1/3]$ since it
is integral at two. It becomes integral once both
counts reach $b$, a stop of mean at most $4b$ by
the marginal fair words. At date $t$ the gap is at
most $d+t$ and
$\ln(2+|I_t|)\ll 1+d+t+\ln(2+|r|)$ by the formulas.
Apply (2) at clearance on paths cleared by a
deterministic horizon, bounding the other gaps by
$d$ plus the clearance time. As $L_t$ increases by
convexity this proves
$$
 L(d,r)\ll 1+d+b+\ln(2+|r|).
$$
Meeting occurs almost surely and every level $h$
between $d$ and zero is reached. Let $\tau_h$ be the
first such date, allowing zero. The laws
$K_{d,h}(r)$ of $I_{\tau_h}$ compose by freshness at
each entrance. Use the rational state space even at
a tie. From $(1,1/3)$ the first step gives a tie
with intercept $-1/3$ with probability $1/2$.

Conditioning the limit on the finitely many prefixes
of a bounded stopping time $S$ gives
$$
 e(d,r)=2\mathbb E(-D_S)_++\mathbb E e(g_S,I_S).            \tag{3}
$$
We used $\mathbb E D_S=d$ only at a bounded stop.

## 2. Contraction on descent

Start with integral shifts. For the start $(d,0)$,
$$
 \mathbb E\Gamma_{\tau_h}\ll 1+\ln(2+h)                       \tag{4}
$$
uniformly in $d\ge h$. Indeed before $\tau_h$ multiply
$\Gamma_t$ by $\rho^{g_t-h}$, $\alpha<\rho<1$. Its
next conditional mean is at most $\alpha/\rho$
times the product plus $\rho^{g_t-h-1}$. At $h+j$,
$j>0$, the moving fair walk makes at most $2j$
visits in expectation. Each visit has probability
$1/(2j)$ of hitting $h$ before returning by ruin
probabilities. Including holds costs a mean
$O(1+\ln(2+h+j))$ steps per visit by section 1.
Sum the stopped drift up to a bounded horizon. The
additive terms cost at most a constant times
$\sum_{j\ge1}j\rho^{j-1}(1+\ln(2+h+j))$. Fatou gives
(4). At $\tau_h\wedge t$ the same bound on the hit part
and (1) on the unhit part bound the expectation of
$\Gamma$ uniformly in $t$. Since $e^2\ll1+\Gamma$
by (2), the residual is uniformly integrable.
Consequently (3) passes to $\tau_h$ from $(d,0)$ with
zero signed cost.

Let $f(g,I)$ test the entrance at $h$ by any fixed
function valued in $[0,1]$, taking expectation from
$(g,I)$. Alternatively set $h=0$ and $f=e$. For
$C_0>\max(6,C)$ write
$$
 u(d)=\sup_{|I|,|J|\le2^{C_0d}} |f(d,I)-f(d,J)|
$$
over integers. This is uniformly bounded. Indeed at
$s=\lceil Ad\rceil$ for large fixed $A$ and $d>0$,
(1) gives $\mathbb E\Gamma_s\ll1$ and the signed
term in (3) is $O((d+s)e^{-d^2/(2s)})$ by the
bounded increment martingale inequality. By Jensen
and (2) any event of probability $p$ costs at most
$O(p\sqrt{\ln(2/p)})$ in the residual expectation.
At zero the starting set is finite. For $g'\ge g\ge h$
descend from $(g',0)$ to $g$. By (4) the chance of
$|I_{\tau_g}|>2^{C_0 g}$ is exponentially small in $g$,
also when weighted by $e$ by Cauchy and (2). Thus
$$
 |f(g',0)-f(g,0)|\le u(g)+O(e^{-c g}).                    \tag{5}
$$

For $d>h$ use a common lower input for starts with
intercepts $I,J$. Their two upper inputs differ by
$I-J$. By (2) failure $E$ of their counted meeting
by $s$ has probability at most $p_A\ll_{C_0}A^{-1/2}$.
Let $G$ require both pairs to avoid level $h$ through
$s$ and at $s$ to have signed gaps $g_i\ge d/2$ and
absolute intercepts at most $2^{C_0g_i}$. The chance
of either hit is at most $2e^{-(d-h)^2/(2s)}$ by
the maximal martingale inequality. The other failures
cost $O(e^{-c_A d})$ by the same inequality and (1).
On $G$ outside $E$ the two restarted states coincide.
On $G\cap E$ compare to zero at each new gap and
then apply (5). This gives
$$
 \begin{split}
 u(d)\le{}&C_A e^{-c_A(\sqrt d-\sqrt h)^2}\\
 &+\sup_{I,J}\mathbb E\big[{\bf1}_{G\cap E}
 (u(g_1)+u(g_2)+u(\min(g_1,g_2)))\big].                    \tag{6}
 \end{split}
$$
For $e$ this uses (3) at $s$ and the preceding event
cost, decreasing $c_A$ if necessary.

Choose $A$ so $3p_A<1/4$. For the two signed gaps
at $s$ the maximum $X$ of their distances from $d$,
divided by $\sqrt d$, has uniformly subgaussian tails
at fixed $A$. Thus $3\mathbb E[{\bf1}_E e^{cX}]<1/2$
uniformly for small $c>0$. On $G$ each square root
moves by at most $X$. Therefore $M e^{-c(\sqrt d-\sqrt h)}$
is a supersolution of (6) for large $M$, including
the boundary $d=h$. The supremum of the positive
excess over it is finite and at most $3p_A$ times
itself. This proves the bound even for restarts
above $d$.

By (5) the zero-intercept values have limits with
the same error. For entrance laws the uniformity
over tests gives total variation convergence to
$\nu_h$, and kernel composition passes to the limit.
From zero intercept and positive gap a move requires
a preceding common odd step, which makes the intercept
negative. The update in section 1 keeps it strictly
negative through the first tie. Thus $\nu_h$ lives
on negative integers. At $h=0$, (3) at entrance and
(4) identify the excess limit as
$\kappa=\int L(0,I)\,d\nu_0(I)$. Each nonzero tied
intercept gives a move after at most $v_2(I)$ holds.
Convexity after that move gives $\kappa\ge1$.

Finally suppose $|r|\le2^{Cd}$ and $b\le Cd$.
At the same $s$, increasing $A$ if needed, clearance,
$D_s\ge d/2$ and $|I_s|\le2^{C_0D_s}$ fail with
probability $O_C(e^{-c d})$ by binomial tails,
(1) and the martingale bound. The crude bound of
section 1 costs $O_C(1+d)$ per failed prefix since
the denominator exponent never increases. For
entrance tests also discard hits through $s$, at
the Gaussian cost in (6). On retained prefixes use
the integral bounds, averaging the square root
displacement as above. Together with (3) this
proves (a).

## 3. The number of moves

For the rest of the proof let $d$ tend to infinity
and take $c_0\ln d\le\lambda=d^2/n\le d^{1/3-\eta}$
as in (b). Set $B=\lambda+\ln d$. Use independent
fair streams for hold bits and move signs, choosing
the stream before each draw. Let $Q_t$ count moves
before $t$, and $A_t$ count all steps before $t$
except holds at gap zero. Then $D_t=d+S_{Q_t}$ for
a simple symmetric walk $S$ with $S_0=0$. With all
hold bits given, $Q_t$ is a bounded stopping time
for the move signs. We keep all unused signs.

For every fixed $K>0$ some $C$ gives, simultaneously
through $n$ except with probability $\le e^{-KB}$,
$$
 \begin{split}
 |Q_t-A_t/2|&\le H_{Q_t},\\
 H_q&=C\left(d+\sum_{j<q} w(d+S_j)\right),\\
 w(g)&=\begin{cases}
 B& |g|\le CB,\\
 \sqrt{B/|g|}& CB<|g|\le Cd,\\
 0& |g|>Cd.
 \end{cases}
 \end{split}                                                \tag{7}
$$
The sum starts at zero. The constants are uniform
in the shifts. The exceptional set can depend on
the shift. For this estimate of word
events only, replace $r$ by an integer $R$ congruent
modulo $2^n$. We denote the intercept for this
replacement by $b_t$. With room to spare in the
exceptional probability, $g_t\le C_1d$ and the
two real word offsets $C_W/2^t$ are at most
$e^{C_1 B}$ through $n$. Use the maximal martingale
bound since $B=O_{c_0}(\lambda)$, and Markov at
each date since a fair word offset has mean $t/4$
by the one-step recursion.

Take $t\ge4 C_1d$, fixing the counts and order,
and impose these restrictions only through $t$.
The formulas of section 1 leave at most $e^{O(C_1B)}$
choices for $\lfloor b_t/3^g\rfloor$ since the
contribution of $R$ is fixed. A specified intercept
requires one of the congruences
$$
 \begin{array}{ll}
 C_V\equiv 2^t b_t-3^{k_V}R\pmod{3^g}& (V\text{ upper}),\\
 C_U\equiv 2^t b_t\pmod{3^g}& (U\text{ upper}).
 \end{array}                                                \tag{8}
$$
The translation in the first row can be nonzero.
For example take $t\equiv1\pmod6$,
$R=(2^{t+1}-1)/3$,
$U=0\bmod 2^t$. Then $k_V=1$, $k_U=0$, $g=d+1$,
and $R\equiv1\pmod3$ as $2^6\equiv1\pmod9$.
Each candidate numerator fixes the
upper input modulo $2^t$ at fixed count. Its
marginal probability is $2^{-t}$. Counting in
$[0,2^t e^{C_1B}]$ gives a joint probability for
the specified intercept and restrictions of at most
$2^{-t}+e^{C_1B}3^{-g}$.

For $g\ge C_2 B$ use a block of $\ell=\lfloor g/2\rfloor$
steps. Over any $3^g$ consecutive intercepts averaged
uniformly, the lower input is fresh and the upper
input conditional on it is within $2^\ell/3^g$ in
total variation of uniform low bits. The corresponding
words are therefore this close to independent fair
words by parity bijectivity. In the independent case
the move count is binomial with parameter $1/2$.
Sum the joint bound above over the retained intervals
of intercepts, using $2^{-t}\le 3^{-g}$. For the
fixed counts and order, the probability of retention
and discrepancy from $\ell/2$ exceeding $C_3\sqrt{gB}$
is at most
$$
 e^{O(C_1B)}(2e^{-2C_3^2 gB/\ell}+2^\ell/3^g).
$$
First choose $C_3$ large and then $C_2$ large so
the bound pays for a union over all dates and counts
and still has the required saving. The block then
has at least $\ell/3$ moves outside that event.
Also, by section 1 and a union bound all runs of
holds at positive gap last $O_K(B)$ steps, with
the same allowance.

Charge the first $O_K(d)$ steps directly. From
then on use consecutive blocks as above while
the starting gap allows. Throughout a block the
gap is comparable to its initial value, so its
discrepancy costs $O_K(\sqrt{B/g})$ per move.
At smaller gaps wait for one move and charge it
$O_K(B)$, ignoring holds at zero. An unfinished
block or wait costs $O_K(d)$. Taking $C$ large
in (7) covers all these charges.

## 4. Controlling the clock near a tie

Put $\delta=2d/n$, $\rho=\operatorname{arctanh}\delta$
and $a=d^{-\eta/4}$. Tilt the signs to mean
$-\delta$, leaving the hold bits unchanged. On the
first $q$ signs the original density relative to
this tilted law is
$$
 \exp(\rho S_q+q\ln\cosh\rho).                              \tag{9}
$$
Conditional on ever visiting a level $g$, the total
number $V_g$ of visits by $d+S$ under the tilt is
geometric with escape probability $\delta$.
Indeed a downward step followed by no return has
probability
$(1+\delta)(1-(1-\delta)/(1+\delta))/2=\delta$
by the ruin formula, and a step up returns almost
surely. Hence $\mathbb E_- e^{c\delta V_g}\ll1$
for small absolute $c>0$.

By (7),
$$
 W=\sum_g w(g)\ll B^2+\sqrt{Bd},\qquad
 \delta W+\delta^2d\ll d^{-\eta}.
$$
Here $\lambda^3/d\le d^{-3\eta}$. Jensen with
weights $w(g)/W$ bounds the exponential moment
of $c\delta\sum_g w(g)V_g/W$ without requiring
independence. In particular for fixed $C_4,M>0$
$$
 \sup_q\mathbb E_-\left[e^{C_4\delta^2 H_q}
    {\bf1}_{\delta^2 H_q>a}\right]\ll_M d^{-M}.              \tag{10}
$$
Indeed $\delta^2 H_q$ is bounded by $O(d^{-\eta})$
times one plus a variable with this exponential tail.

For $0\le u=O(n/d)$ consider sign prefixes with
$$
 q\le n,\qquad d+S_q\le u,\qquad q\le n/2+H_q .
$$
On these (9) is bounded by
$\exp(-\lambda+O(1)+O(\delta^2 H_q))$ since
$-\rho d+(n/2)\ln\cosh\rho=-\lambda+O(\lambda^3/d^2)$.
By (10) and the geometric tail, except on a set of
original probability $O_M(e^{-\lambda}d^{-M})$,
every such prefix satisfies
$$
 H_q\le a/\delta^2,\qquad
 \#\{0\le j\le q:d+S_j=0\}\ll_M \delta^{-1}\ln d .          \tag{11}
$$
Apply the density at each deterministic $q$ separately,
first removing large $H_q$, then bounding the visits
in the prefix by $V_0$ under the tilt. Sum over $q$
with an increased power saving. The argument allows
any fixed enlargement of the constants in (7), or
weights bounded by these enlarged weights. This
includes unused signs when $q\le n/2$. Take $K$
in (7) large enough for this same error, with $M$
as large as needed.

## 5. Two deterministic move counts

Round $q_\pm=n/2\pm 2a/\delta^2$ outwards. Outside
the exceptions of sections 3 and 4 a first tie
$\tau=\inf\{t:D_t=0\}$ in the count gap by date $n$
uses at most $q_+$ moves, since $A_\tau=\tau$.
Conversely, if the walk reaches zero by $q_-$ moves
but the count has no tie by $n$, its first such
move $q$ has $Q_n<q\le q_-$. Then $A_n=n$ gives
$H_q\ge H_{Q_n}>a/\delta^2$, contradicting (11).
Also any visit to $D_t\le u$ by $n$ requires a
visit by the walk in its first $q_+$ moves, using
only $A_t\le t$.

Write $P=e^{-\lambda}/\sqrt{\pi\lambda}$,
$G=dP/(2\lambda)$ and $E=1/\lambda+a$. At either
$q=q_\pm$,
$$
 \begin{split}
 \Pr(\min_{j\le q}(d+S_j)\le0)&=P(1+O(E)),\\
 2\mathbb E(-d-S_q)_+&=G(1+O(E)).
 \end{split}                                                \tag{12}
$$
Indeed at $-d-j$, $0\le j\le d$, of the right parity,
Stirling gives the probability
$$
 \frac{2}{\sqrt{2\pi q}}
 e^{-d^2/(2q)-dj/q-j^2/(2q)}
 \left(1+O(1/q+d^2/q^2+d^4/q^3)\right).
$$
For $j>d$ the subgaussian tail from $2d$ onwards,
integrated also for the first moment, costs relative
$O(1/\lambda)$. On extending the geometric sums to
infinity and dropping $e^{-j^2/(2q)}$, the error is
again relative $O(1/\lambda)$ by the next two moments.
The sums on mesh two with weights $1,j$ give
$q/(2d),q^2/(2d^2)$ to relative $O(d/q)$.
Reflection doubles the terminal probability up to
one atom. Since $d^2/(2q)=\lambda+O(a)$ and
$d^4/q^3=O(\lambda^3/d^2)$ this proves (12).
Changing the barrier to $u=O(n/d)$ gives an upper
bound $O(P)$ for hitting it.

Thus the tie probability is as in (b). Replacing
$n$ by $\lfloor n(1-x/\lambda)\rfloor$ for fixed
$x\ge0$ gives the conditional tail $e^{-x}+o(1)$,
relaxing $\eta,c_0$ slightly at the edges. Finally
$L_n-d=2\mathbb E(-d-S_{Q_n})_+$. By convexity and
optional sampling conditional on the hold stream
the expectation stopped at $\min(Q_n,q_+)$ is at
most that at $q_+$. The case $Q_n>q_+$ with
$D_n<0$ is excluded by (7) and (11) except at
cost $O_M(ne^{-\lambda}d^{-M})$. This proves (b).

## 6. The residual after clearance

Set $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$N(r)=\max(\gamma^{-1}\log_2\max(1,|r|),2b)$.
Take any integer $m$ in the range of (b) with
$m-N(r)\ge C_5d$, writing $\lambda_m=d^2/m$,
$B_m=\lambda_m+\ln d$, $P_m=P_d(m)$. For each
fixed large $K$ choose $C_5$ sufficiently large.
With exception probability at most $e^{-K B_m}$,
both marginal counts at $m$ are $m/2+O_K(d)$ and
both offsets are at most $e^{O_K(B_m)}$ as in
section 3. Hence both counts reach $b$ and
$$
 I_m\in\mathbb Z,\qquad
 \frac{|I_m|}{1+3^{g_m}}
 \le |r|3^{J_m(V)}2^{-m}+(C_U+C_V)2^{-m}
 \le e^{C_6 B_m}.                                          \tag{13}
$$
Indeed the log base two of the first term for
nonzero $r$ is at most $-\gamma(m-N(r))+O_K(d)$.
On any exceptional prefix section 1 costs $O_K(m)$
by $N(r)\le m$.

For $g_m\ge C_7 B_m^2$, (13) gives
$|I_m|\le 2^{4g_m}$ for large $d$. Apply (a) with
fixed $C=4$ and then choose $C_7$ so large that
$|e(g_m,I_m)-\kappa|\ll e^{-K B_m}$. Smaller gaps
cost $O_K(\sqrt{B_m})$ on (13) by (2), and occur
with probability $O_K(P_m)$ by section 5 since
$B_m^2=o(m/d)$. In particular the residual satisfies
$$
 \begin{split}
 L-d&=L_m-d+\mathbb E e(g_m,I_m),\\
 -O_K(P_m+m e^{-K B_m})
 &\le\mathbb E e(g_m,I_m)-\kappa\\
 &\le O_K(\sqrt{B_m}P_m+m e^{-K B_m}).
 \end{split}                                               \tag{14}
$$
The lower estimate uses only nonnegativity on
small gaps and exceptional prefixes.

For $N(r)\le n$ choose $m=n+\lceil C_5d\rceil$.
Then $\lambda_m=\lambda+O_K(\lambda^2/d)$,
and $P_m,G_d(m)$ differ relatively from their
values at $n$ by $O_K(\lambda^2/d)$. The error
$\sqrt{B_m}P_m/G$ is $O_K(\lambda^{3/2}/d)$.
Thus (14) and (b) give (c), taking $K$ large and
relaxing only the lower constant $c_0$ if necessary.

## 7. Location of shifts with small excess

Here we use
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|L15785(a)]]
under its finite-place rational Subspace Theorem
input. For a reduced translation $w=z'/3^{b'}$
of sufficiently large height
$H=\log_2\max(|z'|,3^{b'})$, it gives
$L(0,w)\ge L_{\lceil5H\rceil}(0,w)\gg H^{1/4}$.

At a tie $\tau=t$ the intercept is
$$
 I_t=3^{J_t(V)}2^{-t}r+(C_V-C_U)2^{-t}.
$$
Through $n$, except with probability $e^{-KB}$,
the counts stay within $O_K(d)$ of $t/2$ and the
offsets are bounded by $e^{O_K(B)}$ simultaneously,
using the maximal inequality for each fair sequence
and the offset means. Let $n=\lceil N(r)\rceil$.
On these good prefixes with $t\le n-n/\lambda$,
the height of $I_t$ is $\gg n/\lambda$. Indeed
$d=o(n/\lambda)$. If $2b=N(r)$ then
$b-J_t(V)\gg n/\lambda$ is exactly the exponent
of three in the reduced denominator by multiplying
through by $2^t$. Otherwise the first term has log
absolute size in base two at least
$\gamma(N(r)-t)-O_K(d)\gg n/\lambda$ and dominates
the offsets.

Use (3) at $\min(\tau,m)$ with $m$ as in section 6.
There is no signed cost. On $\tau>m$ the good large
gaps of (13) contribute at least
$\kappa\Pr(\tau>m)-O_K(P+me^{-KB_m})$ by the same
argument as (14). Ties by $m$ have probability
$O(P)$, while the good early ties just considered
have probability $(e^{-1}+o(1))P$ by (b).
Each of those contributes a residual
$\gg(n/\lambda)^{1/4}$. Dropping all other ties
proves the first bound in (d).

If $N(r)\ge2n$, apply (3) at $\min(\tau,n)$.
Every good tie by $n$ now retains height $\gg n$
by the same two alternatives. Their probability
is $(1+o(1))P$. Discard the remaining paths.
This proves $L-d\gg n^{1/4}P$ without subtracting
$\kappa$.
