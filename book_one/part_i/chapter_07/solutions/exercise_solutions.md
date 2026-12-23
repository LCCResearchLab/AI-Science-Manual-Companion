<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Seven — Automatic Differentiation and Neural Network Learning — Worked Solutions

## Accepted chapter solutions

## Answers and Worked Solutions

**Exercise 1 — inspect PyTorch gradients.**

```python
import torch

w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.1, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
loss = (torch.sigmoid(w @ x + b) - 1.0)**2
loss.backward()
print(w.grad)
print(b.grad)
```

Expected output:

```text
tensor([-0.1302, -0.1736], dtype=torch.float64)
tensor(-0.2170, dtype=torch.float64)
```

Interpretation: `.grad` contains the leaf-tensor derivatives.

**Complete executable solution:** *PyTorch gradients (Exercise)* — GitHub educational companion.

**Exercise 2.** Five parameter updates produce six recorded states: the initial state and the state after each update. The scientific comparison uses the initial and final states.

Healthy start:
\[
b=0.10,\quad z=0.24,\quad a\approx 0.559714,\quad L\approx 0.193852.
\]
After five updates: \(a\approx 0.8165\), \(L\approx 0.033688\), reduction \(\approx 0.160164\).

Saturated start:
\[
b=-6.0,\quad z=-5.86,\quad a\approx 0.002843,\quad L\approx 0.994322.
\]
After five updates: \(a\approx 0.0030\), \(L\approx 0.993985\), reduction \(\approx 0.000337\).

The saturated case has a large error but a tiny local sigmoid slope, so the same five updates barely change the loss. The complete program remains in the educational companion.

**Exercise 3.** One concise illustrative worked answer, hypothetical design only:

1. Features. Use the same normalized features as the continuity neuron, for example mass and redness on a common scale, for every fruit example in training and evaluation.
2. Labels. Collect human labels such as apple \(=1\) and non-apple \(=0\), or a multi-class scheme declared in advance. Do not invent labels after seeing model outputs.
3. Splits. Separate training, validation, and held-out test sets by fruit identity or capture batch so that test examples are not recycled training items.
4. Metrics. Declare accuracy or balanced accuracy, false-positive rate on non-apples, and uncertainty checks before looking at the final test set.
5. Success criteria and failure reporting. Predeclare thresholds. Report failures by class, by feature region, and with example cases.
6. Why the XOR verifier is invalid here. Chapter Three’s XOR verifier uses a different task geometry and feature meanings. Passing XOR does not measure whether a one-apple continuity learner recognizes fruits.

The outline is a hypothetical design example for practice. It is not an executed experiment and not a recorded Chapter Seven result.

## Complete companion solutions preserved from the former combined chapter

### Exercise 10 — inspect PyTorch gradients

```python
import torch

w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.1, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
loss = (torch.sigmoid(w @ x + b) - 1.0)**2
loss.backward()
print(w.grad)
print(b.grad)
```

Expected output:

```text
tensor([-0.1302, -0.1736], dtype=torch.float64)
tensor(-0.2170, dtype=torch.float64)
```

Interpretation: `.grad` contains the leaf-tensor derivatives.

### Exercise 11 — fresh-forward accumulation

```python
import torch

w = torch.tensor(1.0, dtype=torch.float64, requires_grad=True)
for repetition in range(2):
    loss = (w - 3.0)**2
    loss.backward()
    print(repetition, w.grad.item())
```

Expected output:

```text
0 -4.0
1 -8.0
```

Interpretation: each repetition builds a fresh graph; `.grad` is deliberately not cleared.

### Exercise 12 — retained-graph accumulation

```python
import torch

w = torch.tensor(1.0, dtype=torch.float64, requires_grad=True)
loss = (w - 3.0)**2
loss.backward(retain_graph=True)
print(w.grad.item())
loss.backward()
print(w.grad.item())
```

Expected output:

```text
-4.0
-8.0
```

Interpretation: retention allows the same graph to be traversed twice, but a normal training loop should build a fresh graph.

### Exercise 13 — compare sigmoid slopes

```python
import math

def slope(z):
    a = 1.0 / (1.0 + math.exp(-z))
    return a*(1.0 - a)

slope_024 = slope(0.24)
slope_6 = slope(6.0)
print(f"{slope_024:.6f} {slope_6:.6f}")
print(f"ratio={slope_024/slope_6:.1f}")
```

Expected output:

```text
0.246434 0.002467
ratio=99.9
```

Interpretation: the chapter's `101.4` ratio compares the maximum center slope at \(z=0\) with \(z=6\); this exercise compares \(z=0.24\) with \(z=6\).

### Exercise 14 — healthy and saturated learning

Five parameter updates produce **six recorded states**: the initial state (before any update) and the state after each of the five updates. The teaching program below stores all six, then prints the **initial and final** states (not every intermediate row).

```python
import math

def run(start_bias):
    w1, w2, b = 0.5, -0.2, start_bias
    x1, x2 = 0.6, 0.8
    rows = []
    for step in range(5):
        z = w1*x1 + w2*x2 + b
        a = 1.0 / (1.0 + math.exp(-z))
        loss = (a - 1.0)**2
        rows.append((step, z, a, loss))
        dL_dz = 2.0*(a - 1.0)*a*(1.0 - a)
        w1 -= dL_dz*x1
        w2 -= dL_dz*x2
        b -= dL_dz
    z = w1*x1 + w2*x2 + b
    a = 1.0 / (1.0 + math.exp(-z))
    loss = (a - 1.0)**2
    rows.append((5, z, a, loss))
    return rows

for name, bias in [("healthy", 0.1), ("saturated", -6.0)]:
    rows = run(bias)
    print(name, rows[0], rows[-1],
          "reduction", rows[0][3] - rows[-1][3])
```

Rounded key-value summary (from the full-precision printed initial/final rows):

```text
healthy: start z=0.24, a=0.5597, L=0.193852
healthy: step 5 a=0.8165, L=0.033688, reduction=0.160164
saturated: start z=-5.86, a=0.0028, L=0.994322
saturated: step 5 a=0.0030, L=0.993985, reduction=0.000337
```

The program prints full-precision state tuples; the box above rounds those values for reading. Numerical results are unchanged.

Interpretation: the saturated case has a large error but a tiny local sigmoid slope.

### Exercise 15 — run all experiments

**Preferred companion path (readers).** From `book_one/part_i/chapter_07/verification/`, run:

```bash
python run_ch4_exercise15_aggregate.py
```

That standalone runner resolves the thirteen historical companion scripts from their current chapter folders using an explicit inventory (`SEALED_SCRIPT_INVENTORY.json`), uses `sys.executable`, rejects incomplete sets and `0/0`, and returns nonzero on failure. Readers do **not** need the private Manual research repository.

**Equivalent teaching listing.** The same aggregate contract is shown below for study. The companion runner above is the supported reader entry point.

```python
from pathlib import Path
import subprocess
import sys

python = sys.executable  # portable: uses the Python currently running this script
# Companion reader path (preferred): book_one/part_i/chapter_07/verification/
#   run_ch4_exercise15_aggregate.py  →  scripts in ../python/ via SEALED_SCRIPT_INVENTORY.json
# Research-tree illustration (optional; not required for readers):
experiment_dir = Path("book_one/part_i/chapter_07/python")
# The supported reader entry point is the verification runner named above.

if not experiment_dir.is_dir():
    raise SystemExit(f"FAIL: missing experiment directory: {experiment_dir}")

scripts = sorted(experiment_dir.glob("ch4_*.py"))
expected_count = 13
if len(scripts) == 0:
    raise SystemExit("FAIL: aggregate 0/0 is not success — no ch4_*.py scripts found")
if len(scripts) != expected_count:
    raise SystemExit(
        f"FAIL: expected {expected_count} scripts, found {len(scripts)} — incomplete set"
    )

pass_count = 0
for script in scripts:
    completed = subprocess.run(
        [python, str(script)],
        capture_output=True,
        text=True,
    )
    lines = completed.stdout.strip().splitlines()
    if completed.returncode != 0:
        print(script.name, "FAIL: nonzero exit", completed.returncode)
        continue
    if not lines:
        print(script.name, "FAIL: empty output")
        continue
    final_line = lines[-1]
    passed = final_line.endswith("-> PASS")
    pass_count += int(passed)
    print(script.name, "PASS" if passed else "FAIL")

print(f"aggregate {pass_count}/{len(scripts)} PASS")
if pass_count != len(scripts) or len(scripts) != expected_count:
    raise SystemExit("FAIL: verification incomplete")
```

Python explanation:

- Prefer `book_one/part_i/chapter_07/verification/run_ch4_exercise15_aggregate.py` for companion readers.
- `sys.executable` selects the interpreter already running the runner.
- An explicit thirteen-script inventory rejects incomplete sets and `0/0`.
- Each sealed script must end with a final line containing `-> PASS`.
- Aggregate success is exactly `13/13 PASS` with exit code 0.

Expected output:

```text
ch4_apple_neuron_loss.py PASS
ch4_apple_other_fruits_verification.py PASS
ch4_apple_vs_other_fruits.py PASS
ch4_autograd_match.py PASS
ch4_chain_rule_numeric.py PASS
ch4_computational_graph_manual.py PASS
ch4_finite_difference_check.py PASS
ch4_neuron_learning_preview.py PASS
ch4_neuron_partials.py PASS
ch4_sigmoid_slope.py PASS
ch4_speed_secant_tangent.py PASS
ch4_tiny_gradient.py PASS
ch4_tiny_loss_steps.py PASS
aggregate 13/13 PASS
```

Interpretation: this verifies the Chapter Four calculations under the designated environment; it does not validate general fruit competence.

### Exercise 16 — independent scientific reasoning (design, do not execute)

**Task.** Design a *hypothetical* multi-fruit evaluation experiment. This remains an open-ended scientific-design exercise — not a laboratory result from this chapter's sealed scripts.

**One concise illustrative worked answer (hypothetical design only).**

1. **Features.** Use the same normalized features as the continuity neuron (for example mass and redness on a common scale) for every fruit example in training and evaluation.
2. **Labels.** Collect human labels such as apple \(=1\) and non-apple \(=0\) (or a multi-class scheme declared in advance). Do not invent labels after seeing model outputs.
3. **Splits.** Separate training, validation, and held-out test sets by fruit identity or capture batch so that test examples are not recycled training items.
4. **Metrics.** Declare accuracy (or balanced accuracy), false-positive rate on non-apples, and uncertainty checks **before** looking at the final test set.
5. **Success criteria and failure reporting.** Predeclare thresholds (for example: test false-positive rate below a stated bound; no claim of “fruit competence” from training loss alone). Report failures by class, by feature region, and with example cases.
6. **Why the XOR verifier is invalid here.** Chapter Three’s XOR verifier uses a different task geometry and feature meanings. Passing XOR does not measure whether a one-apple continuity learner recognizes fruits.

**Label clearly:** the outline above is a hypothetical design example for practice, not an executed experiment and not a sealed Chapter Four result.

### Exercise 17 — the banana's prediction, label, and loss *(Section 5.2b; provisional)*

**Hand.** The untrained continuity neuron gives the banana \(z=0.5(0.5)+(-0.2)(0.0)+0.10=0.35\) and \(a=\sigma(0.35)=0.586618\). With the correct label \(0\): \(L=(0.586618-0)^2=0.344120\). With the wrong label \(1\): \(L=(0.586618-1)^2=0.170885\). After the five apple-only updates of Section 11, \(z=0.5(0.875760)+0.726267=1.164147\), \(a=0.762085\), and \(L=0.580774\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def squared_loss(a, y_star):
    return (a - y_star)**2

a_banana = sigmoid(0.5*0.5 + (-0.2)*0.0 + 0.10)            # untrained continuity neuron
print(f"banana a = {a_banana:.6f}")
print(f"  L if y*=0 (correct label) = {squared_loss(a_banana, 0.0):.6f}")
print(f"  L if y*=1 (wrong label)   = {squared_loss(a_banana, 1.0):.6f}")
a_after = sigmoid(0.875760*0.5 + 0.301013*0.0 + 0.726267)   # after five apple-only updates
print(f"after apple-only training: banana a = {a_after:.6f}, L(y*=0) = {squared_loss(a_after, 0.0):.6f}")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
banana a = 0.586618
  L if y*=0 (correct label) = 0.344120
  L if y*=1 (wrong label)   = 0.170885
after apple-only training: banana a = 0.762085, L(y*=0) = 0.580774
```

**Meaning.** The same prediction gets two different grades under two labels, so the loss is not a property of the banana alone — it compares a prediction with a label. Apple-only training made the banana's correct-label loss worse (\(0.344120\to0.580774\)).

### Exercise 20 — three phases of one learning step on the banana *(Section 8 teaching box; provisional)*


**Hand.** *Forward:* \(z=0.35\), \(a=0.586618\), \(y^*=0\), \(L=0.344120\). *Backward:* \(\partial L/\partial z=2(0.586618)(0.586618)(0.413382)=0.284506\); the gradient is \((0.284506\times0.5,\,0.284506\times0.0,\,0.284506)=(0.142253,\,0,\,0.284506)\). *Update* (\(\eta=1\)): \((0.357747,-0.2,-0.184506)\); a fresh forward pass gives \(z=-0.005633\), \(a=0.498592\), \(L=0.248594\).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

w1, w2, b = 0.5, -0.2, 0.10
x1, x2, y_star = 0.5, 0.0, 0.0          # Chapter Two banana, label 0

# Phase 1: forward pass
z = w1*x1 + w2*x2 + b
a = sigmoid(z)
loss = (a - y_star)**2
print(f"forward:  z={z:.6f}  a={a:.6f}  L={loss:.6f}")

# Phase 2: backward pass (gradients only; no parameter changes)
dL_dz = 2.0*(a - y_star)*a*(1.0 - a)
grad = (dL_dz*x1, dL_dz*x2, dL_dz)
print("backward: dL/dw1={:+.6f}  dL/dw2={:+.6f}  dL/db={:+.6f}".format(*grad))

# Phase 3: optimization (update), then a fresh forward pass
w1, w2, b = w1 - grad[0], w2 - grad[1], b - grad[2]
a_new = sigmoid(w1*x1 + w2*x2 + b)
print(f"update:   w1={w1:.6f}  w2={w2:.6f}  b={b:.6f}  new a={a_new:.6f}  new L={(a_new - y_star)**2:.6f}")
print(f"apple after this banana step: a={sigmoid(w1*0.6 + w2*0.8 + b):.6f}")
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5):

```text
forward:  z=0.350000  a=0.586618  L=0.344120
backward: dL/dw1=+0.142253  dL/dw2=+0.000000  dL/db=+0.284506
update:   w1=0.357747  w2=-0.200000  b=-0.184506  new a=0.498592  new L=0.248594
apple after this banana step: a=0.467581
```

**Meaning.** \(\partial L/\partial w_2=(\partial L/\partial z)\,x_2\) and the banana's redness is \(x_2=0\), so this example carries no information about \(w_2\). The banana-only step lowers the banana's loss but drags the apple down from \(0.559714\) to \(0.467581\) — the mirror image of apple-only training, and the reason a combined apple-and-banana objective is needed when both classes matter (see the §9.4 mean-loss demonstration and the generalization discussion in §§11–12). The backward phase changed nothing; only the update phase moved the parameters.

### Exercise 21 — PyTorch's roles on two examples at once *(Section 9.4; provisional)*


```python
import torch

def show(label, values):
    print(label, " ".join(f"{v:.6f}" for v in values))

X = torch.tensor([[0.6, 0.8],      # apple
                  [0.5, 0.0]],     # Chapter Two banana
                 dtype=torch.float64)
y_star = torch.tensor([1.0, 0.0], dtype=torch.float64)
w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.10, dtype=torch.float64, requires_grad=True)

a = torch.sigmoid(X @ w + b)                 # role 1: two predictions in one tensor operation
losses = (a - y_star)**2
mean_loss = losses.mean()
mean_loss.backward()                         # role 2: automatic differentiation
show("predictions =", a.tolist())
show("losses      =", losses.tolist())
print(f"mean loss   = {mean_loss.item():.6f}")
show("gradient    =", w.grad.tolist() + [b.grad.item()])

optimizer = torch.optim.SGD([w, b], lr=1.0)  # role 3: parameter optimization
optimizer.step()
optimizer.zero_grad()
with torch.no_grad():
    a_new = torch.sigmoid(X @ w + b)
show("after one step: w1, w2, b =", w.tolist() + [b.item()])
show("new predictions =", a_new.tolist())
```

Actual stdout from the teaching program above (exact execution, Python 3.14.5, PyTorch 2.15.0):

```text
predictions = 0.559714 0.586618
losses      = 0.193852 0.344120
mean loss   = 0.268986
gradient    = 0.006026 -0.086801 0.033752
after one step: w1, w2, b = 0.493974 -0.113199 0.066248
new predictions = 0.567602 0.577675
```

**Roles.** `torch.sigmoid(X @ w + b)` is role 1 (one tensor operation computes both predictions); `mean_loss.backward()` is role 2 (automatic differentiation); `optimizer.step()` is role 3 (parameter optimization). Role 4 is implicit: the two examples were processed as one batched tensor expression.

**Compare (with §9.4 / recorded individual gradients).** The apple-only gradient at the continuity start is \((-0.130202,\,-0.173603,\,-0.217003)\) (Exercises 5–7). The banana-only gradient from Exercise 20 is \((0.142253,\,0,\,0.284506)\). Their arithmetic mean is

\[
\tfrac{1}{2}\bigl[(-0.130202,\,-0.173603,\,-0.217003)+(0.142253,\,0,\,0.284506)\bigr]=(0.006026,\,-0.086801,\,0.033752),
\]

which matches the recorded `.mean()` backward gradient above. After one step the apple's output rose (\(0.559714\to0.567602\)) and the banana's fell (\(0.586618\to0.577675\)). No new experiment is introduced.
