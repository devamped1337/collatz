---
name: theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/_proof
desc: |
  Repeat a cycle from its own bank and divide by the number of
  repetitions. On a floor cycle the toll exponent is at most .951 and
  the depth total is below N/log2 3, so the linear part dominates the
  entropy and caps the mean clock. A capped mean clock empties every
  higher cutoff, and an empty cutoff makes every shadow vacuous.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/g1_tower/pointwise_slack/L15212_common_repetition_shadow_of_slack_suppliers/_proof

***

This proves [the statement](_index.md). It uses no proved
claim. It applies the statements of the open
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]],
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]],
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|L8859]]
and
[[theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold/_index|L8864]]
to repeated cycles, restricts the open
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]]
to floor cycles, and reads one sentence of part (c) off the open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]].
Part (e) rests on one finite exact computation, named in Section 6.
All logarithms are base two, $a=\log3$, and the notation is that of
the statement.

## 1. Facts about floor cycles

Let $Z$ be a floor cycle at cutoff $k\ge1$, with $t$ edges.

(F1) $N\ge kt\ge t>0$ and $\kappa\ge\min_iK_i\ge k$, since every
$K_i\ge k$ and the mean is at least the minimum.

(F2) $0<E<N/a$. Each toll is positive, so
$2^{K_i}m_{i+1}=3^{D_i}m_i+C_i>3^{D_i}m_i$. Multiply these $t$
inequalities between positive numbers. The product of the
$m_{i+1}$ equals the product of the $m_i$, since indices are taken
mod $t$, so $2^N>3^E$, that is $aE<N$; and $E\ge kt>0$.

(F3) $0\le L\le\tfrac{951}{1000}N$. Each $C_i\ge1$ gives
$\log C_i\ge0$, and the floor $C_i^{1000}\le2^{951K_i}$ is
$\log C_i\le\tfrac{951}{1000}K_i$; sum over $i$.

(F4) Let $g$ be concave and nondecreasing on $[1,\infty)$. Then
$\sum_ig(K_i)\le t\,g(\kappa)$ and
$\sum_ig(D_i+K_i)\le t\,g\bigl((1+1/a)\kappa\bigr)$. The first is
Jensen's inequality for the concave $g$ at the points
$K_i\ge1$, whose mean is $\kappa$. The second is Jensen's inequality
at the points $D_i+K_i\ge2$, whose mean is $(E+N)/t$, followed by
$(E+N)/t<(1+1/a)N/t$ from (F2) and the monotonicity of $g$.

## 2. Part (d)

Let $\mathcal G$, $g$, $w_i$, $\gamma$, $\theta$, $Q$ and $\mu$ be as
in part (d), and let $Z$ be a floor cycle. Put $e=E/N$ and
$\lambda=L/N$; by (F2) and (F3), $0<e<1/a$ and
$0\le\lambda\le\tfrac{951}{1000}$. If $\theta_E\ge0$ then
$\theta_Ee\ge0$, and if $\theta_E<0$ then $\theta_Ee>\theta_E/a$;
in both cases $\theta_Ee\ge\min(0,\theta_E/a)$. In the same way
$\theta_L\lambda\ge\min(0,\tfrac{951}{1000}\theta_L)$. Hence
$$
 Q=\theta_tt+N(\theta_N+\theta_Ee+\theta_L\lambda)\ge\theta_tt+\mu N .
$$

Now let $\mu>0$, $A\ge0$, and suppose $Q\le A\sum_iw_i$ on every
cycle of $\mathcal G$. By (F4), $\sum_iw_i\le t\,g(\gamma\kappa)$ in
both choices of $w_i$. So for $Z\in\mathcal G$,
$\theta_tt+\mu N\le At\,g(\gamma\kappa)$; dividing by $t>0$ gives
$$
 \mu\kappa\le-\theta_t+A\,g(\gamma\kappa).\tag{1}
$$
Since $g(x)/x\to0$, also $g(\gamma x)/x\to0$, so
$(-\theta_t+A\,g(\gamma x))/x\to0<\mu$ as $x\to\infty$. Choose $X$
such that $\mu x>-\theta_t+A\,g(\gamma x)$ for every $x\ge X$. By (1)
every cycle of $\mathcal G$ has $\kappa<X$, so $\kappa$ is bounded
on $\mathcal G$. If $A=0$ and $\theta_t\ge0$, (1) reads
$\mu\kappa\le-\theta_t\le0$, impossible since $\mu>0$ and
$\kappa>0$; so $\mathcal G$ is empty.

Conversely, let $\kappa\le\kappa_0$ on $\mathcal G$, and fix
$\theta$. By (F2) and (F3), $0<E<N/a$ and $0\le L\le\tfrac{951}{1000}N$,
so
$$
 Q\le|\theta_t|t+N\bigl(|\theta_N|+|\theta_E|/a+\tfrac{951}{1000}|\theta_L|\bigr)
 \le At,\qquad
 A=|\theta_t|+\kappa_0\bigl(|\theta_N|+|\theta_E|/a+\tfrac{951}{1000}|\theta_L|\bigr),
$$
using $N=\kappa t\le\kappa_0t$. Finally $At\le A\sum_iw_i$ because
$A\ge0$ and every $w_i\ge1$.

## 3. Part (a): repetition

Let $Z$ be a floor cycle with banks $m_0,\dots,m_{t-1}$, write
$b=m_0$, and let $P=\prod_iC_i$, so $L=\log P$. For $r\ge1$ the
$r$-fold repetition $Z^r$ is the path of $n=rt$ edges whose $j$-th
edge is edge $j\bmod t$ of $Z$. Its banks are $m_{j\bmod t}$, so it
starts and ends at $b$; its clock total is $rN$, its toll sum is
$rL$, and a sum over its edges of any function of $(D_i,K_i)$ is $r$
times the sum over $Z$. Every bank, toll, depth and clock of $Z^r$ is
one of $Z$, so every pointwise condition on edges that $Z$ meets
(banks and tolls prime to six, $D_i\ge h$, $K_i\ge h$, $K_i\ge k_\star$,
the floor) $Z^r$ meets too.

**L8833.** Its statement: there exist an integer $h\ge2$ and a
finite $A_h\ge0$ such that for each positive integer $M$ prime to
six and each real $c\ge0$ there is a finite $B_{M,c}$ such that every
finite path of positive integer banks and tolls prime to six with
$m_0=M$, integer clocks $D_i,K_i\ge h$, $\log C_i\le951K_i/1000$ and
$\log m_j-\log M\le(\log3-1)\sum_{i<j}K_i+c$ obeys
$$
 N-\log M-\sum_i\log C_i-\tfrac1{100}\log(2^Nm_n)
 \le A_h\sum_i\bigl(1+\log(K_i+1)\bigr)+B_{M,c}.
$$
Suppose it holds with $(h,A_h)$ and let $Z\in\mathcal F_h$. Take
$M=b$ and $c=\max_{0\le j<t}(\log m_j-\log b)$, which is $\ge0$ by
the term $j=0$. For every prefix of $Z^r$,
$\log m_{j\bmod t}-\log M\le c\le(a-1)\sum_{i<j}K_i+c$, since $a>1$.
So every $Z^r$ lies in the class with the one constant $B_{b,c}$,
and the inequality reads
$$
 r\bigl(\tfrac{99}{100}N-L\bigr)-\tfrac{101}{100}\log b
 \le rA_h\sum_i\bigl(1+\log(K_i+1)\bigr)+B_{b,c}.
$$
Divide by $r$ and let $r\to\infty$: this is the inequality of S8833
at $(h,A_h)$.

**L8843.** Its statement: there exist an integer $k_0\ge2$ and a real
$B_0\ge0$ such that every finite positive integer path with $m_0=M$,
with $M$, all banks and tolls prime to six, $D_i,K_i\ge k_0$ and
$\log C_i\le951K_i/1000$, satisfies
$N-\log M-\sum_i\log C_i\le\tfrac1{100}(N+\log m_n)+\tfrac1{50}N+B_0$.
Suppose it holds with $(k_0,B_0)$ and let $Z\in\mathcal F_{k_0}$.
Then $Z^r$ is in the class, and the inequality reads
$r(\tfrac{97}{100}N-L)-\tfrac{101}{100}\log b\le B_0$. Dividing by $r$
and letting $r\to\infty$ gives $\tfrac{97}{100}N-L\le0$, the
inequality of S8843 at $k_0$.

**L8859.** Its statement: there exist an integer $h\ge2$ and real
constants $A,B_0\ge0$, $\lambda_0\ge1$ and
$0\le\varepsilon<49/1000-\log3/100$ such that every nonempty finite
path with positive integer banks and tolls prime to six, integer
$D_i,K_i\ge h$ and $C_i^{1000}\le2^{951K_i}$ satisfies
$$
 s-\log m_0-\sum_i\log C_i\le\frac{s+\log m_{\mathrm{end}}}{100}
 +A\sum_i\bigl(1+\log(D_i+K_i)\bigr)+\varepsilon s+B_0
$$
whenever $s=\sum_iK_i\ge\lambda_0\max(1,\log m_0)$, where
$m_{\mathrm{end}}$ is the last bank. Suppose it holds
with $(h,A,B_0,\lambda_0,\varepsilon)$ and let $Z\in\mathcal F_h$. For
$Z^r$, $s=rN$, and $rN\ge\lambda_0\max(1,\log b)$ once
$r\ge\lambda_0\max(1,\log b)/N$. For those $r$ the inequality reads
$$
 r\bigl((\tfrac{99}{100}-\varepsilon)N-L\bigr)-\tfrac{101}{100}\log b
 \le rA\sum_i\bigl(1+\log(D_i+K_i)\bigr)+B_0 .
$$
Divide by $r$ and let $r\to\infty$: this is the inequality of S8859
at $(h,A,\varepsilon)$, with $\varepsilon$ in the range S8859
requires.

**L8864.** Its statement: there exist integers $h,k_\star\ge2$ and a
real $B_0\ge0$ such that every nonempty finite $r$-edge path with
positive integer banks and tolls prime to six, integers
$D_i,K_i\ge h$, $K_i\ge k_\star$ and $C_i^{1000}\le2^{951K_i}$
satisfies $N-\log m_0-\sum_i\log C_i<\log(2^Nm_r)/100+\log(r+1)+B_0$.
Suppose it holds with $(h,k_\star,B_0)$ and let $Z\in\mathcal F_h$
have all $K_i\ge k_\star$. For $Z^j$, which has $jt$ edges, the
inequality reads
$$
 j\bigl(\tfrac{99}{100}N-L\bigr)<\tfrac{101}{100}\log b+\log(jt+1)+B_0 .
$$
Divide by $j$; since $\log(jt+1)/j\to0$, letting $j\to\infty$ gives
$\tfrac{99}{100}N-L\le0$, the inequality of S8864 at $(h,k_\star)$.

**L3789.** Its statement: there exist an integer $h\ge1$ and a
finite real $A\ge0$ such that every cycle
$2^{K_i}m_{i+1}=3^{D_i}m_i+C_i$ ($0\le i<t$, $m_t=m_0$) with $t\ge1$,
$D_i,K_i$ integers at least $h$ and all $m_i,C_i$ positive integers
prime to six satisfies
$\bigl(\tfrac{99}{100}\sum_iK_i-\sum_i\log C_i\bigr)/t\le A$. Suppose
it holds with $(h,A)$. Every cycle of $\mathcal F_h$ meets these
hypotheses, and by (F3) $\tfrac{99}{100}N-L\ge\tfrac{39}{1000}N$. So
$\tfrac{39}{1000}\kappa\le A$, that is $\kappa\le1000A/39$ on
$\mathcal F_h$.

## 4. Part (b)

(ii) implies (i). Let $\kappa\le\kappa_0$ on $\mathcal F_h$ and put
$k=\max(h,\lfloor\kappa_0\rfloor+1)$. A cycle of $\mathcal F_k$ lies
in $\mathcal F_h$, since $k\ge h$, and by (F1) has
$\kappa\ge k>\kappa_0$. So $\mathcal F_k$ is empty.

(i) implies (ii). If $\mathcal F_k$ is empty, $\kappa$ is bounded on
$\mathcal F_k$ vacuously, which is $\mathrm{MC}_k$.

(i) implies (iii), (iv), (v) and (vi). Let $\mathcal F_k$ be empty and
$k'=\max(k,2)$. Since $\mathcal F_{k'}\subseteq\mathcal F_k$, no
cycle has all $D_i,K_i\ge k'$. So each of the four shadow
inequalities holds vacuously at $h=k'$, $A_h=0$ (S8833); $k_0=k'$
(S8843); $h=k'$, $A=0$, $\varepsilon=0$ (S8859); and $h=k_\star=k'$
(S8864). These choices meet the ranges of the shadows: the cutoffs
are integers $\ge2$, $A_h=A=0\ge0$, and $\varepsilon=0$ is admissible
because $\tfrac{49}{1000}-\tfrac a{100}>0$, that is $a<\tfrac{49}{10}$,
which holds since $3^{10}<2^{49}$.

(iii) implies (ii). S8833 at $(h,A_h)$ is the hypothesis of part (d)
for $\mathcal G=\mathcal F_h$ with $\theta=(0,\tfrac{99}{100},0,-1)$,
$g(x)=1+\log(x+1)$, $w_i=g(K_i)$, $\gamma=1$ and $A=A_h$. This $g$ is
concave and nondecreasing on $[1,\infty)$, at least $1$ there, and
$g(x)/x\to0$. Here $Q=\tfrac{99}{100}N-L$ and
$\mu=\tfrac{99}{100}-\tfrac{951}{1000}=\tfrac{39}{1000}>0$. By part
(d), $\kappa$ is bounded on $\mathcal F_h$.

(v) implies (ii). S8859 at $(h,A,\varepsilon)$ is the hypothesis of
part (d) for $\mathcal G=\mathcal F_h$ with
$\theta=(0,\tfrac{99}{100}-\varepsilon,0,-1)$, $g(x)=1+\log x$,
$w_i=g(D_i+K_i)$ and $\gamma=1+1/a$. This $g$ is concave,
nondecreasing, at least $1$ on $[1,\infty)$ and sublinear. Here
$\mu=\tfrac{39}{1000}-\varepsilon$, and
$\varepsilon<\tfrac{49}{1000}-\tfrac a{100}<\tfrac{39}{1000}$ because
$a>1$; so $\mu>\tfrac{a-1}{100}>0$. By part (d), $\kappa$ is bounded
on $\mathcal F_h$.

(iv) implies (i). S8843 at $k_0$ is the hypothesis of part (d) for
$\mathcal G=\mathcal F_{k_0}$ with $\theta=(0,\tfrac{97}{100},0,-1)$,
$A=0$ and any admissible $g$. Here $\theta_t=0$ and
$\mu=\tfrac{19}{1000}>0$, so part (d) gives
$\mathcal F_{k_0}=\emptyset$.

(vi) implies (i). Let $\mathcal G$ be the set of cycles of
$\mathcal F_h$ with all $K_i\ge k_\star$. S8864 at $(h,k_\star)$ is
the hypothesis of part (d) for this $\mathcal G$ with
$\theta=(0,\tfrac{99}{100},0,-1)$ and $A=0$, so $\mathcal G$ is
empty. A cycle of $\mathcal F_{\max(h,k_\star)}$ has all
$D_i,K_i\ge h$ and all $K_i\ge k_\star$, so it would lie in
$\mathcal G$. Hence $\mathcal F_{\max(h,k_\star)}=\emptyset$.

These implications join (i) and (ii) to each other and each of (iii)
to (vi) to them, which proves the equivalence.

## 5. Part (c)

Suppose $\mathcal F_k\ne\emptyset$ for every $k\ge1$. Then (i)
fails, so by part (b) (ii) to (vi) fail. If one of L8833, L8843,
L8859, L8864 held with some cutoffs and constants, part (a) would give
its shadow inequality with those cutoffs and constants, hence its
shadow; this is false, so none holds. If L3789 held with $(h,A)$,
part (a) would give $\mathrm{MC}_h$, which is (ii); so it does not
hold.

L10771 says: for every integer $h\ge1$ and every integer $D\ge1$
there are an integer $d\ge D$, a period $t\ge1$, positive integers
$m_0,\dots,m_{t-1}$ coprime to six and integers $K_i\ge h$ with
$2^{K_i}m_{i+1\bmod t}=3^dm_i+1$. Given $k\ge1$, apply it at
$h=D=k$. The cycle obtained has all $D_i=d\ge k$ and $K_i\ge k$, its
banks are positive and prime to six, and its tolls are $1$, which is
positive, prime to six and satisfies $1^{1000}\le2^{951K_i}$. So it
lies in $\mathcal F_k$, and $\mathcal F_k\ne\emptyset$ for every $k$.

Now suppose $\mathcal F_k=\emptyset$ and put $k'=\max(k,2)$. The
four shadows hold with the stated constants by Section 4. Take a
finite path of $n$ edges as in part (c), with banks $m_0,\dots,m_n$,
and suppose $m_i=m_j$ for some $0\le i<j\le n$. Its edges
$i,\dots,j-1$ then form a cycle of period $j-i\ge1$ with positive
integer banks and tolls prime to six, $D,K\ge k'$ and the floor on
every edge, a cycle of $\mathcal F_{k'}\subseteq\mathcal F_k$. That
contradicts $\mathcal F_k=\emptyset$, so the banks are pairwise
distinct. A path that is a cycle, or that contains the edges of a
cycle as consecutive edges, revisits a bank, so no such path is one.

## 6. Part (e)

The sixteen edges and the start $m_0=1$ determine every bank and toll
by the two rules of part (e). Exact integer arithmetic, run by the
[evidence](evidence/_index.md), gives $m_{16}=1$, every bank and every
toll prime to six, every toll positive and $C_i^{1000}\le2^{951K_i}$
on every edge. The edge list has $\min D_i=116$ and $\min K_i=131$.
So the cycle lies in $\mathcal F_{116}$. For $1\le k\le116$,
$\mathcal F_k\supseteq\mathcal F_{116}\ne\emptyset$, so every $k$ in
(i) is at least 117.

Suppose L8843 held with some $k_0\le116$. The cycle lies in
$\mathcal F_{k_0}$, so part (a) gives $\tfrac{97}{100}N-L\le0$ on it.
But (F3) gives $\tfrac{97}{100}N-L\ge\tfrac{19}{1000}N>0$. So L8843
can hold only with $k_0\ge117$.

Suppose L8864 held with some $h\le116$ and $k_\star\le131$. The
cycle lies in $\mathcal F_h$ and has all $K_i\ge131\ge k_\star$, so
part (a) gives $\tfrac{99}{100}N-L\le0$ on it. But (F3) gives
$\tfrac{99}{100}N-L\ge\tfrac{39}{1000}N>0$. So L8864 can hold only
with $h\ge117$ or $k_\star\ge132$.

## 7. Remark: the control maps

The statement concerns positive tolls and the multiplier three. The
same argument applies to two control systems, in which the analogue
of the conjecture is false.

Signed tolls, which cover $3x-1$. Let the tolls be nonzero integers
of either sign, prime to six, with $|C_i|^{1000}\le2^{951K_i}$, and
put $L=\sum_i\log|C_i|$. Then $|C_i|\le2^{951K_i/1000}<2^{K_i}\le
2^{K_i}m_{i+1}$, so
$$
 3^{D_i}m_i=2^{K_i}m_{i+1}-C_i<2^{K_i+1}m_{i+1}.
$$
The product over the cycle gives $3^E<2^{N+t}$, so
$0<E<(N+t)/a\le2N/a$, since $t\le N$. This replaces (F2). (F1) and
(F3) hold as written with $\log|C_i|$, and (F4) holds with
$\gamma=1+2/a$, since the mean of the $D_i+K_i$ is below
$(1+2/a)\kappa$. Section 2 then holds with $\theta_E/a$ replaced by
$2\theta_E/a$ in $\mu$. The four shadows have $\theta_E=0$, so their
margins $\tfrac{39}{1000}$, $\tfrac{19}{1000}$,
$\tfrac{39}{1000}-\varepsilon$ and $\tfrac{39}{1000}$ are unchanged,
and Sections 4 and 5 give (b) and (c) for the signed analogues of
the four shadows and of the suppliers, with Section 3 unchanged.

Multiplier five, which covers $5x+1$. Replace $3^{D_i}$ by
$5^{D_i}$, $a$ by $\log5$ and "prime to six" by "prime to ten" for
banks and tolls. (F2) becomes $0<E<N/\log5$ by the same product,
(F4) holds with $\gamma=1+1/\log5$, and Sections 2 to 5 read as
written with these replacements. The range of $\varepsilon$ becomes
$0\le\varepsilon<\tfrac{49}{1000}-\tfrac{\log5}{100}$, which is
nonempty since $5^{10}<2^{49}$ and lies below $\tfrac{39}{1000}$
since $\log5>1$.
