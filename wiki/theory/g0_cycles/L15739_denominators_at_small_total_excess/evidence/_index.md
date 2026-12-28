---
name: theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence
desc: |
  Bound the cost of two factorial envelopes, check the integral
  bounds and the common prime saving, and test integral
  shifts in examples with nonmonic equations.
created: 2026-12-27T00:39:34Z
updated: 2026-12-27T00:39:34Z
---

# theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence

[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|..]]

[[theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence/main.py|main.py]]: ...

***

Run from the repository root with SymPy and a C11 compiler.
Set CC to override cc. Allow about one minute for the full
run and a few seconds for quick mode, longer on a busy host.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence/main.py --quick
~~~

The full run makes 23 checks. Quick mode makes 19 and does
not certify the two envelope sums. Only the last check in
each mode concerns examples. The other checks use integers
and rationals for the finite estimates in the
[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_proof|proof]].

## Factorial estimate

Write $D=85001$, $B=200000$, $H=B+2-D$, $R=80000000$.
Compute the Möbius function through $B$ by finding primes by
trial division, changing the sign on multiples and setting
multiples of a prime square to zero. Use the integer weights
$W_d=Hw_d=\mu(d)\min(H,B+1-d)$.

Use units of $10^{-20}$. On $1\le x/y\le2$ put
$t=(x-y)/(x+y)\le1/3$. Sum $2t^j/j$ for odd $j$ from 1
through 43. The omitted tail is below $3/3^{45}$, less than
one unit. Round $t$ down, then square and round down again.
The squared value loses less than three units. Each odd
power obtained by repeated multiplication by this square
and rounding down loses less than five units by induction,
since $5/9+3/3+1<5$. Each term including final division loses
less than 11 units. Thus $\ln(x/y)$ loses less than 243 units.
Each $\ln d$ uses at most 17 copies of $\ln2$ and one reduced
argument, with total error below 4500 units. To bound $Hc/D$
sum $W_d/d$ rounded down, adding $B$ units for the upper
bound. For $HA$ sum $W_d(\ln D-\ln d)/d$ with signed weights,
allowing $B+9000\sum_d|W_d|$ units of error in either direction.

The program compiles util/ramp.c in a temporary directory and
passes the weights to it. At each multiple of $d$ add $W_d$
to the change in the floor sum. Work in chunks of 250000
entries, keeping the running sum $S_i$ across chunks. Each
change has absolute value at most $2\lfloor\sqrt R\rfloor H$
by pairing divisors, within signed 32 bits. The positive and
negative weight magnitudes total 4981589828 and 4981076906.
Six times $R$ times their sum fits in signed 64 bits and
covers $S_i$ and the corrected values below.

Check $S_i=H$ through $D-1$. In the 79915 blocks of at most
1000 successive indices from $D$ through $R-1$, record both
extremes of
$$
              5(S_i-H)-11H\lfloor i/D\rfloor .
$$
Compare four block endpoints with direct floor sums. Multiply
the maximum and the negated minimum by 1000 and add
$5H\lfloor k/D\rfloor$ to each for block end $k$. These are
the appendix bounds scaled by $5000H$. Compute both nonnegative
running maxima. Divide each increase by the left endpoint,
rounding up in the same units. Check that the tail cap covers
the maxima and charge the remaining increases at $R$. Compare
both totals with the scaled bounds. Quick mode ends at 100000
with two direct comparisons and skips the final totals.

## Integrals and prime removal

Sum the truncated valuations of the five roots for the four
primes dividing 840. Cover $[0,49]$ by bisection. On each
cell bound the numerator factors $t,|t-25|,49-t$ by their
separate endpoint maxima and $1225-t$ by its minimum. The
test raises the quotient to power 50 and compares with
$2^{-5239}$. It accepts 551 cells at depth at most 16.
For the residue use $t=1225(12591/7409)^2$ and compare the
50th power of the absolute value with $2^{9059}$.

Insert the points $k/(27i)$ in $[1/200,1]$ for
$k=26,14,27$ and $1\le i\le\lfloor200k/27\rfloor$.
Apply the two floor tests at the midpoint of each open
cell. Keep the 38 positive savings among those passing.
Subtract their sum from $1.0017\cdot28/27$ and check the
cost, clearing rate, separation exponent and interpolation
in the proof.

## Integral shifts

In $\mathbb Q^2$ take $X=(1,-1)$ and $V=(1/a,1/b)$ with
$2\le a<b\le8$. The equation $(aV-1)(bV-1)=0$ is nonmonic.
For $n=2,3,4$ use the slots $1,X$ at powers of $V$ from zero
through $n$. Scale the two evaluation rows by $a^n,b^n$.
The columns $1,X$ already give rank two. Compute a basis of
the full integer kernel by Smith reduction. Combine its copies
at offsets zero and one in the next box. Check vanishing on
both new rows and verify that the nonzero Smith factors of
the combined columns are $2n+2$ units. This gives the full
kernel since its rank is $2(n+2)-2$ and the span is saturated.
There are 63 cases. Quick mode takes $b\le4$ for nine cases.
