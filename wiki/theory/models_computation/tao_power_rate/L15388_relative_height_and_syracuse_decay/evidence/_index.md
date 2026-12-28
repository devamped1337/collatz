---
name: theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence
desc: |
  Check branch multiplicities, weighted truncations on a cusp,
  Chow polynomials on power covers and rounding of scales.
created: 2026-12-26T10:36:39Z
updated: 2026-12-26T10:36:39Z
---

# theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence

[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_index|..]]

[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/main.py --quick
```

Both modes run all 2,878 checks. Allow a few seconds per run.
The program uses the shared tools package, integer and fraction
arithmetic, and python-flint for exact polynomials. It needs no
data files.

These examples test steps in the
[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_proof|relative height proof]].
They do not establish the general bounds on heights or the
number of admissible scales. They do not test the rate of
decay in the Syracuse walk.

## Several branches above a singular point

For $1\le m\le6$ cut the irreducible curve
$$
       (x-1)^2=y(y-1)^{2m}
$$
by $x=1+c(y-1)^m$ at $(1,1)$, taking all integers $|c|\le3$.
Substitution gives the local length as the order at one of
$(c^2-y)(y-1)^{2m}$. After the power substitution $y=v^2$
the two branches have $x=1\pm v(v^2-1)^m$. At **each** lift
$v=\pm1$ the program expands the cut on each branch and
compares the sum of the orders with the original length.
For $m=c=1$ the orders are two and one, switching at the
other lift. Counting only one branch always loses length.

For $2\le a\le16$ the substitution $y=v^a$ preserves order
one for $y-1$ at $v=1$, while the order of $y$ changes from
one to $a$ at zero. This tests why the nonzero coordinate
condition matters.

## Weighted counts on a cusp

On $(x,y)=(t^2,t^3)$ give $x,y$ weights $1/r,1/s$ for each
$1\le r,s\le6$. All representatives $x^i y^j$ with $2i+3j=n$
give the same $t^n$. A single representative of weight at
least $L$ kills this power in the truncated quotient. Thus
the surviving dimension $h(L)$ counts represented exponents
whose **maximum** representative weight is below $L$.
For $L\le10$ it suffices to take $n<30\max(r,s)$, since
$i+j\ge n/3$.

With $e=\min(2r,3s)$ the checker finds $h(L+1)-h(L)=e$
on $5\le L\le9$ at steps $1/\operatorname{lcm}(r,s)$.
For the cuts by $x$ and $y$ respectively take
$(\theta,m)=(1/r,2),(1/s,3)$, where $m$ is the local length.
Using this same mesh, the program checks
$$
 \int_9^{10}\big(h(L)-h(L-\theta)\big)\,dL=\theta e\le m.
$$
Right endpoints give the exact integral since the cutoff
is strict. For $r=2,s=1$ and the cut by $x$, the two
differences are two and one. Their mean is $3/2$.

## Heights of sections

Take $2\le a\le9$, $1\le d\le\min(11,2a+1)$, $\gcd(a,d)=1$
and $(u,v)$ among $(1,1),(2,3),(5,2),(7,11)$. Pull back
$u^d y=v^a x^d$ by raising the second coordinate to power $a$.
The resulting curve $u^d y^a=v^a x^d$ is irreducible since
the exponents are coprime. Write $D=\max(a,d)$.

Intersect two generic lines in homogeneous coordinates
$(Z,X,Y)$ by taking the cross product of their rows. The
Chow polynomial is obtained by substitution in
$$
 u^d Y^a Z^{D-a}-v^a X^d Z^{D-d}.
$$
The checker expands it in the six row variables, verifies
primitivity and total degree $2D$, and obtains coefficient
sum $C=2^D(u^d+v^a)$ in absolute values. Specializing the
second row to $(-v,0,1)$ and writing the first as $(h,i,j)$
gives the identity
$$
 v^a i^{D-d}\big((ui)^d-(-h-vj)^d\big).
$$
The bracket describes the $d$ affine points $(u\zeta,v)$,
$\zeta^d=1$. Their individual polynomial heights sum to
$d\log_2(1+u+v)$. The checker verifies
$(1+u+v)^d\le C(1+v)^D$ directly. The coefficient sum of
the bracket is strictly smaller than $(1+u+v)^d$ for
$d>1$. Using only the height of the combined factor would
underestimate the sum of individual heights in these cases.

## Rounding

Use $(1,2)$ with $K=8$ and $\eta=1$. The least sup norm of
a nonzero relation is two. Take coordinate forms at two and
three and $X,Y-X$ at infinity. Give just $Y$ at two weight
$1/8$. For every rational $1\le T\le8$ with denominator at
most 32 the checker rounds up to $T'$ and rescales by $T/T'$.
It checks the gain $1/16$, the local inequality and the
exclusion bound with $\eta/2$. For all ordered pairs $A<B$
in this set the least ratio of the rounded gap factor
$\lceil B\rceil/\lceil A\rceil$ to $B/A$ is $33/64$,
attained for $A=33/32$ and $B=2$. This finite example tests
the rounding step independently of the large-$K$ hypothesis.
