Title: SPIN_JET: exponent of A(a) in eps_slim_disc differs from Madau et al. (2014) Eqn 4

In `src/black_holes/SPIN_JET/black_holes_spin.h`, `eps_slim_disc()` uses

```c
const float A = powf(0.9663f - 0.9292f * a, -0.5693f);
```

Madau, Haardt & Dotti (2014, ApJL 784, L38; arXiv:1402.6995), Eqn 4, gives

A(a) = (0.9663 − 0.9292 a)^(−0.5639)

So the last two digits of the exponent look swapped (−0.5693 vs −0.5639). B(a) and C(a) match Eqns 5 and 6.

The effect is small: A is 0.02% higher at a = 0, 1.4% higher at a = 0.96 and 1.8% higher at a = 0.998. The slim-disc efficiency scales the same way.

The 1/mdot fix in the denominators of Eqn 3 (88bd3f8e19, "Fix equations in spin-jet model") is already on master. This exponent is the only difference I found against Eqns 3–6.

Suggested fix:

```c
const float A = powf(0.9663f - 0.9292f * a, -0.5639f);
```
