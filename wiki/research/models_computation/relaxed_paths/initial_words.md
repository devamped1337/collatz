---
name: research/models_computation/relaxed_paths/initial_words
title: "Can a match begin with any legal word?"
desc: |
  Every legal beginning can occur exactly for starts entering
  another cycle. In this case at every sufficiently late date
  it admits exponentially many completions.
tags: []
sources: []
created: 2026-12-27T00:50:16Z
updated: 2026-12-27T00:50:16Z
---

# Can a match begin with any legal word?

***

Let $T$ halve an even positive integer and send odd $z$ to
$(3z+1)/2$. A relaxed word uses upward steps $U(z)=3z+1$
and legal halvings $D$. A [[research/models_computation/relaxed_paths/matching_words|match]]
at date $n$ takes $x$ to $T^n x$ with exactly $n$ halvings
and as many upward steps as there are odd departures in
the $n$ ordinary steps. A change takes $U$ at an even site.

## Any initial word

Fix $x>0$. Its ordinary path enters a cycle other than
$1,2$ **if and only if every legal finite word from $x$
is the beginning of some match**.

More strongly, in this case prescribe any such beginning.
For each possible endpoint $y$ on the cycle prescribe any
legal ending at $y$ that starts at a positive integer prime
to three. At every sufficiently large date $n$ there are
exponentially many matches with that beginning and the
prescribed ending at $T^n x$. One can also require linearly
many disjoint copies of any fixed legal word from any given
positive integer prime to three, at that exact site.

Here and below the positive rates can depend on the data.
The proof uses [[research/models_computation/relaxed_paths/halving_interval|the interval of possible halving counts]],
hence [[../library/astra_2026_relaxed_collatz_conjecture/proposition_1_2|the prescribed-count criterion]]
at its stated verification status.

To prove this write $a,b$ for the counts and form two
additive quantities along a path from $x$ to $y$,
$$
 \begin{aligned}
  A&=b-a\log_2 3+\log_2(y/x)=\sum_z\log_2(1+1/(3z)),\\
  B&=2a-b+\log_2(x/y)=\sum_z\log_2(4z/(3z+1)).
 \end{aligned}
$$
Sum with multiplicity over upward inputs. All terms are
nonnegative. Matches have the same two sums.

If the ordinary path visits one, $B$ stays bounded. A
prefix consisting of many successive upward steps exceeds
this bound, because all but at most one cost at least
$\log_2(8/7)$ in $B$. If the path escapes, $A$ stays
bounded by the [[research/models_computation/relaxed_paths/interval_visits|interval estimate]]
summed over octaves. Reach one by a relaxed word and take
enough laps $UDD$ there to exceed this bound in $A$.

On another cycle both $A$ and $B$ grow linearly in $n$.
After the prescribed beginning go to one. From one make
a fixed excursion through the specified word and return to
one. Such paths exist by relaxed reachability. Also use
the two loops
$$
       1,4,2,1\qquad\text{and}\qquad
       1,4,13,40,20,10,5,16,8,4,2,1 .
$$
Repeat the excursion and the pair of loops $\lfloor c n\rfloor$
times for a sufficiently small fixed $c>0$. Either order of
the pair works independently each time. Reserve the prescribed
ending. Both sums for the remaining connection are still
at least a positive multiple of $n$ for all large $n$. Their
sum is the remaining upward count times $\log_2(4/3)$.
The interval theorem therefore supplies the exact remaining
counts from one to the start of the ending. There are only
finitely many such targets. The loop orders differ as words
and use identical counts. This gives the exponential assertion.

## One finite witness

Use also the [[theory/g0_cycles/L13889_distinct_odd_product/_index|distinct odd product bound]]
with its finite inputs. Each of the following then characterizes
entry of the fixed start $x$ into another cycle.

1. At some date with $T^n x\ge5$ a match passes through one.
2. At some date with $T^n x\ge3$ a match has
   $\sum_{z\ {\rm changed}} 1/z\ge1$, with multiplicities.

For necessity, every other cycle has a site at least five
since three and four both reach one. Use a prefix visiting
one, and a prefix repeating the displayed longer loop at one.
Each such loop changes at four.

For sufficiency suppose the ordinary path does not enter
another cycle. At either stated endpoint $y$ its departures
so far are distinct and greater than one. If $y$ is odd,
append one ordinary shortcut to both words. This includes the
departure at $y$ and ends with a halving. Thus in either
case every change at $z$ is followed by an upward step at
the odd site $3z+1$.
The pairs are disjoint, with factors in $2^A$ equal to
$$
       (1+1/(3z))(1+1/(3(3z+1)))=1+4/(9z).
$$
In the first test the visit to one costs $4/3$ and the
path must leave the three sites $1,4,2$ by changing at
four or two. Thus $2^A\ge(4/3)(10/9)=40/27$.
In the second test use
$\ln(1+4/(9z))\ge(2/z)\ln(11/9)$ by concavity for $z\ge2$.
Then $2^A\ge121/81$. Both contradict the ordinary bound
$2^A<29/20$.

## Scope

These are research arguments. The criterion involving every
initial word uses no numerical bound on the distinct odd product.
None of the criteria shows that an extra cycle exists or excludes
one.
