---
name: theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence
desc: |
  Test three cutoff arguments, two derivative quotients, a local
  length, generator changes and overlaps, low bits and arrivals.
created: 2026-12-26T10:15:44Z
updated: 2026-12-26T10:15:44Z
---

# theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence

[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_index|..]]

[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/main.py --quick
```

Both modes run the same 17,651 checks. Allow a few seconds per
run. The program uses integer and fraction arithmetic, python-flint
for exact ranks, the Python standard library and the shared tools
package. It needs no data files.

The cases below test finite steps of the
[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_proof|proof]].
They give no estimate of the number or location of exceptional
windows. They do not verify the asymptotic comparisons or the
uniform lower bound on the number of arrivals.

## Changing the list

Use the point $(x,y)$ with $x=2^T$. At infinity use the forms
$X,X-Y$, and at two, three and the primes of one generator use
$X,Y$. The program compares two families separately.

* For $3\le T\le32$, take $y$ the largest prime below $x$,
  checked by trial division.
* Start at $T=3$ and take each next scale to be one plus four
  times the product of the preceding ones. At the first four
  scales take $y=2^T-1$. The scales have distinct
  $\lfloor\ln T\rfloor$.

For each point take each $y$ in its family in turn as the
generator. The coordinates have a binary order gap of $T$.
With the matching generator the product is $(x-y)/y$ and is
at most $2^{-T/2}$. With each other generator the program checks
coprimality and gets $x-y\ge1$. In the second family a common
list of four generators supplies four distinct indices by using
one exponent equal to one and the rest zero at each point. This
illustrates the linear lower bound in the arithmetic problem.

## The cutoff with a loss at each place

The first cutoff test covers the $P\ln^2(2P)$ argument.
A counting model uses $m=64$ blocks, $b=m^3$ and labels zero and
one of respective masses $1$ and $1/2$. With $j$ ones the order
is $j/b$. Each of eight places reads its first $n$ blocks for
$n=0,8,16,24,32,40,48,64$. Scores on the two labels are $1,-1$
in each active block, reversed at the last place. The squared
threshold for a deficit below the mean is
$2n\ln(8192\cdot8)=32n\ln2$.

The program counts by active and total numbers of ones. It bounds
$\ln2$ by the first 32 terms of $\sum_{j\ge1}2^{-j}/j$ and an
upper tail of $2^{-32}$. Each bad mass is at most $1/65536$ of
the total, including zero bad mass for $n=0$. Counting losses
with multiplicity across places gives the first cutoff
$J_0>J/64+10U$ at $j=4$, with
$(J_0,J,U)=(43745,679121,2081)$. This tests the counting step
without constructing the polynomial spaces.

## Positive association and two quotients

The second test covers the $P\ln(2P)$ argument. Use the same
binary model with $t=1/8$, six extra tests and $\pi=t^6$.
Number the bits from zero. A test reads one of the sets
$$
 \{0\},\ \{1\},\ \{2\},\ \{3\},\ \{4,5\},\ \{5,6\}
$$
with weight $1/2$ per bit. It passes when its score reaches
the mean less $t$ times the sum of its weights. Enumerating
the first seven bits gives joint passing mass $11/2187$,
strictly above the product of the six individual masses.

At the ordinary places take scores $3/5+qV$ on a bit $V$,
with $q=2/5,39/100,3/8$. Write $s$ for the number of ones.
The deficit exceeds $tm$ exactly for $s\le1$ at the first
place and for $s=0$ at the second. The third place loses
nothing, retaining equality at $s=0$. Total bad mass is at
most $\pi/8192$.

Count all products and ordinary losses through $j$ ones,
but passing products only through $j-1$. The first cutoff
with $K>\pi J/64+10U$ has
$$
 (j,J,K,U)=(8,5130659561,1829,66).
$$
Here $K<J/64$. The program checks the bound on
$4J/\lceil K/2\rceil$ with the factor $1/\pi$.

To test matching after these counts, model the two quotients by
squarefree Taylor terms at the all-ones point through degrees
eight and seven. The $K$ passing supports give distinct monomials.
Their top terms survive even in the smaller quotient, hence their
span maps injectively to it. In the larger quotient impose zero
constant and linear terms at one place, zero constant at the next,
and no restriction at the third. The codimensions sum to $66$.
The program computes rank $61$ modulo two for the constant and
linear coefficients of the passing monomials. Four linear columns
equal the constant column, so the rational rank is also $61$.
Thus $1768$ dimensions survive, more than $9K/10$.

These are counting and linear algebra models. They test the
cutoff and the intersection estimate separately. They do not
realize the filtrations from an arithmetic witness.

## A wider gap and the factorial bound

Two checks address the linear argument. First use the binary
model with $m=8193$, $b=512$, $t=1/8$ and $\varepsilon=2^{-19}$.
The gap $D_0=\lceil b\varepsilon m\rceil$ is nine. One extra
test requires the first bit to be one. At one ordinary place
take score $3/5+(3/8+1/(8m))V$ on a bit $V$. Only the all-zero
word fails. Use constant scores at the other two places.

For $\pi'=t2^{-D_0}$ the program checks the ordinary loss
budget and counts by binomial recurrence. Through $j$ ones
for the ordinary counts and $j-D_0$ for the passing count,
the first $K>\pi'J/64+10U$ occurs at $j=1870$. Both derivative
cutoffs exceed one. The inequality fails there with $t$ in
place of $\pi'$. This tests the rounding and the discount.

Second, take $q=4$, $\theta=1/4$ and degrees $(4,8,4,4)$.
At the origin use the four equations
$$
 x-y^2,\qquad y^4-z^2,\qquad z^3-w^3,\qquad w^4 .
$$
Multiplying the weights by eight gives variable weights
$(2,1,2,2)$ and equation weights $(2,4,6,8)$. At each weight
through 15 the program takes the rational rank of all monomial
multiples. The quotient dimensions at 14 and 15 vanish, so
all higher layers vanish by factoring off one variable.
The origin is the only zero. The dimensions sum to the local
length $48=\theta^4\,4!\,(4\cdot8\cdot4\cdot4)$.

Independently the program counts both strict simplices in (10)
at thresholds $n/8$ for $1\le n\le1132$. The count for variable
weights divided by that for equation weights stays at most 48
and first exceeds 47 at $n=1132$. This tests the length estimate
on one isolated zero. It does not test elimination or the height
bounds on arbitrary components.

## Overlapping generators

Use $q=9q_0\,35^a\,55^b\,77^c$ with $q_0$ in $\{1,3,5,13,65\}$,
all binary exponent triples and $(2,3,1)$. Form the frequencies
$h_iq3^i/2^{12i}$ for $i=1,2,3$, with $h_i=0,\pm1,\pm4$.
Omit zero terms and the empty tuple. Append the negative nearest
integer to their sum when nonzero, then clear powers of two.

The program replaces a largest absolute coordinate by the sum
at infinity. It computes the product using actual valuations
at $2,3,5,7,11$. It compares this with crediting each nonzero
frequency just the prescribed generator powers at $5,7,11$,
and giving the nearest integer no such credit. The contributions
from overlapping generators add at each prime. The cofactor
may contribute additional divisibility.

## Retained bits and strict arrivals

For $1\le x\le257$ and $\ell=0,\ldots,5$ the program checks
the joint lift of $x,2x+3,4x+5$ through $\ell$ shortcut steps.
It factors out the smallest common power of three and checks the
new classes for $q=1,5,15,35$. At $p=\ell$ it compares the
histograms of $(x\bmod 2^\ell,T^p x)$ on the whole interval
and in each class. The total variation distance is exactly
$1-s/257$ for a class of size $s$.

For $y=1,2,5,7,11,17,25$ the program traces first arrivals
from $(32y,64y]$ through date 24. It independently grows the
inverse tree with the strict guard $z^{16}>2^h y^{16}$ at
remaining distance $h>0$. The two sets of starts and arrival
dates agree for each target.
