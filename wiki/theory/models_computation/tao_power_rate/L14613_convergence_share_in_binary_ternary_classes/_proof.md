---
name: theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_proof
desc: |
  Prescribe the first parities of the start and choose one
  inverse odd step by its residue modulo a power of three. This
  injects the odd members prime to three of an invariant set
  into the class, and L14132 counts those members.
tags: []
sources: []
created: 2026-12-24T09:51:33Z
updated: 2026-12-24T09:51:33Z
---

# theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_proof

***

This page proves
[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_index|L14613]].
Part (a) is self-contained. Part (b) uses the count of
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
Keep $Q=2^a3^b$, $R$, $u=T^a(R)$, $s$, $e_0$, $M=2\cdot3^{s+b}$ and
$G=R+2^{a+e_0+M}$ as in the statement.

## 1. Moving a start into the class

**The first $a$ steps.** Let $h\ge0$ be an integer and let $s_i$ be
the number of odd sites among the first $i$ sites of the orbit of
$R$. By induction on $0\le i\le a$,
$$
 T^i(R+2^ah)=T^i(R)+2^{a-i}3^{s_i}h .                            \tag{1}
$$
For $i<a$ the added term is even, so both sites have the same
parity, and one step multiplies the difference by $1/2$ or $3/2$.
At $i=a$ this gives $T^a(R+2^ah)=u+3^sh$.

**The inverse odd step.** For $k\ge1$ the integer 2 has order
$2\cdot3^{k-1}$ modulo $3^k$. Indeed the order is even because
$2\equiv-1\pmod3$, and $4^{3^j}-1$ is divisible by $3^{j+1}$ and
not by $3^{j+2}$. This is clear for $j=0$. If $4^{3^j}=1+t$, then
$4^{3^{j+1}}-1=3t+3t^2+t^3$ has exactly one more factor three than
$t$. So 2 generates the units modulo $3^k$.

Put $k=s+b+1$, so $M=2\cdot3^{k-1}$. Let $w$ be a positive odd
integer prime to three. Since $3u+1$ is prime to three, exactly one
integer $e$ with $e_0\le e\le e_0+M-1$ satisfies
$$
 2^ew\equiv3u+1\pmod{3^k}.                                        \tag{2}
$$
Put
$$
 z=\frac{2^ew-1}3,\qquad x(w)=R+2^a\,\frac{z-u}{3^s}.
$$
By (2) and $k\ge1$, $z$ is an integer, and
$z-u=(2^ew-1-3u)/3$ is divisible by $3^{k-1}=3^{s+b}$. By the
choice of $e_0$, $2^ew\ge2^{e_0}\ge3u+1$, so $z\ge u$. Hence
$x(w)$ is an integer, $x(w)\ge R\ge1$, and $x(w)\equiv R$ modulo
$2^a3^b$.

**The path.** By (1) with $h=(z-u)/3^s$ it follows that $T^a(x(w))=z$,
with $s$ odd sites among the first $a$. Since $e\ge1$, $3z=2^ew-1$ is
odd, so $z$ is odd and $T(z)=(3z+1)/2=2^{e-1}w$. The next $e-1$ steps
are halvings and end at $w$. So $x(w)$ reaches $w$ in
$a+e\le a+e_0+M-1$ steps, exactly $s+1$ of them at odd sites.

**The size.** The bound is
$$
 x(w)\le R+2^az\le R+2^{a+e}w\le\bigl(R+2^{a+e_0+M}\bigr)w=Gw .
$$

**Injectivity.** From $x=x(w)$ one obtains $z=T^a(x)$, and $w$ is
the odd part of $3z+1=2^ew$. This proves (a).

## 2. The count

Let $E$ be invariant and nonempty, $m=\min E$ and let $X\ge10Gm$ be
real. If $T^nx\in E$, then $x\in E$, by $n$ uses of invariance.

**A target.** The integer $m$ is odd, since otherwise $m/2=T(m)$
would be a smaller member. So $y=T(m)=(3m+1)/2$ lies in $E$, is
congruent to two modulo three and is at most $2m$.

**Odd members.** Put $Z=X/(5G)$. Then $Z\ge2m\ge y$, and L14132 gives
at least $cZ/y$ integers in $(Z/2,Z]$ that reach $y$. They belong to
$E$. The interval $(Z/2,Z]$ contains at most one of the numbers
$2^jv$, $j\ge0$, for each odd $v$. So these integers have distinct
odd parts. Each odd part $v$ is a later site of the same orbit, so
$v\in E$, and $v\le Z$.

**Odd members prime to three.** For odd $v$ put $f(v)=v$ if
$3\nmid v$ and $f(v)=4v+1$ if $3\mid v$. Then $f(v)$ is odd, prime to
three and at most $5v$. In the second case
$$
 T(4v+1)=6v+2=4T(v),\qquad T^3(4v+1)=T(v),
$$
so $f(v)\in E$ because $T(v)\in E$. An integer is the image of at
most two odd $v$. Hence $E$ contains at least $cZ/(2y)$ distinct odd
integers $w\le5Z=X/G$ prime to three.

**Into the class.** By (a) the integers $x(w)$ are distinct, congruent
to $R$ modulo $Q$, at most $Gw\le X$, and they reach $w\in E$. So they
lie in $E$, and with $A$ the class $R\bmod Q$
$$
 \#(E\cap A\cap[1,X])\ \ge\ \frac{cZ}{2y}
     \ \ge\ \frac{cX}{20Gm} .                                     \tag{3}
$$

**Relative densities.** Put $\delta=c/(20Gm)$ and $X_0=10Gm$. Since
$\#(A\cap[1,X])=X/Q+O(1)$, (3) gives lower natural density at least
$\delta Q$ relative to $A$. Write $N(t)=\#(E\cap A\cap[1,t])$. By
partial summation
$$
 \sum_{\substack{x\in E\cap A\\x\le X}}\frac1x
   =\frac{N(X)}X+\int_1^X\frac{N(t)}{t^2}\,dt
   \ \ge\ \delta\ln\frac X{X_0}\qquad(X\ge X_0),
$$
while $\sum_{x\in A,\,x\le X}1/x=(\ln X)/Q+O_Q(1)$. So the lower
logarithmic density relative to $A$ is also at least $\delta Q$. This
proves (b).
