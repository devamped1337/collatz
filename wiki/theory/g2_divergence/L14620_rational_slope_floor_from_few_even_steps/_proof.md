---
name: theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_proof
desc: |
  Pigeonhole the multiples of the even positions in a cube of
  boxes of side 2^(-16). The resulting grid meets the size
  condition of L13718 when E<=(log2 N)/17. Apply its clauses
  (a) and (c); for integers H=n.
tags: []
sources: []
created: 2026-12-24T10:54:30Z
updated: 2026-12-24T10:54:30Z
---

# theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_proof

***

This is the proof of [L14620](_index.md). It applies
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]]
to a grid found by the Dirichlet step of section 3 of the proof of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|L13534]],
which is repeated here with a different box size.

Put $L=\log_2N\ge1000$, $Q=2^{16}$ and $e=E_N(a/q)\le L/17$, and let
$0\le s_1<\cdots<s_e<N$ be the even positions.

**Step 1 (Dirichlet).** For $e\ge1$ consider the $Q^e+1$ points
$(\{100\,i\,s_j/N\})_{j\le e}$ of $[0,1)^e$ for $0\le i\le Q^e$, where
$\{\cdot\}$ is the fractional part. Divide the cube into $Q^e$
half-open boxes of side $1/Q$. Two points $i_0<i_1$ lie in one box.
Put $k=i_1-i_0$, so $1\le k\le Q^e$. In each coordinate the two
fractional parts differ by less than $1/Q$, so $100k\,s_j/N$ differs
from an integer $l_j$ by less than $1/Q$. For $e=0$ take $k=1$.

**Step 2 (the grid).** Put $m=100k$, so $100\mid m$ and $m\ge100$.
Since $0\le100k\,s_j/N<m$ and the error is below $1/Q<1/2$,
$0\le l_j\le m$. Put $h=N/m$. Then
$$
   |s_j-h\,l_j|=h\,\bigl|100k\,s_j/N-l_j\bigr|<h/Q=h/65536 .
$$

**Step 3 (the size).** Here $m\le100\cdot2^{16e}\le100\cdot2^{16L/17}$,
so $h\ge2^{L/17}/100$. L13718 needs $h\ge2^{20}(e+L+8)$, and
$e+L+8\le18L/17+8$. Put
$$
  f(L)=\frac{L}{17}-\log_2100-20-\log_2\Bigl(\frac{18L}{17}+8\Bigr).
$$
Its derivative is $1/17-18/((18L+136)\ln2)$, which is positive for
$L\ge1000$. At $L=1000$ the value is more than $22$; the program below
checks $f(1000)>0$ in exact integers. So $h\ge2^{20}(e+L+8)$.

**Step 4 (clauses 1 and 2).** The orbit of $a/q$, the number $N\ge2^{1000}$
and the grid $m$ meet every hypothesis of L13718. Its clause (a) gives
$\log_2H>0.21921\,N$, and its clause (c) gives $\log_2H>0.3025\,N$ when
$v_3(q)\ge\lfloor3N/25\rfloor$.

**Step 5 (clause 3).** Take $q=1$, so $H=n$. Suppose
$E_N(n)\le(\log_2N)/17$. By clause 1, $\log_2n>0.21921\,N$. For $n=1$
this is false. For $n\ge2$ it gives $N<\log_2n/0.21921$, and
$1/0.21921<4.562$, which contradicts $N\ge4.562\log_2n$.
