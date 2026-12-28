---
name: theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence
desc: |
  The linear system behind the proof has only the zero solution
  for eight pairs of base and order with degree at most 20. On
  the control map 3x-1 the coefficient columns of three equations
  are independent. No instance of the theorem itself is known.
tags: []
sources: []
created: 2026-12-24T10:30:20Z
updated: 2026-12-24T10:30:44Z
---

# theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence

[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_index|..]]

[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence/main.py
~~~

Allow one minute. With `--quick` the orders and degrees are smaller
and the run takes a few seconds. The program uses Python integers and
the repository checker, no random numbers and no external data. Ranks
are computed modulo the prime $2^{31}-1$. Full column rank modulo a
prime implies full column rank over the reals.

It checks, with the notation of the
[[theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/_proof|proof]]:

* formula (3) for $l\le9$, $-3\cdot2^l\le e<3\cdot2^l$ and three
  values of $n$, and that $J=l$ holds exactly for $e\equiv-1$ modulo
  $2^l$, with $T^l(-1+2^lw)=-1+3^lw$;
* that setting to zero the sum of the coefficients at each map in (2),
  for every residue $\rho$, leaves only the zero solution. The cases
  are orders 1 to 5 in base two and 1 to 3 in base three, with degrees
  at most 20.

The proof covers every order and degree. The program covers these
cases only, and it does not test the input from L14562.

**Control.** No nonconstant invariant of $3x+1$ on the positive
integers is known, so no instance of the theorem can be computed. For
the basin of 1 under $3x-1$, which has three known cycles, the program
checks that the coefficient columns of $z^tB(z^{q^i})$, on 6000
coefficients past $z^{40}$, are linearly independent for base two with
order 2 and degree at most 10, base two with order 3 and degree at
most 8, and base three with order 2 and degree at most 8. The theorem
is not proved for that map, and this is an observation.
