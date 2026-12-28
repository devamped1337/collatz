---
name: theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof
desc: |
  Dyadic differences, the first nonnegative rival label, exact
  finite row comparisons, a five-row phase test and families
  obtained by appending gap one.
tags: []
sources: []
created: 2026-12-26T02:28:46Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|the two inverse comparisons]].

## 1. Inverse paths and offsets

Every unit has a unit predecessor $(2^g y-1)/3$ with $1\le g\le4$.
Take the first integral choice and add two to the gap if it
gives a multiple of three. A positive odd multiple of three has
no parent. For $S^d x=y$, let $s_j$ be the duration of the last
$j$ returns. Expansion gives
$$
 y-3^d x2^{-H_d(x)}
   =\sum_{j=1}^d 3^{j-1}2^{-s_j}\le(3/2)^d-1.                  \tag{1}
$$
Maximizing this offset minimizes cost. For a fixed last gap $g$
it is $2^{-g}(1+3M)$ with $M$ the preceding offset. By (1) only
finitely many last gaps can match or beat a given positive offset.
Induction on depth gives attainment in either domain, starting
with the sole depth-zero path. Equality of normalized costs forces
both odd sources and both durations to agree.

## 2. The cost winner's duration

Take $w_i=w(n-i)$, $b_i=h_n-h_{n-i}$, $B_i=2^{b_i}$,
$F_i=B_iw_i$ and $t_i=F_{i+1}-3F_i$. Comparison with $Sw_i$
gives $t_i\le B_i$. Equality means $w_{i+1}=Sw_i$ with
$b_{i+1}=b_i+g(w_i)$, called a direct step. For a unit table
a unit parent of $w_{i+1}$ at gap $g$ gives
$3F_i\le F_{i+1}-2^{b_{i+1}-g}$. Hence $t_i>0$ in this
case, and a nonnegative label increment gives a direct step
by integrality of $t_i/B_i$. We allow negative labels.

At positive remaining depth the first gap of a cost winner
is the smallest allowed to its own first image by (1).
It is at most two over odds and at most four over units.
A gap at least three in the unit case forces $w_i\equiv1\bmod3$,
since $(w_i-1)/4$ is then a nonunit.

For any odd source $v$ reaching $y$ in $n$ returns set
$$
 x_i=S^iv,\quad a_i=h_n-H_n(v)+H_i(v),\quad
 A_i=2^{a_i},\qquad E_i=A_i(x_i+1)-F_i .
$$
Then $E_n=B_n$ and
$$
 E_{i+1}=3E_i-t_i+A_{i+1}-2A_i\ge3E_i-B_i.                  \tag{2}
$$
Assume $R_h\le3/2$ and put $C_i=2^{\lfloor3i/2\rfloor}$.
Since $B_i\le C_i$, summing by periods of two gives
$$
 E_i<\sum_{j\ge i} C_j3^{i-j-1}
  =\begin{cases}5C_i&i\text{ even},\\7C_i&i\text{ odd}.\end{cases}
$$
The bound is strict already at $n$.

### A short integer calculation

Whenever $a_i\ge i+1$, the following bounds $E_i\le L_i$
hold for $1\le i\le11$.
$$
 (L_1,\ldots,L_{11})=
 (10,28,80,240,704,2048,6144,18432,53248,155648,450560).
$$
Use $L_{12}=1310720$ strictly by the series. The condition on
$a_i$ persists forward. Any earlier terminal meets its own bound.

For a backward step put $X=2^{i+2}$, $d=\gcd(X,L_i)$ and
$\delta=3L_i-L_{i+1}\ge0$. A positive excess $E_i-L_i$
is at least $\min(d,B_i)$ since $X$ divides $A_i(x_i+1)$.
Here divisibility by a dyadic power means an integral quotient.
By (2), $B_i\le d$ is impossible and we need
$$
 3d+\delta\le B_i\le C_i,\qquad
 3E_i-B_i\le L_{i+1},\qquad
 \min(X,2B_i)\mid E_i+B_i ,
$$
with the lower bound on $B_i$ and the upper bound on
$3E_i-B_i$ strict at 11. For each such power $B_i$ try
integers $L_i<E_i\le(L_{i+1}+B_i)/3$. This leaves only
$(i,B_i,E_i)=(4,64,256),(10,32768,159744)$.

In both cases $B_i\ge X$ and $(E_i+B_i)/X$ is odd. Hence
$A_i=X/2$ and $x_i\equiv1\bmod4$. The extra term
$A_{i+1}-2A_i$ in (2) is at least $X$. At four this gives
$E_5\ge768$. At ten it forces $E_{11}=450560$ and
$a_{11}\ge13$. This cannot be terminal. Then (2) and the
strict row 12 require $B_{11}>40960$, so $16384$ divides
$E_{11}$, false. This proves all the bounds.

If $a_i\ge i+2$, decrease the indices of that suffix by two
and divide $A,B,F,t,E$ by eight. The recurrence, parity and
cap are preserved. Thus $E_i\le8L_{i-2}$ at $3\le i\le13$,
in particular $80,224,640$ at three through five.

### The first gap

Suppose a unit winner $w=w_0$ in a unit table has first gap
at least three. Use $v=w$. Since $b_1\le1$ we have $0<t_0<1$.
Then $E_1=2^{g(w)}+1-t_0<14$ gives $g(w)=3$ and
$8<E_1<9$. Now $a_i\ge i+2$ from row one.

In the calculation below the congruence is always
$E_i\equiv-B_i\bmod\min(2A_i,2B_i)$. It gives
$E_1\ge8+B_1$, so $24+A_2-16<E_2<40$. Hence $A_2=16$
and $t_1>0$ gives $E_2<27$. This excludes $B_2=8$.
Thus $E_2\ge24+B_2$, giving
$$
 72+A_3-32<E_3\le80 .
$$
This forces $A_3=32$. No odd multiple of eight lies in
$(72,80]$, excluding $B_3=8$. If $B_3=16$ then $E_3=80$
and the step into three is direct. Its gap is at most four,
so $b_2\ge0$ and $3E_2=80+B_2\ge81$, impossible.

Thus $B_3\le4$, $E_3\ge72+B_3$, and
$216+A_4-64<E_4\le224$. We get $A_4=64$. If $B_4\le8$
then $E_4\ge216+B_4$ gives $E_5>648$ against 640. The
congruence excludes $B_4=16,64$, leaving $B_4=32,E_4=224$.
No terminal through four was possible, since the lower bounds
exceed the respective $C_i$.

The direct step into four now gives $1\le b_3\le2$. Since
$3E_3=224+B_3$ with integral $E_3$, we have $B_3=4,E_3=76$.
The actual gaps $3,1,1$ give $A_3(x_3+1)=27(w+3)$, hence
$76\equiv-4w_3\bmod3$. This says $w_3\equiv2$, whereas its
direct gap three requires $w_3\equiv1$. Thus $g(w)\le2$
in either table.

### Shorter sources and ties

In a unit test, a cheaper odd nonunit $v$ would give the
unit $4v+1$ with the same first image and two more shortcuts.
Thus $0<w-2^{a_0}v\le2^{a_0-2}$. The difference is a multiple
of $\min(1,2^{a_0})$, forcing $a_0\ge2$. Then
$3\cdot2^{a_0-2}\le E_0<5$ forces $a_0=2$, $w=4v+1$,
contrary to $g(w)\le2$. Thus $w$ wins on cost over all odds.

A shorter odd source has $2^{a_0}v-w\ge1$ by cost optimality.
Since $E_0<5$ this forces $a_0=1$ and $w=2v-1$.
Hence $w\equiv1\bmod4$, so $w\equiv1\bmod8$ by the gap bound.
Then $g(v)\ge2$, giving $E_1\ge12>10$.

An equal-duration rival must be $v=w+2$ by $E_0<5$.
If $w\equiv1\bmod4$, then again $w\equiv1\bmod8$.
Thus $g(v)=1$ and $g(Sv)\ge2$. The first step cannot be
direct, so $E_1=9-t_0>8$. The congruence gives
$E_1\ge8+B_1$. This cannot be terminal. Now $a_2\ge3$
and $E_2>28$, impossible.

Otherwise $g(w)=1$ and $g(v)\ge2$. We have
$$
 10\ge E_1=7+2^{g(v)}-t_0\ge10,\qquad
 28\ge E_2\ge30-2,\qquad 80\ge E_3\ge84-4.
$$
In turn these force $a_i=2,3,4$ and $B_i=2,4,16$ at
$i=1,2,3$ with all three steps direct. Indeed each equality
forces the next gap and the congruence recovers $B_i$ as
the exact power of two dividing $E_i$ when $2A_i$ does
not divide it. Each lower bound excludes a terminal.
For strict $R_h<3/2$ replace $C_i$ at positive indices by
$2^{\lfloor(3i-1)/2\rfloor}$. The same series then gives
$E_3<80$. This proves test (3).

For an exact test at equality take $g(w)=1$ and a direct
first step. Write $u=Sw$. A unit $z$ with $S^{n-1}z=y$
and $a=h_n-H_{n-1}(z)\ge2$ satisfies
$$
 0<2^a z-2u,\qquad 2^a z-2u+2^a\le10 .
$$
The first bound is cost optimality at row one, the second
is the same suffix calculation beginning there. The difference
is two modulo four. Thus $z=(u+1)/4$ if $a=3$, and
$z=(u+1)/2$ or $(u+3)/2$ if $a=2$. As $u\equiv2\bmod3$
only the last can be a unit. For that choice $3(w+2)+1=4z$.
This proves the criterion for a second odd source in both
directions, since an actual tie supplies the unit $z=S(w+2)$.
In the unit test also check $3\nmid w+2$.

## 3. A common calculation for shortest paths

Let $D=m_n$, take any shortest $v$ and suppose $w$ is cheaper.
For a tie for shortest we can take the larger source as $v$.
When using the unit test we may allow any odd rival. Indeed
the caps used below give $D-m_{n-1}\le1$, and removing the
first return of any rival leaves an admissible unit suffix.
Thus $\ell=H_n(w)-D\ge0$ in every case.

Write $x_i=S^iv$, $z_i=S^iw$,
$P_i=H_i(v)$, $Q_i=H_i(w)-\ell$ and
$A_i=2^{P_i}x_i-2^{Q_i}z_i$. Then
$$
 A_{i+1}=3A_i+2^{P_i}-2^{Q_i},\qquad A_n=0.                 \tag{3}
$$
Both labels increase by at least one. For $i>0$ both sites
are units, so $P_i,Q_i\le D-m_{n-i}$. Put $f_0=0$ and bound
$D-m_{n-i}$ by $f_i=\lfloor(ai-1)/b\rfloor$ for strict
slope $a/b$, or $\lfloor ai/b\rfloor$ for weak slope.
In the $23/16$ test use $f_7=9$. Under an excess bound $E_*$,
also take the minimum with $i+E_*$. Each cap still increases
by at least one.

For horizon $N\ge n$, possibly infinite, put
$$
 B_i=\sum_{t=i}^{N-1} 2^{f_t}3^{i-t-1},\qquad
 W_i=1-(2/3)^{N-i},
$$
where $W_i=1$ for the infinite horizon. Necessarily
$$
 W_i2^{Q_i}-B_i\le A_i\le B_i-W_i2^{P_i}.                    \tag{4}
$$
Indeed expand backwards from $A_n=0$, using
$P_{i+j}\ge P_i+j$ and $Q_{i+j}\le f_{i+j}$ for the upper
bound. Further terms of that bound beyond the actual terminal
are nonnegative. Interchanging paths gives the other side.
For infinite horizons a tail with $f_{i+b}=f_i+a$ sums in
blocks of ratio $2^a/3^b<1$. In all cases $3B_i=2^{f_i}+B_{i+1}$.

## 4. Entering the integer grid

For every row test in Section 5 one has $B_0-W_0<2$. Thus
$\ell=0$ is impossible since $A_0$ would be a positive even
integer. In particular the shortest source is unique under
$R_m\le16/11$, before any cost comparison with longer paths.

For $\ell>0$ let $k$ be the first index with $Q_k\ge0$.
It exists since $Q_n=D$. Write $w=2^\ell v-m$ with $m>0$
odd. Over the first $\ell$ shortcut steps $w$ and $-m$ have
the same parities. Indeed their difference starts divisible
by $2^\ell$ and each step loses at most one factor of two.
There are exactly $k$ odd departures since
$H_{k-1}(w)<\ell\le H_k(w)$. The last of the $\ell$ steps
can be inside a gap. Thus
$$
 2^{Q_k} z_k=T^\ell w=3^k v-u,\qquad u=-T^\ell(-m)\ge1.
$$
Negative integers stay negative and the first odd step removes
divisibility by three, so $3\nmid u$. On the other path
$$
 2^{P_k}x_k=3^k v+\sum_{r=0}^{k-1}3^{k-1-r}2^{P_r}.
$$
Consequently
$$
 A_k\ge3^k-2^k+1,\qquad
 P_k=k\ \Longrightarrow\ A_k\not\equiv2^{k-1}\pmod3.         \tag{5}
$$
The congruence uses $P_{k-1}=k-1$ in this case.

At any $i\ge k$, oddness imposes
$$
 A_i\equiv2^{P_i}-2^{Q_i}\pmod{2^{1+\min(P_i,Q_i)}}.        \tag{6}
$$
No entry is possible at $i\ge1$ once
$3^i+1-(1-W_i)2^i>B_i$, by (4) and (5). This persists at
later rows because the left side becomes three times itself
minus two and $B_{i+1}=3B_i-2^{f_i}$ with $2^{f_i}\ge2$.

## 5. Exact finite eliminations

At every possible entry date $i>0$ include the integers
$p=P_i\in[i,f_i]$, $q=Q_i\in[0,f_i]$ and $A_i$ satisfying
(4), (5), (6). For continuation compute $A_{i+1}$ by (3)
**before** increasing either label. Try all $p'>p$, $q'>q$
up to $f_{i+1}$ satisfying (4), (6) at the new row. Check
for zero difference at every row, including the last one.

Retain also $z_i\bmod3$,
initially either $1$ or $2$. Determine
$$
 z_{i+1}\equiv (3z_i+1)2^{q-q'}\pmod9.
$$
If $q'>f_i+1$, discard residues $2,8$. Indeed such a residue
would give a unit predecessor $(2z_{i+1}-1)/3$ of gap one with
label $q'-1>f_i$. Its suffix contradicts the duration cap.
Store the residue modulo three for the next step.

In the $16/11$ test also exclude $(P_8,Q_8,A_8)=(8,11,6400)$
on **every** route to row eight. The first eight gaps of $v$
would be one. Hence
$$
 2^{11}z_8=3^8 v+3^8-2^8-6400=3^8v-95,\qquad
 z_8\equiv17\pmod{27}.
$$
Writing $z_8=17+27u$, the two successive parents of gap one
are $11+18u$ and $7+12u$, both units. The latter has label
$11-2=9$ at six, exceeding $f_6=8$.

The [[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_index|comparison]] uses the following
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/_index|finite computations]].
The two $23/16$ columns of hypotheses always include the seventh
condition. In the last row of the table only, discard
$(P_4,Q_4,A_4)=(4,4,64)$ when it occurs.

| Bound | Horizon | Last date | Largest row | Final size |
|---|---|---:|---:|---:|
| $R_m<10/7$ | infinite | 18 | 213 | 0 |
| $R_m\le10/7$ | 28 | 28 | 278 | 0 |
| $R_m<23/16$ | infinite | 29 | 659 | 0 |
| $R_m\le23/16$ | 35 | 35 | 434 | 0 |
| $R_m\le10/7$, $E\le11$ | infinite | 39 | 338 | 23 |
| $R_m\le23/16$, $E\le14$ | infinite | 39 | 518 | 9 |
| $R_m\le16/11$, with discard | infinite | 32 | 46862 | 17 |

There is no zero difference in any calculation. The first four
end with no state and no possible later entry. For the next
two the state set at 39 equals that at 38 under
$(p,q,A,z)\mapsto(p+1,q+1,2A,z)$. For the last it equals
the set at 21 after adding 16 to both labels and multiplying
$A$ by $2^{16}$. This last equality compares dates 32 and 21.
In each repeat no new entries are possible from its first date.
The caps and $B_i$ transform by the same shifts and scalings,
respectively, at **all** later dates by their formulas. The
transition, congruence, residue rule where used and zero test
commute with these transformations. Hence the repeats rule out
contact forever. Since $A_n=0$ would be necessary, this proves
tests (1), (2) and the necessity of the discarded state for
any cost loss under $R_m\le16/11$.

## 6. A single rival suffices

At that state $v$ has four initial gaps one, so
$v\equiv-1\pmod{32}$ and $16z_4=81v+1$. It cannot be a
first entry at four by (5). Hence $0\le Q_3\le3$ and
$$
 81v+1=2^{Q_3}(3z_3+1).
$$
Reduction modulo three forces $Q_3$ even. The choice zero
would give $z_3=27v$, impossible after an odd return.
Thus $Q_3=2$ and $z_3=(27v-1)/4$. The remaining path must
take $D-2$ shortcuts. This proves necessity.

Conversely suppose the stated path from $z_3$ exists. For
three reverse gaps $a,b,c$ from $z_3$, with source $w$, the
gain in units of $2^{-D}$ is
$$
 v-2^{D-H_n(w)}w=
 \frac{1+4\cdot2^{-a}+12\cdot2^{-a-b}+36\cdot2^{-a-b-c}}{27}.
$$
The first gap is odd. For $a\ge3$ the gain is at most $1/8$.
For $a=1$ the next site is $(9v-1)/2$, so $b$ is even.
For $b\ge4$ the gain is at most
$(3+12/32+36/64)/27<3/16$. With $a,b=1,2$ the second
parent is $6v-1$ and $c$ is odd. Choose $c=1$ if allowed,
otherwise $3$. This gives $4v-1$ of duration $D+2$ or
$16v-3$ of duration $D+4$, with gains $1/4$ or $3/16$.
Every improving rival had to use the same $z_3$ at label
two, so the comparison covers the optimum.

## 7. Exact endpoint witnesses

The table gives the base depth $d$, shortest excess $e$,
one shortest source $v$, the terminal $y$ and a cutoff $L$.

| Test | $d$ | $e$ | $v$ | $y$ | $L$ |
|---|---:|---:|---:|---:|---:|
| (1) | 29 | 12 | 742961212415 | 23187434806271 | 9 |
| (2) | 36 | 15 | 2411832170102783 | 160761657305895563 | 13 |
| (3) | 35 | 17 | 11061159259531943 | 122881013884355195 | 19 |

For any integer $t\ge0$ choose an integer $a\ge0$ so
$Y=y+2\cdot3^{d+1}a$ satisfies $2^{t+1}\mid Y+1$.
There are infinitely many choices by coprimality. Append $t$
gaps one to reach $Y_t=3^t(Y+1)/2^t-1$. The source becomes
$V=v+2^{d+e+1}3a$. More generally a reverse path of length
$r$ and duration $h$ changes its source by $2^h\Delta/3^r$
under a shift $\Delta$ of the target. Integer legality through
$r$ and final unit status agree for positive odd targets equal
modulo $3^{r+1}$. Each intermediate inverse of a positive odd
integer, when integral, is again positive odd. Cost order at
fixed depth depends only on the gaps by (1). For fixed $t$
all the choices of $a$ give the same inverse comparisons through
$d+t$, since the targets agree modulo $3^{d+t+1}$.

For $t=0,L$ enumerate all reverse paths of excess at most $e$
to every depth through $d+t$. At a unit $x$ take gaps starting
at $3-(x\bmod3)$ in steps of two, charging $g-1$ each time.
A multiple of three may end a path and cannot continue it.
Record both domains. Omitted paths at depth $d+t-i$ have
duration greater than $d+t+e-i$. They cannot affect the shortest
list at full depth or attain any of the slopes above one.
The calculation gives only $V$ at full depth for (1), (2),
and $V,V+2$ for (3), all at excess $e$ and all units.
In (1), (2) the unit $4V-1$ reaches the target with two more
shortcuts. The two duration slopes are $10/7$, $23/16$
respectively, in both domains, with the seventh condition in (2).

In (3) every suffix from $V$ minimizes cost even over all odds.
Here is the finite check for unrestricted shortcut duration.
For a proposed source $v'$ of duration $h'$ set $s=2^{h'}$.
At a reverse node $x$ of elapsed duration $H$ with $k$ returns
still required, use the integer
$$
 M=sx-v'3^k2^H.
$$
At $k=0$ a negative value is exactly a cheaper source. With
$k>0$ and $x$ a unit, $M\le0$ guarantees improvement because
a continuation exists and has positive offset. For $M>0$ the
child at gap $g$ has margin $(2^gM-s)/3$. By (1), to allow
strict improvement this must be less than
$s((3/2)^{k-1}-1)$. This increasing test cuts off the entire
remaining list of gaps. It proves the stated suffix optimality
for $t=0,L$. Thus $h_{d+t}-h_{d+t-i}=H_i(V)$, whose maximum
ratio to $i$ is $3/2$. The final base gap is one.

## 8. Extending the witnesses

For $t<L$ any better or additional shortest path would extend
to such a path at $L$, using a lift satisfying the stronger
binary divisibility. The same is true of a violating suffix,
including a cheaper suffix in (3). The base comparisons attaining
equality persist by appending the same ones to their paths.

For $t>L$ we have $Y_t\equiv-1\bmod3^t$. From $-1$ enumerate
the same reverse tree but omit the initial gap-one loop.
For budgets $12,15,20$ the maximum lengths, including the first
edge, are $9,13,19$ respectively. The next layer is empty.
Each reverse step needs just one trit for integrality.
Consequently a path of length greater than $L$ within the
indicated budget must start in reverse with gap one, or its first
$L+1$ steps would be legal from $-1$. Removing this edge
reduces to $t-1$. This handles the full shortest lists. A
violation of a duration slope $\rho$ in (1), (2) would require
$i<e/(\rho-1)\le d$, so its suffix also has length above $L$.
The same holds at $i=7$ in (2).

Finally in (3) a suffix within the appended part attains the
maximum offset in (1). A suffix with $m\in[1,35]$ original
gaps and $t\ge20$ appended ones has offset plus one at least
$(3/2)^{t+1}$ because of the last original gap. A reverse
competitor beginning with gap greater than one must spend at
least 21 excess units in its first 20 edges by the budget-20
test. Splitting (1) after 19 terms, its offset plus one is at most
$$
 (3/2)^{19}+2^{-21}(3/2)^{m+t}
 \le (3/2)^t\left(2/3+2^{-21}(3/2)^{35}\right)<(3/2)^{t+1}.
$$
A competitor beginning with gap one reduces to the preceding
case $t-1$. This completes the induction for all three families.

## 9. Sharpness of the three-return rule

Let $t\ge0$ be integral, $n=43+11t$, $D=62+16t$ and
$L=24+11t$. Use forward gaps given by the digits below,
repeating the middle word $t$ times.

| Start | Prefix | Repeat | End |
|---|---|---|---|
| $v$ | 1111111111112114111 | 21112114111 | 211411122111211211211513 |
| $4v-3$ | 2121212122121212121 | 12121212121 | 212121121212112112122121 |

The first word and odd terminal prescribe one odd class
modulo $2^{D+1}$ by reversing each gap, dividing by three
modulo the enlarged power of two. Choose any positive $v$ in
that class prime to three. Then $4v-3$ is also a unit.
Use labels $P_i,Q_i$ from the two rows, starting at $0,-2$.
Equation (3) starts with $A_0=3/4$. At 19 we get
$(P,Q,A/2^P)=(23,27,57)$. The repeat adds 16 to both labels
and keeps the last coordinate. The end gives $(D,D,0)$.
Thus the second formal path ends at the same positive odd
integer $y$. Every intermediate site is integral because its
denominator divides a power of two, while the remaining
multiplier has odd numerator and the last value is integral.
Reversing from $y$ then shows all sites positive odd, proving
the indicated gaps. The second source saves $3/4$ in units
of $2^{-D}$.

Put $r_i=\lfloor16i/11\rfloor$ and
$f_i=r_i+\mathbf1_{\{L,L+11\}}(i)$ for all $i\ge0$.
Up to $n$, this is $\lfloor(16L+1)i/(11L)\rfloor$ since
$n<2L$ and $16i\equiv10\bmod11$ just when $i\equiv2\bmod11$.
Both labels fit, with $11Q_L=16L+1$. The repeat starts in
the same residue class each time, and both exceptions occur
in the final word.

To prove the cap on **all** paths take any odd suffix at
date $i$, meaning a path from there of length $n-i$ into $y$.
Give it label $q=D$ minus its remaining duration. If the cap
is violated take the last violation along this suffix.
The cap increases by one or two, the label by at least one,
and at the terminal both are $D$. Thus at this violation
$q=f_i+1$, $f_{i+1}=f_i+2$, and the next gap is one.
The signed difference $d=2^{P_i}x_i-2^q z_i$ from the first
row is an odd multiple of $2^{P_i}$.

For $B_i$ computed from $f$ out to infinity as in Section 3,
we have $B_i\le11\cdot2^{r_i}$ by doubling the sum for $r$
and checking one period. At all dates after the last
violation, (4) gives
$$
 d+2^{P_i}\le11\cdot2^{r_i},\qquad
 2^q-d\le11\cdot2^{r_i}.
$$
At the violation, the excess in the first term of the sum
is $2^{f_i}/3$. Thus $|d|\le12\cdot2^{r_i}$ there.

This gives a finite exclusion. At every permitted violation
insert all the indicated odd multiples within that radius
and $q=f_i+1$. For both new and surviving pairs propagate
$e=3d+2^{P_i}-2^q$, using every $q<s\le f_{i+1}$ with
$$
 e\equiv2^{P_{i+1}}-2^s\bmod 2^{1+\min(P_{i+1},s)}.
$$
Keep $(s,e)$ if the two bounds after the violation hold.
These are necessary by oddness and the backwards sum.
At the boundary before the final word record the exact set
of $(q-P_i,d/2^{P_i})$ before fresh insertions.

For $t=0,1,2,3,4$ the sizes are $35,32,36,32,32$.
The last two **sets** agree. In each run the terminal
set excludes $(D,0)$ in unscaled coordinates. Both checks
are in the evidence. Each repeat sends a normalized set
to the next by the same rule, since the basic cap and
$P$ increase by 16 under translation by 11 and the two
exceptions stay at fixed positions in the final word.
The final word therefore uses the same normalized transitions
each time. This excludes a violation for every $t$.

In particular $m_n=D$ in both domains and
$R_m=(16L+1)/(11L)$. The shortest source is unique. Indeed
$R_m<3/2$ forces every shortest source to have first gap one,
so a difference of two such sources is divisible by four.
The weak $3/2$ cap in (4) has $B_0=5$, and its infinite upper
bound for equal durations is strict since the unused tail
has some positive terms. Thus the absolute difference is
less than four.

The first 16 gaps give $v\equiv40959\bmod 2^{17}$. Hence
$4v-1$ has first ten gaps $1,2,1,2,1,2,1,2,1,5$ of sum 18.
The proposed three-return condition would give this source
duration $D+2$ by Section 6, with label 16 at ten, exceeding
$f_{10}=14$. Thus the condition fails despite the cost loss.
This proves sharpness as $t$ tends to infinity.
