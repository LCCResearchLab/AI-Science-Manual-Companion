<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Five — Loss Functions and the Chain Rule — Worked Solutions

## Accepted chapter solutions

## Answers and Worked Solutions

**Exercise 1.** First compute the continuity score:
\[
z=0.5(0.6)+(-0.2)(0.8)+0.10=0.24.
\]
Then
\[
a=\sigma(0.24)=\frac{1}{1+e^{-0.24}}\approx 0.559714,
\]
\[
\mathrm{err}=a-1\approx -0.440286,
\]
\[
\frac{dL}{d\mathrm{err}}=2\mathrm{err}\approx -0.880573,
\]
\[
\frac{da}{dz}=a(1-a)\approx 0.246434,
\]
\[
\frac{dL}{dz}=\frac{dL}{d\mathrm{err}}\cdot\frac{da}{dz}\approx -0.217003.
\]
The residual-to-activation factor is \(1\). Then
\[
\frac{\partial L}{\partial w_1}=\frac{dL}{dz}\cdot x_1\approx -0.130202,\quad
\frac{\partial L}{\partial w_2}=\frac{dL}{dz}\cdot x_2\approx -0.173603,\quad
\frac{\partial L}{\partial b}=\frac{dL}{dz}\approx -0.217003.
\]

A short computational check:

```python
dL_dz = 2.0*(a - 1.0)*a*(1.0 - a)
gradient = (dL_dz*0.6, dL_dz*0.8, dL_dz)
```

Expected output, to twelve decimals:

```text
-0.130201979852
-0.173602639803
-0.217003299754
```

The tuple orders derivatives as \((w_1,w_2,b)\). The complete program remains in the educational companion.

**Complete executable solution:** *Apple loss gradient (Exercise 1)* — GitHub educational companion.

**Exercise 2 — central difference for apple loss.**

**1. Understand.** Estimate \(\partial L/\partial w_1\) numerically without using the analytical chain.
**2. Formula.** Central difference \((L(w_1+h)-L(w_1-h))/(2h)\).
**3. Predict before running.** Hand value \(\partial L/\partial w_1\approx-0.130201979852\). Choose tolerance \(10^{-8}\).
**4–5. Python + compare.**

```python
import math

def apple_loss(w1, w2=-0.2, b=0.1):
    z = w1*0.6 + w2*0.8 + b
    a = 1.0 / (1.0 + math.exp(-z))
    return (a - 1.0)**2

h = 1e-6
analytic = -0.130201979852
numeric = (apple_loss(0.5 + h) - apple_loss(0.5 - h)) / (2.0*h)
abs_err = abs(numeric - analytic)
tol = 1e-8
print(f"numeric={numeric:.12f}")
print(f"analytic={analytic:.12f}")
print(f"abs_err={abs_err:.3e}")
print("PASS" if abs_err <= tol else "FAIL", "tolerance", tol)
```

**6. AI meaning.** Agreement within tolerance supports the hand chain-rule gradient used for learning updates.

Actual stdout from the teaching program above (exact execution):

```text
numeric=-0.130201979864
analytic=-0.130201979852
abs_err=1.235e-11
PASS tolerance 1e-08
```

Interpretation: the numerical estimate agrees with the hand derivative within floating-point tolerance.

**Complete executable solution:** *Numerical check of the apple loss gradient (Exercise 2)* — GitHub educational companion.

**Exercise 3.** The number \(3\) is the minimum of the chosen illustration \(L(w)=(w-3)^2\). The fruit experiment uses different parameters and a different loss. No fruit training run produced the target \(3\).

## Complete companion solutions preserved from the former combined chapter

### Exercise 4 — activation and loss

**Hand calculation.**
\[
z=0.5\cdot0.6+(-0.2)\cdot0.8+0.10=0.24
\]
\[
a=\sigma(0.24)=\frac{1}{1+e^{-0.24}}\approx0.559714
\]
\[
L=(a-1)^2\approx0.193852
\]

```python
import math

z = 0.5*0.6 + (-0.2)*0.8 + 0.1
a = 1.0 / (1.0 + math.exp(-z))
loss = (a - 1.0)**2
print(f"z={z:.6f} a={a:.6f} L={loss:.6f}")
```

Expected output:

```text
z=0.240000 a=0.559714 L=0.193852
```

Interpretation: this is the untouched continuity-neuron starting point.

### Exercise 5 — four local factors

**Hand calculation (before the program).** With \(a\approx0.559714\) and \(y^*=1\):

\[
\mathrm{err}=a-y^*\approx-0.440286.
\]

The four local factors along the path from \(w_1\) to \(L\) are:

\[
\frac{dL}{d\mathrm{err}}=2\mathrm{err}\approx-0.880573,\quad
\frac{d\mathrm{err}}{da}=1,\quad
\frac{da}{dz}=a(1-a)\approx0.246434,\quad
\frac{\partial z}{\partial w_1}=0.6.
\]

The residual-to-activation derivative \(\frac{d\mathrm{err}}{da}=1\) is the fourth local factor (easy to overlook because it equals one). Combining them:

\[
\frac{\partial L}{\partial w_1}
=\frac{dL}{d\mathrm{err}}\cdot\frac{d\mathrm{err}}{da}\cdot\frac{da}{dz}\cdot\frac{\partial z}{\partial w_1}
\approx-0.130202.
\]

```python
import math

z = 0.24
a = 1.0 / (1.0 + math.exp(-z))
err = a - 1.0
dL_derr = 2.0*err
derr_da = 1.0
da_dz = a*(1.0 - a)
dz_dw1 = 0.6
dL_dw1 = dL_derr*derr_da*da_dz*dz_dw1
print(dL_derr, derr_da, da_dz, dz_dw1)
print(f"dL/dw1={dL_dw1:.12f}")
```

Actual stdout from the teaching program above (exact execution):

```text
-0.8805727014656142 1.0 0.24643428009119467 0.6
dL/dw1=-0.130201979852
```

Interpretation: the negative result says increasing \(w_1\) locally lowers the loss. Residual notation uses \(\mathrm{err}\), never Euler's \(e\).

### Exercise 6 — full apple gradient

**Hand calculation.** From Exercise 5, \(\frac{dL}{dz}\approx-0.217003\). Then
\[
\frac{\partial L}{\partial w_1}=\frac{dL}{dz}\cdot x_1\approx-0.130202,\quad
\frac{\partial L}{\partial w_2}=\frac{dL}{dz}\cdot x_2\approx-0.173603,\quad
\frac{\partial L}{\partial b}=\frac{dL}{dz}\approx-0.217003.
\]

```python
import math

x1, x2 = 0.6, 0.8
z = 0.24
a = 1.0 / (1.0 + math.exp(-z))
err = a - 1.0
dL_dz = 2.0*err*a*(1.0 - a)
gradient = (dL_dz*x1, dL_dz*x2, dL_dz)
for value in gradient:
    print(f"{value:.12f}")
```

Expected output:

```text
-0.130201979852
-0.173602639803
-0.217003299754
```

Interpretation: the tuple orders derivatives as \((w_1,w_2,b)\).

### Exercise 9 — central difference for apple loss

**1. Understand.** Estimate \(\partial L/\partial w_1\) numerically without using the analytical chain.
**2. Formula.** Central difference \((L(w_1+h)-L(w_1-h))/(2h)\).
**3. Predict before running.** Hand value \(\partial L/\partial w_1\approx-0.130201979852\). Choose tolerance \(10^{-8}\).
**4–5. Python + compare.**

```python
import math

def apple_loss(w1, w2=-0.2, b=0.1):
    z = w1*0.6 + w2*0.8 + b
    a = 1.0 / (1.0 + math.exp(-z))
    return (a - 1.0)**2

h = 1e-6
analytic = -0.130201979852
numeric = (apple_loss(0.5 + h) - apple_loss(0.5 - h)) / (2.0*h)
abs_err = abs(numeric - analytic)
tol = 1e-8
print(f"numeric={numeric:.12f}")
print(f"analytic={analytic:.12f}")
print(f"abs_err={abs_err:.3e}")
print("PASS" if abs_err <= tol else "FAIL", "tolerance", tol)
```

**6. AI meaning.** Agreement within tolerance supports the hand chain-rule gradient used for learning updates.

Actual stdout from the teaching program above (exact execution):

```text
numeric=-0.130201979864
analytic=-0.130201979852
abs_err=1.155e-11
PASS tolerance 1e-08
```

Interpretation: the numerical estimate agrees with the hand derivative within floating-point tolerance.
