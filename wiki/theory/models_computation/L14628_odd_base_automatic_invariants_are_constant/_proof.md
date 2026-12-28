---
name: theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_proof
desc: |
  Following the parities of the offset turns a binary section into a
  base-p section with an offset in range. A finite p-kernel then gives
  a finite binary kernel, Cobham's theorem gives a period, and L5052
  removes it.
tags: []
sources: []
created: 2026-12-24T09:52:49Z
updated: 2026-12-24T23:49:29Z
---

# theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_proof

***

This proves
[[theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/_index|L14628]].
Clause (a) is elementary. Clause (b) uses Cobham's theorem and
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052]].
Fix an odd integer $p\ge3$ and $c\in\{1,-1\}$. The map $T$ sends
$0$ to $0$. It sends positive integers to positive integers, since
$(px+c)/2\ge(p-1)/2\ge1$ for odd $x\ge1$.

## 1. Binary sections are base-p sections

Let $a\ge0$ and $0\le s<2^a$. Put $s_i=T^i(s)$ and let $k_i$ be the
number of odd terms among $s_0,\ldots,s_{i-1}$. Induction on $i\le a$
shows that, with $A_i=2^{a-i}p^{k_i}$,
$$
 0\le s_i<A_i,\qquad T^i(2^an+s)=A_in+s_i\quad(n\ge0).            \tag{1}
$$
For $i=0$ this is the hypothesis on $s$. Let $i<a$. Then $A_i$ is
even, so $A_in+s_i$ has the parity of $s_i$.

* If $s_i$ is even, then $T(A_in+s_i)=(A_i/2)n+s_i/2$, with
  $A_i/2=A_{i+1}$ and $0\le s_i/2<A_{i+1}$.
* If $s_i$ is odd, then $T(A_in+s_i)=(pA_i/2)n+(ps_i+c)/2$, with
  $pA_i/2=A_{i+1}$. Here $1\le s_i\le A_i-1$. So
  $0<p-1\le ps_i+c\le pA_i-p+1<pA_i$, and
  $0<s_{i+1}<A_{i+1}$.

This proves (1). At $i=a$ it reads $0\le r<p^k$ and
$T^a(2^an+s)=p^kn+r$, with $k=k_a$ and $r=s_a$.

If $2^an+s\ge1$, all iterates are positive and invariance gives
$f(2^an+s)=f(T^a(2^an+s))=f(p^kn+r)$. If $2^an+s=0$, then
$n=s=0$, hence $r=0$, and both sides are $f(0)$. So the function
$n\mapsto f(2^an+s)$ is the member of $\mathcal K_p(f)$ with level
$k$ and offset $r$. This proves (a).

## 2. The case of a finite p-kernel

**Constant implies automatic.** Let $f(n)=u$ for all $n\ge1$, and let
$b\ge2$. A section with $r>0$ is the constant $u$. A section with
$r=0$ equals $f(0)$ at $0$ and $u$ elsewhere, so it is $f$. Hence
$\mathcal K_b(f)$ has at most two members.

**Automatic implies constant.** Let $\mathcal K_p(f)$ be finite. For
$m\ge0$ choose $e$ with $p^e>m$. Then $f(m)$ is the value at $0$ of
the section $n\mapsto f(p^en+m)$. So $f$ has finitely many values.
By (a) the set $\mathcal K_2(f)$ is finite too. A sequence with
finitely many values has a finite $b$-kernel exactly when a finite
automaton computes it from the base-$b$ digits (Allouche and Shallit,
Theorem 6.6.2). So $f$ is automatic in the bases $2$ and $p$ in the
sense of Cobham's theorem.

The two bases are multiplicatively independent, because $2^i=p^j$
with $i,j\ge1$ fails by parity. By Cobham's theorem $f$ is ultimately
periodic on the integers $n\ge0$, and so is its restriction to
$n\ge1$.

Apply L5052 to this restriction with its multiplier $a=p$ and its
offset $c$. Its two hypotheses are $f(2n)=f(n)$ for $n\ge1$ and
$f(2n+1)=f(pn+(p+c)/2)$ for all large $n$. Both are instances of
$f\circ T=f$, since $T(2n+1)=(p(2n+1)+c)/2=pn+(p+c)/2$. L5052 states
that the least eventual period divides $c$ and is a period on all
positive integers. As $c=\pm1$, the period is $1$, and $f$ is
constant on the positive integers. This proves (b).

## 3. The offset cannot be dropped

For $p=3$ and $c=5$ let $f(n)=1$ if $5\mid n$ and $0$ otherwise.
Doubling preserves divisibility by $5$. For odd $x$ the integer
$(3x+5)/2$ is divisible by $5$ exactly when $x$ is. So $f$ is
constant along orbits. It is periodic, hence automatic in every base,
and it is not constant. L5052 allows its period, which divides $c=5$.
The bound of Section 1 fails here too: $a=1$, $s=1$ gives $r=4>3$.
