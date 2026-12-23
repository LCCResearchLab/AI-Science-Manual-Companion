<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Four — Derivatives and Partial Derivatives — Worked Solutions

## Accepted chapter solutions

## Answers and Worked Solutions

**Exercise 1 — two-sided secants.**

**Manual first.** For \(s(t)=5t^2\) at \(t=2\), the right secant on \([2,2+h]\) is \((s(2+h)-s(2))/h=20+5h\) and the left secant on \([2-h,2]\) is \((s(2)-s(2-h))/h=20-5h\). Both approach the instantaneous rate \(10t=20\) as \(h\to0\).

```python
def s(t):
    return 5.0*t**2

t = 2.0
for h in [1.0, 0.1, 0.01, 0.001]:
    right = (s(t + h) - s(t)) / h
    left = (s(t) - s(t - h)) / h
    print(f"{h:g} {right:.4f} {left:.4f}")
print(f"instantaneous {10.0*t:.4f}")
```

Expected output:

```text
1 25.0000 15.0000
0.1 20.5000 19.5000
0.01 20.0500 19.9500
0.001 20.0050 19.9950
instantaneous 20.0000
```

Interpretation: right slopes fall toward \(20\); left slopes rise toward \(20\).

**Exercise 2 — \(x^3\) difference quotient.**

**Hand algebra (before the program).** Expand the cube:

\[
(x+h)^3 = x^3 + 3x^2h + 3xh^2 + h^3.
\]

Subtract \(x^3\):

\[
(x+h)^3 - x^3 = 3x^2h + 3xh^2 + h^3.
\]

For \(h\neq 0\), divide by \(h\):

\[
\frac{(x+h)^3-x^3}{h} = 3x^2 + 3xh + h^2.
\]

Take the limit as \(h\to 0\):

\[
\lim_{h\to 0}\frac{(x+h)^3-x^3}{h} = 3x^2.
\]

Program:

```python
x = 2.0
for h in [0.1, 0.01, 0.001, 0.0001]:
    quotient = ((x + h)**3 - x**3) / h
    print(f"{h:g} {quotient:.6f}")
print("derivative", 3.0*x**2)
```

Expected output:

```text
0.1 12.610000
0.01 12.060100
0.001 12.006001
0.0001 12.000600
derivative 12.0
```

Interpretation: the forward quotient approaches \(3(2)^2=12\).

**Exercise 3 — neuron nudges.**

**Manual first.** With \(z=w_1x_1+w_2x_2+b\), weights \(w=(0.5,-0.2)\), bias \(b=0.10\), and fixed inputs \((x_1,x_2)=(0.6,0.8)\), the original score is

\[
z=0.5(0.6)+(-0.2)(0.8)+0.10=0.24.
\]

Using a separate perturbation of size \(h=0.1\) for each parameter:

| Parameter nudged | New score | Difference quotient \((\text{new}-0.24)/0.1\) |
|---|---|---|
| \(w_1\to 0.6\) | \(0.30\) | \(0.6\) |
| \(w_2\to -0.1\) | \(0.32\) | \(0.8\) |
| \(b\to 0.20\) | \(0.34\) | \(1.0\) |

These recover the rates \(x_1=0.6\), \(x_2=0.8\), and \(1\).

```python
w1, w2, b = 0.5, -0.2, 0.1
x1, x2, h = 0.6, 0.8, 0.1

def score(a, c, d):
    return a*x1 + c*x2 + d

base = score(w1, w2, b)
cases = [
    ("w1", score(w1 + h, w2, b)),
    ("w2", score(w1, w2 + h, b)),
    ("b", score(w1, w2, b + h)),
]
for name, changed in cases:
    print(name, f"{(changed - base)/h:.4f}")
```

Expected output:

```text
w1 0.6000
w2 0.8000
b 1.0000
```

Interpretation: each rate equals the coefficient multiplying that parameter.

## Complete companion solutions preserved from the former combined chapter

### Exercise 1 — two-sided secants

**Manual first.** For \(s(t)=5t^2\) at \(t=2\), the right secant on \([2,2+h]\) is \((s(2+h)-s(2))/h=20+5h\) and the left secant on \([2-h,2]\) is \((s(2)-s(2-h))/h=20-5h\). Both approach the instantaneous rate \(10t=20\) as \(h\to0\).

```python
def s(t):
    return 5.0*t**2

t = 2.0
for h in [1.0, 0.1, 0.01, 0.001]:
    right = (s(t + h) - s(t)) / h
    left = (s(t) - s(t - h)) / h
    print(f"{h:g} {right:.4f} {left:.4f}")
print(f"instantaneous {10.0*t:.4f}")
```

Expected output:

```text
1 25.0000 15.0000
0.1 20.5000 19.5000
0.01 20.0500 19.9500
0.001 20.0050 19.9950
instantaneous 20.0000
```

Interpretation: right slopes fall toward \(20\); left slopes rise toward \(20\).

### Exercise 2 — \(x^3\) difference quotient

**Hand algebra (before the program).** Expand the cube:

\[
(x+h)^3 = x^3 + 3x^2h + 3xh^2 + h^3.
\]

Subtract \(x^3\):

\[
(x+h)^3 - x^3 = 3x^2h + 3xh^2 + h^3.
\]

For \(h\neq 0\), divide by \(h\):

\[
\frac{(x+h)^3-x^3}{h} = 3x^2 + 3xh + h^2.
\]

Take the limit as \(h\to 0\):

\[
\lim_{h\to 0}\frac{(x+h)^3-x^3}{h} = 3x^2.
\]

Program:

```python
x = 2.0
for h in [0.1, 0.01, 0.001, 0.0001]:
    quotient = ((x + h)**3 - x**3) / h
    print(f"{h:g} {quotient:.6f}")
print("derivative", 3.0*x**2)
```

Expected output:

```text
0.1 12.610000
0.01 12.060100
0.001 12.006001
0.0001 12.000600
derivative 12.0
```

Interpretation: the forward quotient approaches \(3(2)^2=12\).

### Exercise 3 — neuron nudges

**Manual first.** With \(z=w_1x_1+w_2x_2+b\), weights \(w=(0.5,-0.2)\), bias \(b=0.10\), and fixed inputs \((x_1,x_2)=(0.6,0.8)\), the original score is

\[
z=0.5(0.6)+(-0.2)(0.8)+0.10=0.24.
\]

Using a separate perturbation of size \(h=0.1\) for each parameter:

| Parameter nudged | New score | Difference quotient \((\text{new}-0.24)/0.1\) |
|---|---|---|
| \(w_1\to 0.6\) | \(0.30\) | \(0.6\) |
| \(w_2\to -0.1\) | \(0.32\) | \(0.8\) |
| \(b\to 0.20\) | \(0.34\) | \(1.0\) |

These recover the rates \(x_1=0.6\), \(x_2=0.8\), and \(1\).

```python
w1, w2, b = 0.5, -0.2, 0.1
x1, x2, h = 0.6, 0.8, 0.1

def score(a, c, d):
    return a*x1 + c*x2 + d

base = score(w1, w2, b)
cases = [
    ("w1", score(w1 + h, w2, b)),
    ("w2", score(w1, w2 + h, b)),
    ("b", score(w1, w2, b + h)),
]
for name, changed in cases:
    print(name, f"{(changed - base)/h:.4f}")
```

Expected output:

```text
w1 0.6000
w2 0.8000
b 1.0000
```

Interpretation: each rate equals the coefficient multiplying that parameter.
