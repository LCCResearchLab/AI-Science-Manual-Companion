# Chapter Three — Exercise Solutions

## Answers and Worked Solutions

### Review answers

**A1.** `f` names the rule; `x` is the input; `2` scales; `+1` shifts; `f(x)` is the output.  
**A2.** Affine stacks collapse; some labels need nonlinear decision regions.  
**A3.** Scale vs repeated multiplication vs asking for the exponent.  
**A4.** Range `(0,1)` alone does not calibrate real-world frequencies.  
**A5.** `y=6x+2.5`.  
**A6.** The four inequalities contradict because they require `w1+w2` both `>= -2b` and `< -b` with `-2b > -b`.  
**A7.** `(1+1/12)^12 ~ 2.61304`; `e ~ 2.71828`.  
**A8.** `z=-1`: ReLU 0, sigmoid ~ 0.2689, tanh ~ -0.7616; `z=1`: 1, ~ 0.7311, ~ 0.7616.  
**A9–A10.** See complete programs below.  
**A11.** Weights chosen for teaching; not optimized by training.  
**A12.** 95% / 60% / 100%.  
**A13.** Equal `+1` steps in `z` produce shrinking sigmoid steps — a rate-of-change observation before naming derivatives.  
**A14.** (1) The display mass `weight_kg = 0.24` in `x_display = [0.24, 0.70]`; (2) the continuity pre-activation `z = 0.24`, from `x_neuron = [0.6, 0.8]`, `w = [0.5, -0.2]`, `b = 0.10`; (3) the softmax demo logit `logit_apple = 0.24` (Section 7); (4) in Exercise 1, the plain input number `x = 0.24` to the rule `f`. The score fed into ReLU, sigmoid and tanh is (2), the pre-activation `z`.  
**A15.** It is **inference**: `w` and `b` are fixed, no label is used, and nothing is adjusted. The banana’s higher sigmoid (`0.5866` versus `0.5597`) shows that an **untrained** neuron cannot recognize fruit: the activation reshapes a score but cannot make it correct. Fixing that requires **training** (Chapter Four).

### Exercise 1

**Understand.** A function is a fixed rule that maps an input number to an output number.

**Symbols.**
- \(f\) — name of the rule.
- \(x\) — input (here the plain number \(0.24\), read as display mass in kg).
- \(2\) — scale factor (multiplies the input).
- \(+1\) — shift (added after scaling).
- \(f(x)\) — output.

**Manual calculation (before Python).**
\[
f(0.24)=2\cdot 0.24+1=0.48+1=1.48.
\]

**Python.**
```python
def f(x: float) -> float:
    return 2.0 * x + 1.0

x = 0.24
print("Input x =", x)
print("Output f(x) =", f(x))
```

**Expected output:**
```text
Input x = 0.24
Output f(x) = 1.48
```

**Interpretation.** The fixed rule maps the plain input number `0.24` — display apple mass — to `1.48`. It is not the neuron’s pre-activation \(z\).

### Exercise 2

```python
a, b = 0.8, 0.5
for x in [0.0, 1.0, -1.0]:
    print(x, a * x, round(a * x + b, 12))
```

**Expected output (actual Python stdout):**

```text
0.0 0.0 0.5
1.0 0.8 1.3
-1.0 -0.8 -0.3
```

### Exercise 3

```python
x = 0.24
print(round(3 * (2 * x + 1) - 0.5, 12))
print(round(6 * x + 2.5, 12))
```

**Expected output (actual Python stdout):**

```text
3.94
3.94
```

### Exercise 4

**Complete XOR impossibility proof (affine / linear separator).**

Label the four corners of the unit square as fruit-basket XOR: \((0,0)\to 0\), \((0,1)\to 1\), \((1,0)\to 1\), \((1,1)\to 0\). Suppose an affine rule \(w_1 s+w_2 r+b\ge 0\) predicts class \(1\), else \(0\).

The four required inequalities are:
\[
\begin{align*}
b&<0 &&\text{(predict 0 at }(0,0)),\\
w_2+b&\ge 0 &&\text{(predict 1 at }(0,1)),\\
w_1+b&\ge 0 &&\text{(predict 1 at }(1,0)),\\
w_1+w_2+b&<0 &&\text{(predict 0 at }(1,1)).
\end{align*}
\]
Adding the middle two: \(w_1+w_2+2b\ge 0\Rightarrow w_1+w_2\ge -2b\). From the last: \(w_1+w_2<-b\). From the first \(b<0\Rightarrow -2b>-b\). Therefore we would need
\[
w_1+w_2\ge -2b\quad\text{and}\quad w_1+w_2<-b
\]
with \(-2b>-b\), which is impossible. Hence no affine (or linear) separator achieves \(4/4\) on XOR. Best affine accuracy on this table is \(3/4\).

Use the §3.3 table (`3/4`) and the contradiction proof. Complete demo:

```python
POINTS = [((0,0),0), ((0,1),1), ((1,0),1), ((1,1),0)]
w1, w2, b = 1.0, 1.0, -0.5
acc = 0
for (s, r), y in POINTS:
    pred = 1 if (w1*s + w2*r + b) >= 0 else 0
    acc += pred == y
print(f"{acc}/4")
```

**Expected output:**

```text
3/4
```

### Exercise 5

```python
W1 = [[1.0, 1.0], [1.0, 1.0]]
b1 = [0.0, -1.0]
W2 = [1.0, -2.0]
b2 = 0.0

def relu(t):
    return max(0.0, t)

def network(s, r):
    h1 = relu(W1[0][0]*s + W1[0][1]*r + b1[0])
    h2 = relu(W1[1][0]*s + W1[1][1]*r + b1[1])
    return W2[0]*h1 + W2[1]*h2 + b2

for s, r in [(0,0),(0,1),(1,0),(1,1)]:
    y = network(s, r)
    print(s, r, y, 1 if y >= 0.5 else 0)
```

**Expected output:**

```text
0 0 0.0 0
0 1 1.0 1
1 0 1.0 1
1 1 0.0 0
```

### Exercise 6

```python
import math
for n in [1, 2, 12, 365, 10000]:
    print(n, (1 + 1/n) ** n)
print("e ~", math.e)
```

**Expected output:**

```text
1 2.0
2 2.25
12 2.613035290224676
365 2.7145674820219727
10000 2.7181459268249255
e ~ 2.718281828459045
```

### Exercise 7

```python
import math
print("2*3 =", 2 * 3)
print("2^3 =", 2 ** 3)  # two cubed
print("log2(8) =", math.log(8, 2))
print("exp(2) =", math.exp(2))
print("ln(exp(2)) =", math.log(math.exp(2)))
```

**Expected output:**

```text
2*3 = 6
2^3 = 8
log2(8) = 3.0
exp(2) = 7.38905609893065
ln(exp(2)) = 2.0
```

### Exercise 8

```python
import math
for z in [-2.0, -1.0, 0.0, 0.24, 1.0, 2.0]:
    print(z, max(0.0, z), round(1 / (1 + math.exp(-z)), 4), round(math.tanh(z), 4))
```

**Expected output (actual Python stdout):**

```text
-2.0 0.0 0.1192 -0.964
-1.0 0.0 0.2689 -0.7616
0.0 0.0 0.5 0.0
0.24 0.24 0.5597 0.2355
1.0 1.0 0.7311 0.7616
2.0 2.0 0.8808 0.964
```

### Exercise 9

**Understand.** Softmax turns two logits into two probabilities; the negative-log penalty scores the true class.

**Manual intermediates.**
\[
\begin{align*}
e^{0.24}&\approx 1.27124915,\\
e^{0.10}&\approx 1.10517092,\\
Z&\approx 1.27124915+1.10517092=2.37642007,\\
p_{\mathrm{apple}}&=1.27124915/Z\approx 0.5349428\quad(53.49\%),\\
p_{\mathrm{orange}}&=1-p_{\mathrm{apple}}\approx 0.4650572\quad(46.51\%),\\
-\ln(p_{\mathrm{apple}})&\approx 0.6256.
\end{align*}
\]

**Python.**
```python
import math
logit_apple, logit_orange = 0.24, 0.10   # demo logits - NOT the continuity z
e_a, e_o = math.exp(logit_apple), math.exp(logit_orange)
Z = e_a + e_o
p_a = e_a / Z
print(f"{100*p_a:.2f}%", f"{100*(1-p_a):.2f}%", round(-math.log(p_a), 4))
```

**Expected:** `53.49%`, `46.51%`, `0.6256`.

**Interpret.** Equal printed digits `0.24` elsewhere in the chapter do not make this logit the continuity \(z\).

### Exercise 10

**Understand.** Equal input increments of \(+1\) do **not** produce equal sigmoid output increments once the curve flattens (saturation).

**Manual explanation.**
\[
\Delta\sigma(a\to b)=\sigma(b)-\sigma(a).
\]
- \(0\to 1\): \(\sigma(1)-\sigma(0)\approx 0.731059-0.5=0.231059\) (steep mid-region).
- \(3\to 4\): \(\sigma(4)-\sigma(3)\approx 0.982014-0.952574=0.029440\) (already flatter).
- \(6\to 7\): \(\sigma(7)-\sigma(6)\approx 0.999089-0.997527=0.001562\) (deep saturation).

Same \(\Delta z=+1\); shrinking \(\Delta\sigma\) is why later chapters care about vanishing slopes.

**Python.**
```python
import math
def sigmoid(z):
    return 1/(1+math.exp(-z))
for a,b in [(0,1),(3,4),(6,7)]:
    print(a, "->", b, round(sigmoid(b)-sigmoid(a), 6))
```

**Expected:** `0.231059`, `0.029440`, `0.001562`.

### Exercise 11

```python
import math
z = 0.5 * 0.6 + (-0.2) * 0.8 + 0.10
print(round(z, 12), round(max(0.0, z), 12), 1 / (1 + math.exp(-z)), math.tanh(z))
```

**Expected output (actual Python stdout):**

```text
0.24 0.24 0.5597136492671929 0.23549574953849792
```

### Exercise 12

Book Five’s Freshman gated MLP uses learned gates to control information flow; different nonlinearities (and gates) change how features are transformed between layers — the reason this chapter separates ReLU, sigmoid and tanh before later architecture chapters.

### Exercise 13 — two vectors, one score

```python
import numpy as np

x_display = np.array([0.24, 0.70])   # [mass in kg, redness] - physical units, for reading
x_neuron  = np.array([0.6, 0.8])     # [normalized mass, redness] - input of the continuity neuron
w = np.array([0.5, -0.2])
b = 0.10

z = float(np.dot(w, x_neuron) + b)   # computed from x_neuron ONLY
logit_apple, logit_orange = 0.24, 0.10   # softmax demo logits (Section 7)

print("x_display =", x_display, "| x_neuron =", x_neuron)
print("z =", round(z, 12))
print("0.24 as a mass (x_display[0])      :", x_display[0], "kg")
print("0.24 as a score (continuity z)     :", round(z, 12))
print("0.24 as a demo logit (softmax)     :", logit_apple)
print("all three printed digits equal?", x_display[0] == round(z, 12) == logit_apple,
      "- but they are three different quantities")
```

**Expected output:**

```text
x_display = [0.24 0.7 ] | x_neuron = [0.6 0.8]
z = 0.24
0.24 as a mass (x_display[0])      : 0.24 kg
0.24 as a score (continuity z)     : 0.24
0.24 as a demo logit (softmax)     : 0.24
all three printed digits equal? True - but they are three different quantities
```

### Exercise 14 — inference with fixed parameters

```python
import math

w, b = [0.5, -0.2], 0.10            # fixed parameters (inference)
params_before = (list(w), b)

def z_of(x_neuron):
    return w[0] * x_neuron[0] + w[1] * x_neuron[1] + b

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

rows = [("apple", [0.6, 0.8]), ("banana", [0.5, 0.0])]
scores = {}
for name, x_neuron in rows:
    z = z_of(x_neuron)
    scores[name] = sigmoid(z)
    print(f"{name:6s} x_neuron={x_neuron}  z={z:.2f}  ReLU={max(0.0, z):.2f}  "
          f"sigmoid={sigmoid(z):.4f}  tanh={math.tanh(z):.4f}")

print("parameters unchanged by inference?", (w, b) == params_before)
print("untrained: banana sigmoid higher than apple?", scores["banana"] > scores["apple"])
```

**Expected output:**

```text
apple  x_neuron=[0.6, 0.8]  z=0.24  ReLU=0.24  sigmoid=0.5597  tanh=0.2355
banana x_neuron=[0.5, 0.0]  z=0.35  ReLU=0.35  sigmoid=0.5866  tanh=0.3364
parameters unchanged by inference? True
untrained: banana sigmoid higher than apple? True
```

### Exercise 15 — different logits

```python
import math

def softmax2(logit_apple, logit_orange):
    e_a, e_o = math.exp(logit_apple), math.exp(logit_orange)
    Z = e_a + e_o
    return e_a / Z, e_o / Z

for la, lo in [(0.24, 0.10), (1.20, 0.40)]:
    p_a, p_o = softmax2(la, lo)
    print(f"logits ({la:.2f}, {lo:.2f}) gap={la - lo:.2f} -> apple {100*p_a:.2f}%  orange {100*p_o:.2f}%  penalty {-math.log(p_a):.4f}")
```

**Expected output:**

```text
logits (0.24, 0.10) gap=0.14 -> apple 53.49%  orange 46.51%  penalty 0.6256
logits (1.20, 0.40) gap=0.80 -> apple 69.00%  orange 31.00%  penalty 0.3711
```

**Interpretation.** For two classes the apple probability depends only on the *gap* between the logits (a larger gap, a more confident apple); the digits `0.24` have no special meaning.
:::

---

