---
name: theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_proof
desc: |
  Bound the time spent at equal counts, then sum over the last
  departure of the count difference from zero. Averaging over
  intercepts controls how many moves occur by a given date.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405]].
Sections 1 to 4 prove the upper bound and the effective approximation
without using the asymptotic. The rest of the proof compares the number
of changes in the count difference with the number of steps of $T$.
All implicit constants can depend on the map and its certificate.

## 1. The pair and the certificate

For a word $w=(j_0,\ldots,j_{t-1})$ put $a=\sum_{i<t} e_{j_i}$.
On the set of starts giving this word, iteration gives
$$
 \ell^t T^t z=m^a z+P_w,\qquad
 P_w=\sum_{i<t}\ell^i r_{j_i}m^{\sum_{i<h<t}e_{j_h}},
 \qquad U_w=P_w/\ell^t.
$$
A word fixes exactly one class modulo $\ell^t$, and conversely.
Indeed, after any specified prefix the current site has slope a power
of $m$ in the unread quotient. This is a unit modulo $\ell$, so each
next residue occurs in exactly one extension of the class by a digit.
Also $t,a,P_w$ determine the word. Reduce $P_w$ modulo $\ell$ to
recover $-m^a j_0$. Subtract $r_{j_0}m^{a-e_{j_0}}$, divide by
$\ell$, and repeat on the shorter word with count $a-e_{j_0}$.

At date $t$ reveal $x$ modulo $\ell^t$. This determines both words.
Each current site is Haar given the past, since its slope in the
unread quotient is again a power of $m$. This also holds at finite
stopping times by splitting according to the date and revealed class.
In particular, on each track separately the residues are independent
and uniform.

Write $T^t y=m^k T^t x+B$ with $k=K_t$. For current residues
$j,j'$ on $x,y$, substitution gives
$$
 \begin{aligned}
 j'&\equiv m^k j+B\pmod\ell,\qquad k'=k+e_{j'}-e_j,\\
 B'&=(m^{e_{j'}}B+r_{j'}-m^{k'}r_j)/\ell.
 \end{aligned} \tag{1}
$$
Starting with $(d,b)$, one always has $B\in m^{\min(k,0)}\mathbb Z$.
Indeed, multiplying the numerator by $m^{\max(-k',0)}$ clears all
denominators since $\max(-k',0)+e_{j'}\ge\max(-k,0)$. The result is
divisible by $\ell$ by the residue conditions. Thus the state depends
only on the revealed digits. The state $(0,0)$ means absorption and
then persists.

For $k<0$ take $\Sigma(k)=-\sum_{i=k}^{-1}m^i$. In $\mathbb Z[1/m]$,
$$
 \Sigma(k')=m^{e_{j'}}\Sigma(k)+e_{j'}-m^{k'}e_j .
$$
Since $r_j\equiv e_j\rho$ and $\ell\rho\equiv\rho$ modulo $D$,
(1) multiplies $B-\rho\Sigma(k)$ modulo $D$ by the unit
$m^{e_{j'}}/\ell$. Incompatible states cannot absorb. Interchange
of the tracks sends $(k,B)$ to $(-k,-m^{-k}B)$, multiplying this
obstruction by $-m^{-k}$. When ordering by adjusted count, write
$V$ for the site of the higher track and $W$ for the other. Keep the
preceding order at a tie, with $y$ first initially. Then
$$
 V=m^g W+I,\qquad g=|k|,\qquad I\in\mathbb Z.
$$
After the ordering, the process from this date uses the initial
parameters $(g,I)$ on the fresh lower site. Reordering leaves the
absolute gap and absorption time unchanged.

At any compatible tie $(0,c)$ there is a finite word leading to
absorption. Take $c>0$, exchanging tracks for $c<0$. Interchange
translates the starting class and so still gives a word. For
$\ell\mid c$ use residue zero to divide by $\ell$. Otherwise
residue zero gives gap one with positive intercept
$(mc+r_{c\bmod\ell})/\ell$ by admissibility. Use zeros to divide
the intercept by $\ell$ as long as possible, leaving $B_1$.
The nonzero $j$ with $mj+B_1\equiv0\pmod\ell$ returns to a tie
with displacement $(B_1-r_j)/\ell$ of modulus at most
$$
                 \frac{m|c|+R(\ell+1)}{\ell^2}.
$$
The drift hypothesis implies $m<\ell^2$. This bound is strictly
below $|c|$ above the certificate range, and compatibility persists.
Iterate to use the assumed words.

For canonical residues the nonzero $r_j$ permute $1,\ldots,\ell-1$,
so $D=1$. The cutoff is $(\ell^2-1)/(\ell^2-m)$. For $\ell\ge4$,
$m<\ell^{\ell/(\ell-1)}\le\ell^{3/2}\le\ell^2/2$, so the cutoff is
below two. At $\ell=3$ the possibilities $m=2,4,5$ give cutoffs
$8/7,8/5,2$. For these bases $\ell\ge3$, at $c=1$ the first zero
gives $1\le B_1=\lceil m/\ell\rceil\le\ell-1$. The returning $j$
has $r_j=B_1$. At $(\ell,m,c)=(3,5,2)$ the residues $0,1$ lead to
$(0,1)$ via $(1,4)$. For $\ell=2$ we have $m=3$ and the cutoff is
three. The starts $4,5$ merge in three steps with one nonzero
departure each. The pair $8,10$ goes to $4,5$ in one step with no
nonzero departures, and $10,13$ goes to $8,10$ in two steps with
one each. These examples give full words by (1).

## 2. How long the count difference can stay fixed

Call a change in $K$ a move. Formula (1) permutes the fresh residue
$j$ to $j'$. If $B\equiv0\pmod\ell$ there is no move. Otherwise
exactly two residues give a move, one of each sign. Thus $K$ is a
martingale. One can decide whether to move first, using a separate
sequence of independent fair signs for successive moves. Use other
randomness for nonmoving residues. Continue the signs past absorption.
Absorption itself can occur during a wait at zero.

At a nonzero gap the conditional mean wait, including the next move,
is at most $\theta_g$ with
$$
 \theta_g\ll 1+v_q(g),\qquad \sum_{g=1}^a\theta_g\le L_0a,       \tag{2}
$$
for any fixed prime $q\mid\ell$. Here $v_q$ denotes prime valuation.
To see this, use the divisibility depth
$w(z)=\max\{a\ge0:\ell^a\mid z\}$, with $w(0)=\infty$.
When $w(I)>0$, lower residue zero gives $I/\ell$. A nonzero lower
residue $j$ gives $(mI+C_j)/\ell$ with
$$
 C_j=r_{m^g j\bmod\ell}-m^g r_j,\qquad b_g=\min_{j\ne0}w(C_j).
$$
All $C_j$ are divisible by $\ell$. Choose $u\ge1$ with
$m^u\equiv1\pmod\ell$ and also modulo four if $q=2$. For
$j_i=m^{gi}\bmod\ell$,
$$
 \sum_{i=0}^{u-1}m^{g(u-1-i)}C_{j_i}=(1-m^{gu})r_1 .
$$
Since $q\nmid r_1$, this gives $1\le b_g\le c_q+v_q(g)$,
where $c_q=v_q(m^u-1)$. Indeed an exponent prime to $q$ leaves
the valuation of $m^u-1$ unchanged by the geometric sum, and raising
to the $q$th power adds one by the binomial expansion. For $q=2$
the initial divisibility by four ensures the same increment.

At depth above $b_g$ a minimizing residue takes the depth below
$b_g$, even from $I=0$. At equality the zero residue does so.
Thus the mean time to get below $b_g$ is at most $\ell$. At a
smaller positive depth each step takes away exactly one since
$m$ is a unit and the two summands have unequal depths. At depth
zero the chance of a move is $2/\ell$. Starting over after a
failure bounds the mean wait by
$$
 \theta_g=\frac{\ell}{2}\big(\ell+1+c_q+v_q(g)\big).
$$
Indeed, each trial costs at most $\ell+b_g+1$ steps in conditional
mean and the probability of needing trial $i$ is $(1-2/\ell)^{i-1}$.
One can use $L_0=\ell(\ell+1+c_q+1/(q-1))/2$ since
$\sum_{g\le a}v_q(g)\le a/(q-1)$. At multiples of
$\lceil2\theta_g\rceil$ restart the mean bound. By Markov's
inequality the probability of waiting more than $v$ such blocks
is at most $2^{-v}$ for integers $v\ge0$.

## 3. Time spent at ties

Write $H=|B|/(1+m^k)=|I|/(1+m^g)$, and put
$\mu=p\log m-\log\ell<0$. By (1),
$$
 H'\le F H+R/\ell,\qquad
 F=\frac{m^{e_{j'}}(1+m^k)}{\ell(1+m^{k'})}.
$$
The logarithm of $F$ has absolute value at most $L=\log\ell+2\log m$.
Convexity of $\log(1+m^k)$ in $k$ and the martingale property give
$\mathbb E(\log F\mid\text{past})\le\mu$. Choose rational $0<s\le1$
with $sL<1$ and $\exp(1)sL^2<-\mu$. Taylor's bound gives
$\mathbb E(F^s\mid\text{past})\le1+s\mu/2$. Take rationals
$1+s\mu/2<\alpha<1$ and $C>(R/\ell)^s$. By subadditivity,
$$
 G=H^s,\qquad
 \mathbb E(G_{t+1}\mid\text{past})\le\alpha G_t+C.              \tag{3}
$$
The same logarithmic estimate for $m^{e_j}/\ell$ on one track
shows that $\mathbb E|U_w|^s\le C/(1-\alpha)$ for a uniform
word of any length. The offset starts at zero and updates to
$(m^{e_j}U_w+r_j)/\ell$.

For any bounded stopping time $\nu\le\tau$ let $A_i,M_i$ be the
expected numbers of dates and moves from $K=i$ before $\nu$.
The conditional mean increment of $|K-i|$ is the conditional
probability of moving from $i$. Thus
$$
 \begin{aligned}
 M_i&=\mathbb E|K_\nu-i|-|d-i|\le M_0+2|i|,\qquad M_0\le A_0,\\
 A_i&\le(1+M_i)\theta_{|i|}\qquad (i\ne0).
 \end{aligned} \tag{4}
$$
The last inequality allows a full wait at each entry. There is at
most one more entry than exit, counting an initial visit.

Now take $\nu=n\wedge\tau$ and rational $\alpha<z<1$. A step
changes $|K|$ by at most one. Multiply (3) by $z^{|K_t|-1}$ and
sum the resulting drift estimate for $z^{|K|}G$ up to $\nu$.
Dropping its nonnegative final value gives
$$
 (1-\alpha/z)\mathbb E\sum_{t<\nu}z^{|K_t|}G_t
 \le G_0+\frac Cz\sum_i z^{|i|}A_i
 \le C_1(1+G_0+A_0).                                         \tag{5}
$$
By (4) one may take $C_1$ to be any upper bound on
$1+(C/z)(1+2\sum_{g\ge1}z^g(1+2g)\theta_g)$. Replacing
$v_q(g)$ by $g$ reduces this to geometric sums.

Choose an integer $B_*>2C_1/(1-\alpha/z)$. By (5) the expected
number of ties with $G>B_*$ is at most $(1+G_0+A_0)/2$. At the
other ties before $\nu$ the displacement is a nonzero multiple
of $D$ of modulus at most $2 B_*^{1/s}$. Section 1 gives a word
leading to absorption for each. Bound their lengths by $h\ge1$.
Try the appropriate word at the first such tie. Start each next
trial at the next such tie at least $h$ dates after the last start.
Allow a final word to run past $n$. Each trial has conditional
success probability at least $\ell^{-h}$ and covers at most $h$
dates, so these ties cost at most $h\ell^h$ in expectation. Solve
for $A_0$ and let $n$ increase to get
$$
 \mathbb E\#\{t<\tau:K_t=0\}\le C_0+G_0,\qquad
 C_0=1+2h\ell^h.                                             \tag{6}
$$

By (4) at zero, $\mathbb E|K_n|$ increases to
$\psi=d+\mathbb E U\le d+C_0+G_0$. The finite first-step
transition gives harmonicity of $\psi$ on ordered compatible states
by taking the limit. For $d>0$ we have $\psi\ge d$. If $d=0$
and $b\ne0$, the first $w(b)$ steps multiply the displacement by
$1/\ell$ or $m/\ell$, decreasing its depth without absorption.
The next step moves with probability $2/\ell$. Hence $\psi\ge2/\ell$
off the absorbing state, where it is zero.

## 4. Survival and effective approximation

Take $a=\lceil\sqrt t\rceil>d$ and stop at the first of absorption,
$|K|=a$, and date $t$. Then $\mathbb E|K_\nu|\le\psi$ by (4)
since moves from zero before the stop count towards $U$. Thus the
chance of reaching $a$ in absolute value by the stop is at most
$\psi/a$. Also $M_i\le\psi+|i|-|d-i|\le2\psi$. By (2), (4), and
(6) the expected duration is at most
$C_0+G_0+2L_0a(1+2\psi)$. A survivor either reaches the boundary
or lasts $t$ steps up to the stop. Thus, with $C_2=1+C_0+8L_0$,
$$
 \Pr(\tau>t)\le C_2(1+\psi+G_0)/\sqrt t.                      \tag{7}
$$
If $d\ge a$, use $\psi\ge d$ instead. In particular all compatible
starts absorb almost surely.

Put
$$
 t_0=1+\left\lceil\frac{\log(1+G_0)}{-\log\alpha}\right\rceil,
 \qquad C_3=1+\frac{C}{1-\alpha},\qquad A=\psi-d .
$$
Then $t_0\ll\log(2+H_0)$ and $\mathbb E G_t\le C_3$ for $t\ge t_0$.
At $t_0$ restart (6) and use harmonicity and $\mathbb E K_{t_0}=d$.
This gives
$$
 A\le C_0+C_3+2\mathbb E(-K_{t_0})_+
   \le C_0+C_3+2\sqrt{t_0}\exp(-d^2/(4t_0)).                  \tag{8}
$$
Indeed $\mathbb E(K_t-d)^2\le t$ by orthogonality of martingale
increments. Each increment has conditional exponential moment at
real $u$ bounded by $\cosh u\le\exp(u^2/2)$. Iteration and Markov's
inequality at $u=-d/t$ bound $\Pr(K_t<0)$ by $\exp(-d^2/(2t))$.
Apply Cauchy-Schwarz. We use the same exponential bound for either
tail of a sum of centered independent variables of absolute value
at most one, since convexity bounds each exponential moment by
$\cosh u$.

Restart (7) at $t_0$. For $t\ge2t_0$ harmonicity, the bound on
$\mathbb E G_{t_0}$, and positivity away from absorption give
$$
             \Pr(\tau>t)\ll\min(1,\psi/\sqrt t).              \tag{9}
$$
Together with (8) this proves the upper bound in (a). When
$t<2t_0$ that bound follows from $\Pr(\tau>t)\le1$.

For the effective error let $t\ge2$ and $v=\lfloor t/2\rfloor$.
The future departures at $t$ have conditional mean at most
$C_0\mathbf 1_{\{\tau>t\}}+G_t$ by (6). On $\tau\le v$ the
offset is already zero. Otherwise iterate (3) from $v$. We get
$$
 \begin{aligned}
 0\le\psi-\mathbb E|K_t|
 &\le \left(C_0+\frac{C}{1-\alpha}\right)\Pr(\tau>v)
          +\alpha^{t-v}\mathbb E G_v\\
 &\le \left(C_0+\frac{C}{1-\alpha}\right)
     \frac{C_2(1+d+C_0+2G_0)}{\sqrt v}
     +\alpha^{t-v}\left(G_0+\frac{C}{1-\alpha}\right).
 \end{aligned} \tag{10}
$$
All choices are effective. One can search for the certificate by
increasing word length under the hypothesis. Use strict rational
bounds in choosing $s,\alpha,C,z,C_1$, and round the finite range
for finding $h$ outwards. In (10) replace $G_0$ by $1+H_0$ and
$\sqrt v$ by $\lfloor\sqrt v\rfloor$. This gives a rational error
bound tending to zero at rate $O_{d,b}(t^{-1/2})$. Averaging (1)
over the $\ell$ choices at each step gives the lower endpoint
$\mathbb E|K_t|$ exactly. Increasing $t$ gives any desired precision.

For the uniform law use the first inequality of (10) with (9).
For $t\ge4t_0$ we have $\mathbb E G_v\le C_3$, so
$$
        \psi-\mathbb E|K_t|\ll\min(1,\psi/\sqrt t).            \tag{11}
$$
The exponentially small term fits this bound by $\psi\ge2/\ell$
off absorption. At the absorbed start the error is zero.

## 5. The number of moves

From now on take compatible data other than $(0,0)$. Let $M$ be
the total number of moves and $Q_t$ the number before date $t$.
Write $u_j$ for the probability of a departure from zero with
exactly $j$ prior moves. At most one occurs for each $j$, and
$j$ moves require at least $j$ dates. Hence
$$
 \sum_{j\ge0}u_j=A,\qquad
 \sum_{j\ge t}u_j\le\psi-\mathbb E|K_t|.                      \tag{12}
$$

Let $S$ be simple symmetric walk from zero and $h_a(v)$ the
probability that $a+S$ avoids zero through step $v$ for integer
$a\ge1$. Put $h_0(v)=0$, $b_0=1$, $b_l=h_1(l-1)$ for $l\ge1$,
and $b_l=0$ for $l<0$. For each integer $v\ge0$,
$$
             \Pr(M>v)=h_d(v)+\sum_{j\ge0}u_j b_{v-j}.         \tag{13}
$$
The first term counts initial avoidance through move $v$.
Otherwise on $M>v$ there is a last departure among the first
$v+1$ moves. If $j=v$ this departure itself suffices. For $j<v$,
the next $v-j-1$ signs after departure must avoid a return.

To justify this partition even with absorption during a wait at
zero, let $u_j(t)$ be the probability of such a departure with
$j$ prior moves before date $t$. Use the function
$$
 F_v(k,l)=
 \begin{cases}
  1 & l>v,\\
  h_{|k|}(v-l)&l\le v.
 \end{cases}
$$
At $K\ne0$ its value on $(K,Q)$ has zero conditional drift.
It is unchanged on a wait, and on a move this follows from the
walk recursion for $Q<v$ and the value one for $Q\ge v$.
At $K=0$ a departure with $Q=j\le v$ increases it by $b_{v-j}$,
including the increase by one at $j=v$. Other steps at zero
leave it unchanged. Thus
$$
        \mathbb E F_v(K_t,Q_t)=h_d(v)+\sum_{j=0}^v u_j(t)b_{v-j}.
$$
Almost sure absorption gives $(K_t,Q_t)=(0,M)$ eventually.
Since $u_j(t)\uparrow u_j$, bounded convergence proves (13).
This uses no assumption of independence between excursion lengths
and their number.

Reflection at the first visit to zero subtracts
$\Pr(S_v\ge1+a)$ from $\Pr(S_v\ge1-a)$, so
$$
              h_a(v)=\Pr(1-a\le S_v\le a).                  \tag{14}
$$
In particular the maximal site mass is $h_1(v)$. Its estimate is
$$
 h_1(v)=\sqrt{2/(\pi v)}+O(v^{-3/2})\quad(v\ge1).
$$
Indeed let $p_{2r}=2^{-2r}\binom{2r}{r}$. Integration by parts
gives the integrals of $\sin^j u$ over $[0,\pi/2]$ at
$j=2r-1,2r,2r+1$ as $1/(2r p_{2r})$, $\pi p_{2r}/2$, and
$1/((2r+1)p_{2r})$. Their order gives the estimate at even
dates. At the next odd date the maximum is
$p_{2r}(2r+1)/(2r+2)$. Thus $b_l\ll(l+1)^{-1/2}$ for $l\ge0$
and $b_l=\sqrt{2/(\pi l)}+O(l^{-3/2})$ for $l\ge1$.

## 6. How many moves occur by a given date

Suppose $d\le4\sqrt{n\log(2n)}$. We prove that except on an event
of probability $O(n^{-3/4})$,
$$
 |Q_n-\lambda(n\wedge\tau)|\le
 E_n=t_0+C_4 n^{3/4}\log^3(2n)                               \tag{15}
$$
with a constant independent of $d,b$. The exceptional probability
must be small even compared with the tail for a fixed shift.

### Visits and waits

Except with probability $O(n^{-3})$, through date $n$ the maximum
of $|K_t|$ is $O(\sqrt{n\log(2n)})$, and each signed level $i\ne0$
accounts for at most
$$
        O\big(\sqrt n\log^2(2n)(1+v_q(|i|))\big)              \tag{16}
$$
dates. For the first bound use the exponential estimate of Section 4
at each date. For the second, the walk of independent signs continued
to move $n$ bounds the number of entries at every level. Its expected
visits at any level through step $n$ are $O(\sqrt n)$ uniformly over
starting points, by the maximal site mass in Section 5. By Markov's
inequality the chance of more than a sufficiently large multiple
of $\sqrt n$ visits is at most half. Restart after each such group
of visits, counting only later visits, to get a geometric tail.
A union over the $2n+1$ reachable levels bounds all visits by
$O(\sqrt n\log(2n))$ except with probability $O(n^{-3})$. At each
of the at most $n+1$ entries apply the wait bound from Section 2.
With the same order of exception every wait at level $i\ne0$ is
$O((1+v_q(|i|))\log(2n))$, proving (16).

Ties before absorption cost at most $t_0$ dates before $t_0$.
Thereafter their expected number is at most $C_0+C_3$ by (6)
restarted at $t_0$. Markov's inequality gives a further cost of
at most $n^{3/4}$ except with probability $O(n^{-3/4})$.

### Blocks at large gaps

Fix an integer $\beta\ge6/s$. By the offset moment in Section 3,
except with probability $O(n^{-3})$ both $|U_w|$ are at most
$n^\beta$ at every date through $n$. Also, at every date
$t\ge C_5(d+\log(2n))$ through $n$, both counts $J_t$ are at
least $pt/2$ and $g=|K_t|\le pt/2$ except on another event of
this order. Indeed each count separately is binomial with parameters
$t,p$. Use Section 4 to bound deviations above $pt/8$ in absolute
value from $pt$, and take $C_5$ large enough that $d\le pt/4$
and the sum of the tail bounds is $O(n^{-3})$. In particular
$m^g\le\ell^t$ by the drift hypothesis.

Fix one such $t$, both counts, and the order. Impose the above
restrictions **only at this date**. The possible intercepts $I$
lie in an interval of length at most $2n^\beta(1+m^g)$.
Indeed in $V-m^g W$ the terms in $x$ cancel, the contribution
of $b$ is fixed, and the two offsets are bounded. The interval
may be arbitrarily far from zero.

For any $I=i$, choose an integer lift of $x$ modulo $\ell^t$.
Both sites are then integers and the actual upper count $J_t$
is at least $g$, even without the initial adjustment. Hence
$$
            P_{\rm upper}\equiv\ell^t i\pmod{m^g}.
$$
Its modulus is at most $\ell^t n^\beta$, so there are at most
$1+2\ell^t n^\beta/m^g$ possible numerators. Each determines
an upper word, of marginal probability $\ell^{-t}$ by Section 1.
It follows that the probability of $I=i$ **together with** the
fixed counts, order, and restrictions is at most
$$
                         3n^\beta/m^g.                      \tag{17}
$$
No uniformity conditional on the counts is needed.

Fix $0<c_*<\min(1/2,\log m/(2\log\ell))$. For
$g\ge C_6\log(2n)$ use blocks of $k=\lfloor c_*g\rfloor$ steps.
A block is bad if its move count differs from $\lambda k$ by
more than $C_7\sqrt{k\log(2n)}$. For each integer intercept $i$
define the probability of a bad block from $W$ Haar and
$V=m^gW+i$. At an actual prefix this is the conditional probability
by Section 1. Average over any $m^g$ consecutive intercepts. For
each $W$ the upper residue modulo $\ell^k$ is then within
$\ell^k/m^g\le m^{-g/2}$ in total variation of uniform, by counting
complete periods and the remainder. Thus the two words are within
this error of two independent uniform words. For independent words
each step moves just when exactly one site has residue zero, giving
independent Bernoulli variables of mean $\lambda=2p(1-p)$. The
average probability of a bad block is therefore at most
$$
              2(2n)^{-C_7^2/2}+m^{-g/2}
$$
by the bounded-variable estimate of Section 4.

Cover the interval for $I$ by $O(n^\beta)$ intervals of $m^g$
consecutive integers. Use (17) and the nonnegativity of the bad
block probabilities, including those at infeasible intercepts.
The joint probability for this date, count pair, and order is at
most $O(n^{2\beta})$ times the last display. There are $O(n^3)$
choices of date, count pair, and order. Take $C_6,C_7$ so the
two exponents of decay exceed $2\beta+8$. Except with probability
$O(n^{-3})$ all eligible full blocks are good at once.

### Summing the errors

Scan through $n\wedge\tau$, allowing the first
$\lceil C_5(d+\log(2n))\rceil$ dates at unit cost. At gaps below
$C_6\log(2n)$ take one step. Ties have already been bounded, and
by (16) and summation of valuations the small nonzero gaps cost
$O(\sqrt n\log^3(2n))$ altogether. At larger gaps take a full block
when possible. A final partial block costs $O(\sqrt{n\log(2n)})$.
A full block has length comparable to its starting gap and at
most half that gap. It cannot reach zero and all levels on it are
comparable in modulus to the starting gap. Spread its error over
its dates at cost $O(\sqrt{\log(2n)/|K_t|})$ per date.
Let $H_*=O(\sqrt{n\log(2n)})$ bound the maximum gap. By (16)
the total error $E$ from full blocks satisfies
$$
 E\ll \sqrt n\log^{5/2}(2n)
     \sum_{g=1}^{H_*}\frac{1+v_q(g)}{\sqrt g}
 \ll n^{3/4}\log^{11/4}(2n).
$$
The second inequality follows by partial summation from the
linear bound for the sum of valuations. This proves (15).

## 7. From the last departure to the relative law

Take $t_0\le\lambda n/64$. This holds if
$\log(2+H_0)\le\delta n$ with $\delta>0$ sufficiently small
depending only on the map. Write
$$
 P=\min(1,\psi/\sqrt n),\qquad
 \epsilon_n=n^{-1/4}\log^3(2n)+t_0/n,\qquad
 f_w(z)=\operatorname{erf}(z/\sqrt{2w}).
$$
We show that the survival probability is
$f_{\lambda n}(\psi)+O(P\epsilon_n)$.

If $d>4\sqrt{n\log(2n)}$, a tie by $n$ requires a downward
deviation of at least $d$ at some date at most $n$. By Section 4
the probability is at most $n\exp(-d^2/(2n))$. The Gaussian
complement $1-f_{\lambda n}(\psi)$ is also $O(n^{-7})$, since
$\psi\ge d$ and $\lambda\le1$. This proves the estimate in this
range.

Otherwise use (15) and put
$$
 v_-=\lfloor\lambda n-E_n\rfloor-1,\qquad
 v_+=\lceil\lambda n+E_n\rceil .
$$
Off the exceptional event, survival implies $M\ge Q_n>v_-$,
while absorption by $n$ gives $M=Q_n\le v_+$. Thus
$$
 \Pr(M>v_+)-O(n^{-3/4})\le\Pr(\tau>n)
 \le\Pr(M>v_-)+O(n^{-3/4}).                                 \tag{18}
$$
Both thresholds $v$ lie in $[\lambda n/2,2\lambda n]$ for large
$n$. In particular $v/2\ge4t_0$. For either $v$, average (13)
over the integers $w$ in each of $[v-h,v]$ and $[v,v+h]$, with
$h=\lfloor v^{3/4}\rfloor$. The tail at $v$ lies between these
averages by monotonicity. In both windows $w\asymp n$ and
$|w-\lambda n|\ll n\epsilon_n$.

### Initial avoidance

Uniformly over these windows,
$$
 h_d(w)=f_w(d)+O\big(\min(1,d/\sqrt n)n^{-1/2}\big).           \tag{19}
$$
For $d=0$ both sides vanish apart from the error. For $d>0$
use (14). On the $d$ sites of the correct parity, the mass at
$j$ is
$$
 \frac{2}{\sqrt{2\pi w}}\exp(-j^2/(2w))
 \big(1+O(\log^2(2n)/n)\big).
$$
Indeed start at the central mass of Section 5. For $j\ge0$
of the correct parity the log ratio of the masses at $j+2$
and $j$ is
$$
 \log\frac{w+1-(j+1)}{w+1+(j+1)}
 =-\frac{2(j+1)}{w+1}+O((j+1)^3/w^3).
$$
Sum from the center and use symmetry. Replacing $w+1$ by $w$
in the exponent and summing the remainders costs
$O((1+d^2)/w^2+d^4/w^3+1/w)=O(\log^2(2n)/n)$ in the log.
For the integral over $[-d,d]$, these sites are midpoints or
right endpoints of $d$ intervals of length two. The normal
density has derivative $O(1/n)$ and total variation
$O(1/\sqrt n)$, giving quadrature error $O(d/n)$ and
$O(1/\sqrt n)$, respectively. This proves (19).
Differentiating $f_w(d)$ in $w$ gives absolute derivative
$O(\min(1,d/\sqrt n)/n)$ here, so replacing $w$ by $\lambda n$
costs $O(P\epsilon_n)$.

### Departures from zero

Put $a_n=\sqrt{2/(\pi\lambda n)}$. For $j>v/2$ the total weight
$u_j$ is $O(P)$ by (11) and (12). The average of $b_{w-j}$ in
either window is $O(h^{-1/2})$, since any $h+1$ consecutive
kernel values sum to $O(\sqrt h)$, including negative indices.
Thus these indices cost $O(P\epsilon_n)$ even if the kernel is
replaced by $a_n$. This averaging allows the departure weights
to concentrate near the threshold.

For $j\le v/2$ the central estimate in Section 5 gives
$$
           b_{w-j}=a_n+O\big(n^{-1/2}(\epsilon_n+j/n)\big).
$$
When $d\le\sqrt n$, (8) gives $\psi\ll\sqrt n$, so
$P\asymp\psi/\sqrt n$. Summing (12) with (11) from $4t_0$
onwards gives
$$
           \sum_{j\le v/2}j u_j\ll t_0 A+\psi\sqrt n .
$$
As $A\le\psi$, the kernel replacement in the weighted sum costs
$O(P\epsilon_n)$. The whole convolution therefore contributes
$A a_n+O(P\epsilon_n)$. Now
$f'_{\lambda n}(z)=a_n\exp(-z^2/(2\lambda n))$, so
$$
 |f_{\lambda n}(\psi)-f_{\lambda n}(d)-A a_n|
      \ll A\psi^2/n^{3/2}\ll P\epsilon_n .
$$
For the last inequality use $A\psi=Ad+A^2\ll1+d+t_0$ by (8),
since $d\sqrt{t_0}\exp(-d^2/(4t_0))\ll t_0$.

When $d>\sqrt n$ we have $P=1$. The terms $j\le v/2$ and the
change from $d$ to $\psi$ in $f_{\lambda n}$ each cost
$O(A/\sqrt n)=O(n^{-1/2}+t_0/n)$ by (8), using
$\sqrt y\exp(-1/(4y))\ll y$ at $y=t_0/n$.

Both averages now give $f_{\lambda n}(\psi)+O(P\epsilon_n)$.
This estimate passes to the thresholds and then through (18)
since $P\gg n^{-1/2}$. As $f_{\lambda n}(\psi)\asymp P$, this
proves the relative estimate. For fixed parameters its leading
term is $a_n\psi$ with error $O_{d,b}(n^{-3/2})$ from the
Taylor expansion alone. Since $\lambda=2(\ell-1)/\ell^2$,
combining the errors gives the fixed-parameter formula.
