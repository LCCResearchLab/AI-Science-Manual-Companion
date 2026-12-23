<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Six — Gradients, Gradient Descent and the Inverse Problem — Worked Solutions

## Accepted chapter solutions

## Answers and Worked Solutions

**Exercise 1 — one complete update.**

**Understand → formula → hand → Python → compare → AI meaning.**

Hand: with \(\eta=1\) and \(\nabla L=(-0.130201979852,\,-0.173602639803,\,-0.217003299754)\),

\[
\begin{aligned}
w_1&\leftarrow 0.5-1\cdot(-0.130201979852)=0.630202,\\
w_2&\leftarrow -0.2-1\cdot(-0.173602639803)=-0.026397,\\
b&\leftarrow 0.10-1\cdot(-0.217003299754)=0.317003.
\end{aligned}
\]

Forward recalculation on the continuity input \((0.6,0.8)\):

\[
\begin{aligned}
z&=0.630202(0.6)+(-0.026397)(0.8)+0.317003=0.674007,\\
a&=\sigma(0.674007)=0.662400,\\
L&=(a-1)^2=0.113974.
\end{aligned}
\]

The following Python program repeats the hand calculation of the update and the forward recalculation.

```python
import math

w1, w2, b = 0.5, -0.2, 0.1
g1, g2, gb = -0.130201979852, -0.173602639803, -0.217003299754
eta = 1.0
w1 -= eta*g1
w2 -= eta*g2
b -= eta*gb
z = w1*0.6 + w2*0.8 + b
a = 1.0 / (1.0 + math.exp(-z))
loss = (a - 1.0)**2
print(f"{w1:.6f} {w2:.6f} {b:.6f}")
print(f"z={z:.6f} a={a:.6f} L={loss:.6f}")
```

Expected output:

```text
0.630202 -0.026397 0.317003
z=0.674007 a=0.662400 L=0.113974
```

The complete cycle — gradient step then forward recalculation — shows loss falling below \(0.193852\).

**Complete executable solution:** *One complete update (Exercise 1)* — GitHub educational companion.

**Exercise 2 — one round of coordinate and gradient descent from zero.**

**Hand.** At \((0,0,0)\): \(z=0\), \(a=0.5\), \(g=2(0.5-1)(0.5)(0.5)=-0.25\).

- *B (one forward evaluation to form the update).* All partials at the same point: \(\theta\to(0.15,0.20,0.25)\), \(z=0.09+0.16+0.25=0.5\), \(L=(\sigma(0.5)-1)^2=0.142537\).
- *A (three forward evaluations to form the update).* \(w_1\to0.15\), so \(z=0.09\); there \(g=-0.238275\), so \(w_2\to0.8(0.238275)=0.190620\) and \(z=0.242496\); there \(g=-0.216635\), so \(b\to0.216635\). Final \(L=0.149918\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def dL_dz(params):
    a = sigmoid(params[0]*0.6 + params[1]*0.8 + params[2])
    return 2.0*(a - 1.0)*a*(1.0 - a)

def loss(params):
    return (sigmoid(params[0]*0.6 + params[1]*0.8 + params[2]) - 1.0)**2

dz = [0.6, 0.8, 1.0]
start = [0.0, 0.0, 0.0]

g = dL_dz(start)                                   # one forward evaluation
B = [start[j] - 1.0*g*dz[j] for j in range(3)]
print(f"B: g={g:+.6f}  params=({B[0]:.6f}, {B[1]:.6f}, {B[2]:.6f})  L={loss(B):.6f}  forward evaluations=1")

A = start[:]
for j in range(3):                                 # three forward evaluations
    g = dL_dz(A)
    A[j] = A[j] - 1.0*g*dz[j]
    print(f"   A step {j + 1}: g={g:+.6f}")
print(f"A: params=({A[0]:.6f}, {A[1]:.6f}, {A[2]:.6f})  L={loss(A):.6f}  forward evaluations=3")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
B: g=-0.250000  params=(0.150000, 0.200000, 0.250000)  L=0.142537  forward evaluations=1
   A step 1: g=-0.250000
   A step 2: g=-0.238275
   A step 3: g=-0.216635
A: params=(0.150000, 0.190620, 0.216635)  L=0.149918  forward evaluations=3
```

**Meaning.** B ends lower. The zero start \(z=0\) lies above the peak of the learning signal (\(z\approx-0.69\) in the Section 2 table), so the signal shrinks during A's sweep and A's later coordinates take smaller steps — exactly as predicted. Counting only the forward evaluations used to **compute the update**, Algorithm B uses one and Algorithm A uses three. If the final-loss measurement is included in the computational count, **both** algorithms require one additional forward evaluation for that measurement. As Section 2.4 explains, neither fact makes B universally better.

**Complete executable solution:** *Forward evaluations of the two algorithms (Exercise 2)* — GitHub educational companion.

**Exercise 3 — a different third example, solved by elimination.**

**Hand.** E1 (apple): \(0.6w_1+0.8w_2+b=5.293305\). E2 (banana): \(0.5w_1+b=-5.293305\). E4 (another apple): \(0.4w_1+0.9w_2+b=5.293305\).

1. E1 − E4: \(0.2w_1-0.1w_2=0\), so \(w_2=2w_1\).
2. E1 − E2: \(0.1w_1+0.8w_2=10.586610\); substituting \(w_2=2w_1\) gives \(1.7w_1=10.586610\).
3. \(w_1=6.227417\), \(w_2=12.454835\), and from E2 \(b=-5.293305-0.5(6.227417)=-8.407014\).
4. Orange: \(z=0.4(6.227417)+0.1(12.454835)-8.407014=-4.670563\), so \(a=0.009280\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z_star = math.log(199.0)
# E1 apple (0.6, 0.8) -> z*;  E2 banana (0.5, 0.0) -> -z*;  E4 another apple (0.4, 0.9) -> z*
# E1 - E4: 0.2*w1 - 0.1*w2 = 0           -> w2 = 2*w1
# E1 - E2: 0.1*w1 + 0.8*w2 = 2*z*        -> 1.7*w1 = 2*z*
w1 = 2.0*z_star / 1.7
w2 = 2.0*w1
b = -z_star - 0.5*w1
print(f"w1={w1:.6f}  w2={w2:.6f}  b={b:.6f}")
for name, (x1, x2) in [("apple", (0.6, 0.8)), ("banana", (0.5, 0.0)),
                       ("another apple", (0.4, 0.9)), ("orange", (0.4, 0.1))]:
    print(f"  {name:<14} output={sigmoid(w1*x1 + w2*x2 + b):.6f}")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
w1=6.227417  w2=12.454835  b=-8.407014
  apple          output=0.995000
  banana         output=0.005000
  another apple  output=0.995000
  orange         output=0.009280
```

**Meaning.** A different choice of three examples gives a different exact solution. This one happens to give the orange a low output (\(0.009280\)), close to — but not exactly — the desired \(0.005\): with all four Chapter Two examples no exact solution exists, and a loss must define the compromise.

**Complete executable solution:** *The fourth labeled example (Exercise 3)* — GitHub educational companion.

## Complete companion solutions preserved from the former combined chapter

### Exercise 7 — one complete update

**Understand → formula → hand → Python → compare → AI meaning.**

Hand: with \(\eta=1\) and \(\nabla L=(-0.130201979852,\,-0.173602639803,\,-0.217003299754)\),

\[
\begin{aligned}
w_1&\leftarrow 0.5-1\cdot(-0.130201979852)=0.630202,\\
w_2&\leftarrow -0.2-1\cdot(-0.173602639803)=-0.026397,\\
b&\leftarrow 0.10-1\cdot(-0.217003299754)=0.317003.
\end{aligned}
\]

Forward recalculation on the continuity input \((0.6,0.8)\):

\[
\begin{aligned}
z&=0.630202(0.6)+(-0.026397)(0.8)+0.317003=0.674007,\\
a&=\sigma(0.674007)=0.662400,\\
L&=(a-1)^2=0.113974.
\end{aligned}
\]

```python
import math

w1, w2, b = 0.5, -0.2, 0.1
g1, g2, gb = -0.130201979852, -0.173602639803, -0.217003299754
eta = 1.0
w1 -= eta*g1
w2 -= eta*g2
b -= eta*gb
z = w1*0.6 + w2*0.8 + b
a = 1.0 / (1.0 + math.exp(-z))
loss = (a - 1.0)**2
print(f"{w1:.6f} {w2:.6f} {b:.6f}")
print(f"z={z:.6f} a={a:.6f} L={loss:.6f}")
```

Expected output:

```text
0.630202 -0.026397 0.317003
z=0.674007 a=0.662400 L=0.113974
```

The complete cycle — gradient step then forward recalculation — shows loss falling below \(0.193852\).

### Exercise 8 — two-parameter bowl

**Manual first.** For \(L=(w_1-3)^2+(w_2+1)^2\) at \((w_1,w_2)=(1,1)\):

\[
\nabla L=\bigl(2(w_1-3),\,2(w_2+1)\bigr)=(-4,\,4).
\]

With \(\eta=0.1\), the simultaneous update is

\[
(w_1,w_2)\leftarrow(1,1)-0.1(-4,4)=(1.4,\,0.6).
\]

Losses:

\[
L(1,1)=(-2)^2+(2)^2=8.00,\qquad L(1.4,0.6)=(-1.6)^2+(1.6)^2=5.12.
\]

```python
def loss(w1, w2):
    return (w1 - 3.0)**2 + (w2 + 1.0)**2

w1, w2, eta = 1.0, 1.0, 0.1
g1, g2 = 2.0*(w1 - 3.0), 2.0*(w2 + 1.0)
new_w1, new_w2 = w1 - eta*g1, w2 - eta*g2
print(g1, g2)
print(new_w1, new_w2)
print(f"{loss(w1, w2):.2f} {loss(new_w1, new_w2):.2f}")
```

Actual stdout from the teaching program above (exact execution):

```text
-4.0 4.0
1.4 0.6
8.00 5.12
```

Interpretation: the negative-gradient step reduces this loss.

### Exercise 18 — one round of coordinate and gradient descent from zero *(Section 7.5; provisional)*


**Hand.** At \((0,0,0)\): \(z=0\), \(a=0.5\), \(g=2(0.5-1)(0.5)(0.5)=-0.25\).

- *B (one forward evaluation to form the update).* All partials at the same point: \(\theta\to(0.15,0.20,0.25)\), \(z=0.09+0.16+0.25=0.5\), \(L=(\sigma(0.5)-1)^2=0.142537\).
- *A (three forward evaluations to form the update).* \(w_1\to0.15\), so \(z=0.09\); there \(g=-0.238275\), so \(w_2\to0.8(0.238275)=0.190620\) and \(z=0.242496\); there \(g=-0.216635\), so \(b\to0.216635\). Final \(L=0.149918\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def dL_dz(params):
    a = sigmoid(params[0]*0.6 + params[1]*0.8 + params[2])
    return 2.0*(a - 1.0)*a*(1.0 - a)

def loss(params):
    return (sigmoid(params[0]*0.6 + params[1]*0.8 + params[2]) - 1.0)**2

dz = [0.6, 0.8, 1.0]
start = [0.0, 0.0, 0.0]

g = dL_dz(start)                                   # one forward evaluation
B = [start[j] - 1.0*g*dz[j] for j in range(3)]
print(f"B: g={g:+.6f}  params=({B[0]:.6f}, {B[1]:.6f}, {B[2]:.6f})  L={loss(B):.6f}  forward evaluations=1")

A = start[:]
for j in range(3):                                 # three forward evaluations
    g = dL_dz(A)
    A[j] = A[j] - 1.0*g*dz[j]
    print(f"   A step {j + 1}: g={g:+.6f}")
print(f"A: params=({A[0]:.6f}, {A[1]:.6f}, {A[2]:.6f})  L={loss(A):.6f}  forward evaluations=3")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
B: g=-0.250000  params=(0.150000, 0.200000, 0.250000)  L=0.142537  forward evaluations=1
   A step 1: g=-0.250000
   A step 2: g=-0.238275
   A step 3: g=-0.216635
A: params=(0.150000, 0.190620, 0.216635)  L=0.149918  forward evaluations=3
```

**Meaning.** B ends lower. The zero start \(z=0\) lies above the peak of the learning signal (\(z\approx-0.69\) in the Section 7.5 table), so the signal shrinks during A's sweep and A's later coordinates take smaller steps — exactly as predicted. Counting only the forward evaluations used to **compute the update**, Algorithm B uses one and Algorithm A uses three. If the final-loss measurement is included in the computational count, **both** algorithms require one additional forward evaluation for that measurement. As Section 7.5.4 explains, neither fact makes B universally better.

### Exercise 19 — a different third example, solved by elimination *(Section 7.6; provisional)*

**Hand.** E1 (apple): \(0.6w_1+0.8w_2+b=5.293305\). E2 (banana): \(0.5w_1+b=-5.293305\). E4 (another apple): \(0.4w_1+0.9w_2+b=5.293305\).

1. E1 − E4: \(0.2w_1-0.1w_2=0\), so \(w_2=2w_1\).
2. E1 − E2: \(0.1w_1+0.8w_2=10.586610\); substituting \(w_2=2w_1\) gives \(1.7w_1=10.586610\).
3. \(w_1=6.227417\), \(w_2=12.454835\), and from E2 \(b=-5.293305-0.5(6.227417)=-8.407014\).
4. Orange: \(z=0.4(6.227417)+0.1(12.454835)-8.407014=-4.670563\), so \(a=0.009280\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z_star = math.log(199.0)
# E1 apple (0.6, 0.8) -> z*;  E2 banana (0.5, 0.0) -> -z*;  E4 another apple (0.4, 0.9) -> z*
# E1 - E4: 0.2*w1 - 0.1*w2 = 0           -> w2 = 2*w1
# E1 - E2: 0.1*w1 + 0.8*w2 = 2*z*        -> 1.7*w1 = 2*z*
w1 = 2.0*z_star / 1.7
w2 = 2.0*w1
b = -z_star - 0.5*w1
print(f"w1={w1:.6f}  w2={w2:.6f}  b={b:.6f}")
for name, (x1, x2) in [("apple", (0.6, 0.8)), ("banana", (0.5, 0.0)),
                       ("another apple", (0.4, 0.9)), ("orange", (0.4, 0.1))]:
    print(f"  {name:<14} output={sigmoid(w1*x1 + w2*x2 + b):.6f}")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
w1=6.227417  w2=12.454835  b=-8.407014
  apple          output=0.995000
  banana         output=0.005000
  another apple  output=0.995000
  orange         output=0.009280
```

**Meaning.** A different choice of three examples gives a different exact solution. This one happens to give the orange a low output (\(0.009280\)), close to — but not exactly — the desired \(0.005\): with all four Chapter Two examples no exact solution exists, and a loss must define the compromise.
