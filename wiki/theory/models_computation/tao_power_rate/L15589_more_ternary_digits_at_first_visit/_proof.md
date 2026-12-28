---
name: theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_proof
desc: |
  Two digit comparisons leave one entropy sum at a fixed
  gap count. The inverse construction can stop two blocks
  earlier and retain many distinct first-visit paths.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_proof

***

Use $\theta=\log_2 3$, $\nu=2-\theta$. An inverse gap $g\ge1$
takes $v$ to $(2^gv-1)/3$ when integral. On positive odd
integers this reverses one Syracuse step of $g+1$ ordinary
steps. Write
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|Counting]]
and
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|Routing]]
for the two arguments in L13795. All finite decimals are exact.
A unit is an integer prime to three. Its unit digit is its
residue modulo three.

## 1. Summing the extra digits

We vary the split in Counting §8. For independent gaps of law $2^{-g}$
let $H_r$ be their sum through $r$ and
$Y_r=\sum_{i=1}^r3^{i-1}2^{-H_i}$. Write $J_h(r)$ for the
expected value of $3\sum_i(\alpha_i-1/3)^2$, with $\alpha_i$
the probabilities of ternary digit $h$ of $Y_r$ given the
total and the lower $h-1$ digits. Put $F_b(l)=J_b(b-l)$.

For $b\ge10^6$ and $r=\lfloor.796b\rfloor$, Counting (21)
still gives
$$
       \tfrac12\sum_{h=1}^b J_h(r)\le A(b)=.75\ln b+14.5 .
$$
Indeed its entropy estimate through $\lceil H_r/\theta\rceil$
uses only $r\le b$ and $r$ large. The missing digits cost
at most $b\exp(-(2r-\theta b)^2/(4r))<1$ by the same
gap bound, since $2r-\theta b>.00699b$ and
$.00699^2b/3.2>\ln b$. Hence for integers $0\le l<v<b-r$, (20) gives
$$
                 F_b(l)\le\frac{A(b)}{b-r-v} F_v(l).
$$
As in (22), minimize $J_h(r)$ on $r+v<h\le b$, shorten
to $F_h(l)$ and split after $r$ gaps. The second factor
$F_{h-r}(l)$ is at most $F_v(l)$.

Take integers $d\ge d_0=31970000$ and $0\le e\le.00717d$.
Put $W=d/d_0$ and
$$
 b_1=\lfloor.188d\rfloor,\qquad b_2=\lfloor.0352d\rfloor,
 \qquad r_2=\lfloor.796b_2\rfloor .
$$
For $1\le l\le e$ apply the comparison first from $d+l$
to $b_1$, then from $b_1$ to $r_2+l$.
Indeed $r_2+e\le b_2$ since $.204b_2>.00717d$. The
denominators are at least $.016d$ and $.204b_1-b_2$,
with product above $.00005d^2$. At the last argument the
gap count is **the same** $r_2$ for every $l$, so the
sum of the last factors is at most $2A(b_2)$ by the entropy
estimate above. Thus
$$
 \sum_{l=1}^e J_{d+l}(d)
 \le \frac{2\cdot28\cdot27\cdot25\,W^{1/2}}{.00005d^2}.
 \tag{1}
$$
Here $A(d+l),A(b_1),A(b_2)$ are bounded by $28,27,25$
respectively times $W^{1/6}$, by substitution at $d_0$
with arguments $1.01d_0,.188d_0,.0352d_0$ and
$\ln W\le6(W^{1/6}-1)$.

For any prescribed class $a\bmod3^e$ let $P$ be the joint
density of $H_d$ and $Y_d+3^d2^{-H_d}a\bmod3^{d+e}$ against
counting measure on totals and uniform residues. Let $U$
keep the total and the low $d$ digits and randomize the
extra digits uniformly. Translation at fixed total does not
change the relative entropy. By the chain rule in Counting
§8, $\int P\ln(P/U)$ is at most (1). Consequently
$$
       \int(U/2-P)_+\le\tfrac23\int P\ln(P/U).
$$
Indeed $(1/2-x)_+\le(2/3)(x\ln x-x+1)$ for $x\ge0$.
Against $1/2-x$ the minimum difference is
$1/6-(2/3)\exp(-3/2)>0$.

## 2. Both clocks from a good residue

Use $\mathcal G\bmod3^{300000}$ from Counting (15).
Suppose $t$ in $\mathcal G$ is reached by $s\ge1$ inverse
gaps from $z$ with first predecessor off cycles and
$\ell=\log_2(t/z)>10s$. Set $n=\log_2(X/t)\ge2^{27}$.
For $0\le e\le n/512$ we count at least
$$
                  2^{-16} X/(t3^e)                              \tag{2}
$$
starts as in the statement whose first visit goes through
$t$ exactly $s$ Syracuse steps before $z$.

In Counting §9 choose $p=p_i$ with
$1.128p\le n/\nu<1.2539p$. This covers the range since
$p_0=270000$, $p_{i+1}/p_i\le1.111115$ and
$1.128\cdot1.111115<1.2539$. We have $p>2.5\cdot10^8$.
For every integer $n/\nu-.2\sqrt p\le j\le n/\nu$ use
$d=j-p$ and $h=\lfloor n+\theta j\rfloor$. Then
$$
 .1279p<d<.254p,\qquad d+e<.255p,\qquad e<.00717d .
$$
For the second inequality use $1.2539(1+.416/512)<1.255$.
For the third, with $u=n/(\nu p)$,
$e/d\le.416u/(512(u-1-.0001))$, largest at $u=1.128$.

In particular $d\ge d_0$ and $d>q_i=\lceil p/9\rceil$.
For $j$ gaps passing the prefix selection of Counting §5,
with $H_j=h$ and $Y_j\equiv t\bmod3^j$, the total weight
with $3^j2^{-h}$ per word is
$M_{i,d}(t,h)>.0065/\sqrt p$ by Counting (23) at $e=0$.
Now require $x=2^h(t-Y_j)/3^j\equiv a\bmod3^e$.
Use Counting §10 and (14), with the $.255p$ limit allowed
immediately after (14). The sum of weights $3^{j+e}2^{-h}$
over these words is at least
$$
 M_{i,d}(t,h)/2-.376\int(U/2-P)_+ > .0003/\sqrt p.
$$
Indeed at each prefix total $G$ the suffix total is $h-G$.
The required suffix congruence evaluates $P$ at that total
and the site after the prefix. Replacing $P$ by $U$ gives
$M_{i,d}(t,h)$ since only the low $d$ digits matter then.
Thus (14) at precision $d+e$ charges each total only once
in the loss from half this value.
Using $\sqrt p<15812\sqrt W$, the loss times $\sqrt p$ is
at most
$$
 .376\cdot15812\cdot\frac23
      \frac{2\cdot28\cdot27\cdot25}{.00005d_0^2 W}<.00294 .
$$

The real offset and integrality checks in Counting §10 apply
unchanged since $d<.254p$. They put the odd starts in
$(X/4,X)$. A repeat of $z$ would make the specified predecessor
periodic. Hence the visit is first, the length $j+s$ is
determined and the start determines the gaps. Each word
weighs at most $3^e2^{1-n}$ and there are at least $.19\sqrt p$
lengths, giving (2). If $E$ is the sum of the $s$ gaps then
$E\le\ell+2s$ by the inverse step formula. As in Counting §10,
$\nu(j+s)<m-2$ and $\nu(j+h+E+s)<3(m-2)$ by
$\nu j\le n$, $h\le n+\theta j$, $\ell>10s$ and $m=n+\ell$.
These are sufficient for both clocks.

## 3. Stopping the route earlier

Counting §6 gives a set $\mathcal A\bmod3^{300001}$ of
relative size above $\exp(-9.72)$ in each unit digit.
Every positive odd representative admits one inverse gap
of size at most $13122$ to $\mathcal G$. Use $\mathcal A$
as target in Routing §9. Stop after **82** blocks of row 10.
The precision $b$, total gap cost $D$ and scaled deficit
threshold are
$$
\begin{array}{c|r|r|r}
 & b & D & 10^8 d_*\\ \hline
 \text{through row 9} &4170808&2844735657&45960560413842\\
 \text{cut}&6891034&3557954785&121236758248397 .
\end{array}
$$
For a direct check from the first row put $a=10^8d_*$,
$N=\lceil(1.585b+20)/18\rceil$, $k=2+\lceil N/15\rceil$,
$r=k+4+\lceil1585k/34415\rceil$, and
$G=\lfloor42842(a-10000)/10^5\rfloor$. Increase $b,D,a$ by
$r,18N+4441+4r$ and
$\lfloor\max((G-39\cdot10^8)/36,(G-2100)/51)\rfloor$,
respectively. These are exactly Routing §§2 and 9 up to this cut.

In each unit digit fewer than $3^{b-1}\exp(-1212367)$
classes fail to reach $\mathcal A$ using the retained blocks
in reverse order. Otherwise the failure deficit at the cut
is below $d_*$. Routing §9 propagates this inequality down
to the junction, giving failure fraction at least
$\exp(-.678)$ where the marked fraction is also at least
$\exp(-.678)$. The two exceed one in sum. Every successful
route works for every positive odd representative, with
$b-300001$ inverse gaps by telescoping.

## 4. Retaining a common length

Start from $z$ with the two gaps of total $37$ in Routing
§11, choosing the first predecessor off cycles. At the
resulting positive odd unit apply Routing §10 with
$$
 M=\lfloor(b-1)\theta\rfloor=10922028,\quad
 R=9M,\quad L=M-1088=10920940 .
$$
For clarity, the estimates used there still hold at this cut.
With the probabilities of Routing (10), stop when
$S_j=\sum_{i=1}^j(g_i-\theta)$ first reaches $L$.
Discard any path that drops below $-1024$ first,
of total probability less than $.001$ by Routing §10.
The confined count through $R$ is
below $2^{M-4}$ since $R<2^{27}$, and its mass is at most
$2^{(.1(M-4)-.012R)/1.1}<.001$.

Group the upper crossings by length $j\le R$, total and unit
digit. There are at most $42R$ groups since $S_j<L+20$.
At fixed length and total the endpoints determine the paths
and lie in an interval of length at most $R2^{M-44}<3^b$,
using $S_i\ge-1024$ before crossing in the formula of
Routing §10. Each stopped path has probability at most
$(10^7/148050)2^{-.84L}$ by telescoping Routing (10).
Thus some group contains at least
$$
   \frac{.998\cdot148050}{42R\cdot10^7}2^{.84L}
                      > 2^{.84L-39}>2^{9173550}
$$
distinct classes. Fewer than $2^{9173549}$ fail by §3,
since $(b-1)\ln3-1212367<6358207<9173549\ln2$.

Choose one route and a final gap to $\mathcal G$ per success.
All resulting $t$ have the same remaining Syracuse length
$s=2+j+b-300001+1\le104889288$ to $z$. They are distinct
because $b-300001+1$ forward returns recover the grouped
endpoints. We have
$$
 10s<D-2s\le\log_2(t/z)
 <37+L+20+D-1.5849625(b-300001)+13122<F .
$$
Indeed an integral inverse gap multiplies by at least
$2^{g-2}$ and less than $2^g/3$. The upper bound uses the
crossing value $S_j$ directly.

Now $n=m-\log_2(t/z)>m-F$, so §2 applies for the stated
$X,e$. A first visit determines the site exactly $s$ returns
before it. Hence the starts counted in (2) are disjoint across
$t$. Their number exceeds $2^{9173549-16-F}X/(z3^e)$,
as required.
