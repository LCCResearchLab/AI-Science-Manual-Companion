# Chapter Two — Exercise Solutions

Work each exercise before reading the corresponding solution.

Matching exercises: `../exercises/exercises.md`. Programs: `../python/ch2_exercise_*.py`.

### Exercise 1

**Implement.**
Run the companion program `ch2_exercise_01_fruit_feature_vector.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
feature vector x_display = [0.24 0.7 ]
shape = (2,)
```

**Why.** Two features become a vector with one axis of two entries. All instructions were explained in Section 1.2.

```python
import numpy as np
x_display = np.array([0.24, 0.70])   # [mass in kg, redness] - the human-readable display vector
print("feature vector x_display =", x_display)
print("shape =", x_display.shape)
```

### Exercise 2

**Implement.**
Run the companion program `ch2_exercise_02_scalars_vectors_matrices_tensors.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
scalar shape: ()
vector shape: (3,)
matrix shape: (2, 3)
tensor shape: (3, 2, 3)
tensor slice T[1] =
[[ 6  7  8]
 [ 9 10 11]]
```


**Why.** `T[1]` is the second of the three stacked \(2 \times 3\) matrices, holding the numbers 6 to 11 (Section 3.4).

```python
import numpy as np
s = np.array(5.0)
v = np.array([2.0, 4.0, 6.0])
M = np.ones((2, 3))
T = np.arange(18).reshape(3, 2, 3)
print("scalar shape:", s.shape)
print("vector shape:", v.shape)
print("matrix shape:", M.shape)
print("tensor shape:", T.shape)
print("tensor slice T[1] =")
print(T[1])
```

### Exercise 3

**By hand.** \(\mathbf{a} + \mathbf{b} = [2 + 0.5,\; 0.5 + 2] = [2.5, 2.5]\); \(\mathbf{a} - \mathbf{b} = [2 - 0.5,\; 0.5 - 2] = [1.5, -1.5]\); \(3\mathbf{a} = [6, 1.5]\); \(-3\mathbf{a} = [-6, -1.5]\); \(0\mathbf{a} = [0, 0]\).

**Implement.**
Run the companion program `ch2_exercise_03_vector_arithmetic.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
a + b  = [2.5 2.5]
a - b  = [ 1.5 -1.5]
3 * a  = [6.  1.5]
-3 * a = [-6.  -1.5]
0 * a  = [0. 0.]
```

**Why.** Addition and subtraction act component by component; a positive scalar keeps the direction, a negative one reverses it, and zero gives the zero vector (Section 4.1). The sealed script `ch2_vector_ops.py` checks addition and scaling.

```python
import numpy as np
a = np.array([2.0, 0.5])
b = np.array([0.5, 2.0])
print("a + b  =", a + b)
print("a - b  =", a - b)
print("3 * a  =", 3 * a)
print("-3 * a =", -3 * a)
print("0 * a  =", 0 * a)
```

### Exercise 4

**By hand.** \(0.5 \times 0.6 = 0.30\); \((-0.2) \times 0.8 = -0.16\); weighted sum \(0.30 + (-0.16) = 0.14\); add the bias: \(z = 0.14 + 0.10 = 0.24\). **Program.** Use the complete program in Section 4.2 ("Implement"). Expected output: `weighted_sum = 0.14` and `z = weighted_sum + bias = 0.24`. **Verify** with the sealed script `ch2_dot_product.py`.

### Exercise 5

**By hand.** Row 1: \(0.5 \times 0.6 + (-0.2) \times 0.8 = 0.30 - 0.16 = 0.14\). Row 2: \(0.1 \times 0.6 + 0.3 \times 0.8 = 0.06 + 0.24 = 0.30\). So \(W\mathbf{x} = [0.14, 0.30]\). Adding \([0.10, -0.05]\) gives \(\mathbf{z} = [0.24, 0.25]\). **Program.** The complete program in Section 4.3 prints `Wx = [0.14 0.3 ]` and `z = Wx + b = [0.24 0.25]`.

### Exercise 6

**By hand** (Section 4.4): \(AB = [[2, 1], [4, 3]]\) and \(BA = [[3, 4], [1, 2]]\); every entry is a row of the left matrix dotted with a column of the right matrix. **Program.** The complete program in Section 4.4 prints both and `AB equals BA? False`. **Why they differ.** \(AB\) swaps the columns of \(A\); \(BA\) swaps its rows.

### Exercise 7

The complete program in Section 4.5. Expected: `A * B = [[0. 2.] [3. 0.]]`, `A @ B = [[2. 1.] [4. 3.]]`, then `[0.72 0.7 ]` and `[0.14 0.3 ]`. **Why.** Same inputs, different operations: matching positions versus rows times columns.

### Exercise 8

The complete program in Section 4.6. Expected: `error type: ValueError`, then `corrected W @ x = [0.14 0.3 ]`. **Why.** A `(2, 2)` matrix needs a 2-component vector; the inner sizes 2 and 3 disagree.

### Exercise 9

**By hand.** Length: \(\sqrt{0.0576 + 0.49} = \sqrt{0.5476} = 0.74\). Distance: \([0.24 - 0.35,\; 0.70 - 0.90] = [-0.11, -0.20]\); squares `0.0121` and `0.04`; sum `0.0521`; \(\sqrt{0.0521} \approx 0.2282542442102666\). **Programs.** Sections 5.1 and 5.2 print `length_u = 0.74`, the same distance in both directions and `symmetric? True`. **Verify** with `ch2_length_distance.py`.

### Exercise 10

The complete program in Section 5.3. Expected distances: kilograms ≈ `0.228254`, grams ≈ `110.000182`, normalized mass ≈ `0.297321`, with mass shares ≈ 23.2%, 99.9997% and 54.8%. **Why.** Only the representation of mass changed; the fruits did not. The sealed script `ch2_feature_scaling.py` reproduces the kilogram and gram values.

### Exercise 11

The complete program in Section 6.2. Expected: cosine `1.0` for `[1, 1]` and `[10, 10]`; both unit vectors `[0.70710678 0.70710678]`; for \(A = [1, 0]\) and multiples of \(B = [1, 1]\): `+0.7071` (scale 1 and 10), `-0.7071` (scale −2), undefined (scale 0); and `-1.0` for `[1, 1]` against `-10 × [1, 1]`. **Why.** Positive scaling keeps the cosine; negative scaling flips its sign; zero makes it undefined. **Verify** with `ch2_cosine_magnitude_invariance.py`.

### Exercise 12

The complete program in Section 6.5. Expected: `cosine_similarity(A, B) = 0.7071067811865475` (angle `45.00` degrees) and `None` for the zero vector. Table values: 0° → `1`; 90° → `0`; 180° → `-1`. **Verify** with `ch2_cosine_similarity.py`.

### Exercise I1 — displacement and distance

**By hand.** From `7` to `-2`: \(-2 - 7 = -9\). From `-2` to `7`: \(7 - (-2) = 7 + 2 = +9\). Distance: `9`.

**Implement.**
Run the companion program `ch2_exercise_i1_displacement_and_distance.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
displacement 7 -> -2 = -9
displacement -2 -> 7 = 9
distance = 9
```

```python
start = 7
end = -2
print("displacement 7 -> -2 =", end - start)
print("displacement -2 -> 7 =", start - end)
print("distance =", abs(end - start))
```

### Exercise I2 — radians and cosines

**By hand.** \(30° = 30 \times \pi/180 = \pi/6 \approx 0.5236\); \(60° = \pi/3 \approx 1.0472\); \(120° = 2\pi/3 \approx 2.0944\).

**Implement.**
Run the companion program `ch2_exercise_i2_radians_and_cosines.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
 30 degrees = 0.5236 radians, cos = +0.8660
 60 degrees = 1.0472 radians, cos = +0.5000
120 degrees = 2.0944 radians, cos = -0.5000
wrong: math.cos(60) = -0.9524
```

**Why.** `math.cos` expects radians. `math.cos(60)` computes the cosine of 60 *radians* (almost ten full turns), not 60 degrees.

```python
import math
for degrees in [30, 60, 120]:
    radians = math.radians(degrees)
    print(f"{degrees:3d} degrees = {radians:.4f} radians, cos = {math.cos(radians):+.4f}")
print("wrong: math.cos(60) =", round(math.cos(60), 4))
```

### Exercise I3 — reversed inputs

**Prediction.** The shape stays `(2,)`. **By hand:** \(0.5 \times 0.8 + (-0.2) \times 0.6 + 0.10 = 0.40 - 0.12 + 0.10 = 0.38\).

**Implement.**
Run the companion program `ch2_exercise_i3_reversed_inputs.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
shapes: (2,) (2,)
z correct  = 0.24
z reversed = 0.38
```

**Why.** The neuron now multiplies redness by the mass weight and mass by the redness weight. Nothing in the shape reveals the mistake; only the meaning of each slot does.

```python
import numpy as np
w = np.array([0.5, -0.2])
b = 0.10
x_neuron = np.array([0.6, 0.8])
x_reversed = x_neuron[::-1]
print("shapes:", x_neuron.shape, x_reversed.shape)
print("z correct  =", round(float(np.dot(w, x_neuron) + b), 12))
print("z reversed =", round(float(np.dot(w, x_reversed) + b), 12))
```

### Exercise I4 — indexing a weight matrix

**Implement.**
Run the companion program `ch2_exercise_i4_matrix_indexing.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
W[2, 0] = 0.0
W[1] = [0.2 0.8]
W[:, 0] = [1.  0.2 0. ]
parameters for 4 neurons x 3 inputs = 16
```

**Interpretation.** `W[2, 0]` is \(W_{31}\): the weight from normalized mass to neuron 3. `W[1]` is row 2: both weights of neuron 2. `W[:, 0]` is column 1: the weights attached to normalized mass in all three neurons. A layer of 4 neurons with 3 inputs has \(4 \times 3 = 12\) weights plus 4 biases: **16** trainable parameters.

```python
import numpy as np
W = np.array([[1.0, -0.5], [0.2, 0.8], [0.0, 1.0]])
print("W[2, 0] =", W[2, 0])
print("W[1] =", W[1])
print("W[:, 0] =", W[:, 0])
neurons = 4
inputs = 3
print("parameters for 4 neurons x 3 inputs =", neurons * inputs + neurons)
```

### Exercise I5 — same length, different direction

**By hand.** \(\|\mathbf{u}\| = \sqrt{9 + 16} = 5\); \(\|\mathbf{v}\| = \sqrt{16 + 9} = 5\). Dot product: \(3 \times 4 + 4 \times (-3) = 12 - 12 = 0\). Cosine: \(0 / (5 \times 5) = 0\) — perpendicular. Difference: \([3 - 4,\; 4 - (-3)] = [-1, 7]\); distance \(\sqrt{1 + 49} = \sqrt{50} = 5\sqrt{2} \approx 7.0711\).

**Implement.**
Run the companion program `ch2_exercise_i5_euclidean_length.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
length u = 5.0
length v = 5.0
dot u.v = 0.0
cosine = 0.0
u - v = [-1.  7.]
distance = 7.0711
```

**Why.** Identical lengths do not imply similar directions: these two vectors are as different in direction as two vectors can be without pointing partly against each other.

```python
import numpy as np
u = np.array([3.0, 4.0])
v = np.array([4.0, -3.0])
print("length u =", float(np.linalg.norm(u)))
print("length v =", float(np.linalg.norm(v)))
print("dot u.v =", float(np.dot(u, v)))
print("cosine =", float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))))
print("u - v =", u - v)
print("distance =", round(float(np.linalg.norm(u - v)), 4))
```

### Exercise I6 — vector operations

**By hand.** \(\mathbf{p} + \mathbf{q} = [4, 1]\); \(\mathbf{p} - \mathbf{q} = [-2, 3]\); \(-2\mathbf{p} = [-2, -4]\); \(0\mathbf{p} = [0, 0]\); \(\mathbf{p} \odot \mathbf{q} = [1 \times 3,\; 2 \times (-1)] = [3, -2]\); \(\mathbf{p} \cdot \mathbf{q} = 3 + (-2) = 1\).

**Implement.**
Run the companion program `ch2_exercise_i6_vector_operations.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
p + q = [4. 1.]
p - q = [-2.  3.]
-2p   = [-2. -4.]
0p    = [0. 0.]
p * q = [ 3. -2.]
p . q = 1.0
```

**Why.** All results are vectors except the dot product, which is a scalar (Section 4.2).

```python
import numpy as np
p = np.array([1.0, 2.0])
q = np.array([3.0, -1.0])
print("p + q =", p + q)
print("p - q =", p - q)
print("-2p   =", -2 * p)
print("0p    =", 0 * p)
print("p * q =", p * q)
print("p . q =", float(np.dot(p, q)))
```

### Exercise I7 — a rectangular product

**Dimension rule.** `(2, 3) @ (3,)`: inner sizes 3 and 3 match, so the result has shape `(2,)`. **By hand.** Row 1: \(1 \times 2 + 0 \times 1 + 2 \times 0 = 2\). Row 2: \(-1 \times 2 + 3 \times 1 + 1 \times 0 = -2 + 3 + 0 = 1\). So \(M\mathbf{v} = [2, 1]\). `M @ M` would be `(2, 3) @ (2, 3)`: inner sizes 3 and 2 differ, so it is undefined.

**Implement.**
Run the companion program `ch2_exercise_i7_rectangular_product.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
M shape (2, 3)  v shape (3,)
M @ v = [2. 1.]
M @ M is undefined: inner sizes 3 and 2 differ
```

**New detail.** `except ValueError:` without `as exc` catches the error without storing it, when we do not need its message.

```python
import numpy as np
M = np.array([[1.0, 0.0, 2.0], [-1.0, 3.0, 1.0]])
v = np.array([2.0, 1.0, 0.0])
print("M shape", M.shape, " v shape", v.shape)
print("M @ v =", M @ v)
try:
    M @ M
except ValueError:
    print("M @ M is undefined: inner sizes 3 and 2 differ")
```

### Exercise I8 — tensor shapes

**Prediction.** Size \(4 \times 3 \times 2 = 24\); `T[0]` has shape `(3, 2)`; `(6, 4)` is possible (24 entries); `(5, 5)` is not (25 entries).

**Implement.**
Run the companion program `ch2_exercise_i8_tensor_shapes.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
size = 24
T[0] shape = (3, 2)
reshape (6, 4): (6, 4)
reshape (5, 5) fails with ValueError
```

**Why the error type matters.** As in Section 4.6, the reliable check is the **type** of the failure (`ValueError`), not the exact wording of the message, because message text can change between NumPy versions.

```python
import numpy as np
T = np.arange(24).reshape(4, 3, 2)
print("size =", T.size)
print("T[0] shape =", T[0].shape)
print("reshape (6, 4):", T.reshape(6, 4).shape)
try:
    T.reshape(5, 5)
except ValueError as exc:
    print("reshape (5, 5) fails with", type(exc).__name__)
```

### Exercise I9 — cosine under scaling

**By hand.** Dot product \(2 \times 1 + 1 \times 3 = 5\); \(\|\mathbf{u}\| = \sqrt{5} \approx 2.2361\); \(\|\mathbf{v}\| = \sqrt{10} \approx 3.1623\); product \(\sqrt{50} \approx 7.0711\); cosine \(5 / 7.0711 \approx 0.7071\) (45°). **Predictions:** \(3\mathbf{v}\): unchanged, `0.7071`; \(-\mathbf{v}\): sign flips, `-0.7071` (not −1); \(0\mathbf{v}\): undefined.

**Implement.**
Run the companion program `ch2_exercise_i9_cosine_similarity_scaling.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
cos(u, v)  = 0.7071
cos(u, 3v) = 0.7071
cos(u, -v) = -0.7071
cos(u, 0v) = None
```

```python
import numpy as np

def cosine_similarity(u, v):
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))

u = np.array([2.0, 1.0])
v = np.array([1.0, 3.0])
print("cos(u, v)  =", round(cosine_similarity(u, v), 4))
print("cos(u, 3v) =", round(cosine_similarity(u, 3 * v), 4))
print("cos(u, -v) =", round(cosine_similarity(u, -1 * v), 4))
print("cos(u, 0v) =", cosine_similarity(u, 0 * v))
```

### Exercise 13 — display versus neuron vectors

**By hand.** Correct: \(0.5 \times 0.6 + (-0.2) \times 0.8 + 0.10 = 0.24\). Mistaken: \(0.5 \times 0.24 + (-0.2) \times 0.70 + 0.10 = 0.12 - 0.14 + 0.10 = 0.08\).

**Implement.**
Run the companion program `ch2_exercise_13_display_versus_neuron_vectors.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
same vector? False
shape check passes for x_neuron?  True
shape check passes for x_display? True
z from x_neuron  = 0.24 (the continuity score)
z from x_display = 0.08 (WRONG input: never done in this Manual)
normalize_mass(0.24) = 0.28 (not 0.6)
```


**Interpretation.** Both programs run, both inputs have shape `(2,)`, and the shape check passes for both.
 Python accepts the mistaken input because it is syntactically and structurally valid. The error is in **meaning**: `x_display` holds a mass in kilograms, while the neuron was built for a normalized mass. **A program can run successfully and still be scientifically invalid.** No shape check can catch this, because the two inputs have identical structure; only clear definitions and naming — `x_display` versus `x_neuron` — protect against it. (`0.24` kg and `z = 0.24` merely print alike.)

```python
import numpy as np

def normalize_mass(m_kg, m_min=0.10, m_max=0.60):
    return float(np.clip((m_kg - m_min) / (m_max - m_min), 0.0, 1.0))

def shape_check(x):
    return x.shape == (2,)

x_display = np.array([0.24, 0.70])   # [mass in kg, redness] - for humans
x_neuron = np.array([0.6, 0.8])      # [normalized mass, redness] - fed to the neuron
w = np.array([0.5, -0.2])
b = 0.10

print("same vector?", np.array_equal(x_display, x_neuron))
print("shape check passes for x_neuron? ", shape_check(x_neuron))
print("shape check passes for x_display?", shape_check(x_display))
z_right = float(np.dot(w, x_neuron) + b)
z_wrong = float(np.dot(w, x_display) + b)   # the mistake this exercise warns about
print("z from x_neuron  =", round(z_right, 12), "(the continuity score)")
print("z from x_display =", round(z_wrong, 12), "(WRONG input: never done in this Manual)")
print("normalize_mass(0.24) =", round(normalize_mass(0.24), 12), "(not 0.6)")
assert abs(z_right - 0.24) < 1e-12
assert abs(z_wrong - 0.08) < 1e-12
```

### Exercise 14 — feature sufficiency

**Implement.**
Run the companion program `ch2_exercise_14_feature_sufficiency.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
object           label  redness-only  redness+sweetness
red apple            1             1                  1
tomato               0             1                  0
sweeter tomato       0             1                  1
greener apple        1             0                  0
correct answers: redness-only 1 of 4, redness+sweetness 2 of 4
```

**Interpretation.** Adding sweetness fixed one collision (the tomato) but not another: the sweeter tomato is still accepted. Its feature vector is **not** identical to the red apple's — its sweetness is `0.55`, the apple's `0.60` — so this is not a *feature collision*. It is a *decision collision*: both objects pass the rule's thresholds (redness above `0.5`, sweetness above `0.4`), so the rule gives them the same decision even though their features differ. A rule with a different sweetness threshold could separate them; identical feature vectors could never be separated. Neither rule accepts the greener apple. **Adding features does not guarantee reliable recognition**: a feature helps only when it carries information that separates the cases, and the rule must also use that information well.

```python
import numpy as np

# [mass_kg, redness, sweetness_index] - illustrative, not measured.
objects = [
    ("red apple",      np.array([0.24, 0.70, 0.60]), 1),
    ("tomato",         np.array([0.24, 0.70, 0.15]), 0),
    ("sweeter tomato", np.array([0.24, 0.70, 0.55]), 0),
    ("greener apple",  np.array([0.20, 0.30, 0.55]), 1),
]

def rule_redness_only(v):
    if v[1] > 0.5:
        return 1
    return 0

def rule_redness_and_sweetness(v):
    if v[1] > 0.5 and v[2] > 0.4:
        return 1
    return 0

correct_one = 0
correct_two = 0
print("object           label  redness-only  redness+sweetness")
for name, v, label in objects:
    one = rule_redness_only(v)
    two = rule_redness_and_sweetness(v)
    if one == label:
        correct_one += 1
    if two == label:
        correct_two += 1
    print(f"{name:16s} {label:5d}  {one:12d}  {two:17d}")
print(f"correct answers: redness-only {correct_one} of 4, redness+sweetness {correct_two} of 4")
```

### Exercise 15 — training versus inference

**Implement.**
Run the companion program `ch2_exercise_15_training_versus_inference.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
after training: w = [-0.2  0.8]  b = -0.5
training data unchanged by training? True
before inference: w = [-0.2  0.8]  b = -0.5
inference unseen A [0.55 0.85]: z = +0.07 -> prediction 1
inference unseen B [0.45 0.05]: z = -0.55 -> prediction 0
after inference:  w = [-0.2  0.8]  b = -0.5
parameters unchanged by inference? True
```


**By hand.** Unseen A: \(-0.2 \times 0.55 + 0.8 \times 0.85 - 0.5 = -0.11 + 0.68 - 0.50 = 0.07\). Unseen B: \(-0.2 \times 0.45 + 0.8 \times 0.05 - 0.5 = -0.09 + 0.04 - 0.50 = -0.55\).

**Interpretation.** During **training**, `w` and `b` changed (from `[0, 0]` and `0` to `[-0.2, 0.8]` and `-0.5`); `x` and `y*` did not. Keep two ideas apart: the **training dataset** is the fixed collection of four labelled rows, unchanged throughout; at each step only **one sample** from it is presented to the neuron. During **inference** nothing changed. The two unseen points have **no independently established labels**, so their predictions (`1` and `0`) are inference demonstrations, not evidence of generalization. This is a separate toy neuron; the continuity `w = [0.5, -0.2]`, `b = 0.10` is not altered.

```python
import numpy as np

# Same illustrative binary table as Sections 7.3 and 7.4 (not measured data).
X = np.array([[0.6, 0.8], [0.5, 0.0], [0.4, 0.1], [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

def train(X, y_star, eta=0.5, max_epochs=7):
    w = np.array([0.0, 0.0])
    b = 0.0
    for epoch in range(max_epochs):
        mistakes = 0
        for x, y in zip(X, y_star):
            error = int(y) - predict(x, w, b)
            if error != 0:
                mistakes += 1
                w = w + eta * error * x
                b = b + eta * error
        if mistakes == 0:
            break
    return w, b

X_before = X.copy()
y_before = y_star.copy()
w, b = train(X, y_star)                       # TRAINING changes w and b
print("after training: w =", np.round(w, 3), " b =", round(float(b), 3))
print("training data unchanged by training?",
      np.array_equal(X, X_before) and np.array_equal(y_star, y_before))

w_fixed = w.copy()
b_fixed = b
print("before inference: w =", np.round(w, 3), " b =", round(float(b), 3))
for name, x_new in [("unseen A", np.array([0.55, 0.85])), ("unseen B", np.array([0.45, 0.05]))]:
    z = float(np.dot(w, x_new) + b)
    print(f"inference {name} {x_new}: z = {z:+.2f} -> prediction {predict(x_new, w, b)}")
print("after inference:  w =", np.round(w, 3), " b =", round(float(b), 3))
print("parameters unchanged by inference?",
      np.array_equal(w, w_fixed) and b == b_fixed)
```

### Exercise 16 — sigmoid behaviour

**Implement.**
Run the companion program `ch2_exercise_16_sigmoid_behaviour.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
e = 2.71828
e^(-0.24) = 0.7866
1 + e^(-0.24) = 1.7866
sigma(0.24) = 0.559714 = 55.97%
sigma(0) = 0.5
  z = -10   sigma = 0.000045
  z =  -6   sigma = 0.002473
  z =  -4   sigma = 0.017986
  z =  -2   sigma = 0.119203
  z =  +0   sigma = 0.500000
  z =  +2   sigma = 0.880797
  z =  +4   sigma = 0.982014
  z =  +6   sigma = 0.997527
  z = +10   sigma = 0.999955
sigma(10) < 1 ? True
sigma(40) as stored = 1.0
```


**Interpretation.** For any finite \(z\), the quantity \(e^{-z}\) is a positive number, so the denominator \(1 + e^{-z}\) is **greater than 1** and \(\sigma(z) < 1\). It is also a finite number, so \(\sigma(z) > 0\). As \(z\) grows, \(e^{-z}\) shrinks toward 0 and \(\sigma(z)\) creeps toward 1; as \(z\) becomes very negative, \(e^{-z}\) grows without limit and \(\sigma(z)\) creeps toward 0. The curve **approaches 0 and 1 without ever reaching them** for finite real inputs (Figure 2.41). Why then does the laboratory print `1.0` for \(\sigma(40)\)? The true value is about \(1 - 4 \times 10^{-18}\). Ordinary binary floating-point numbers are not decimal storage; their precision corresponds to roughly 15–17 significant decimal digits, and near 1 the next representable number above 1 is about \(1 + 2.2 \times 10^{-16}\). The small number \(e^{-40} \approx 4.25 \times 10^{-18}\) can itself be represented, but when it is **added** to 1 the exact sum \(1 + e^{-40}\) lies far closer to 1 than to any other representable number, so the denominator is **rounded** to exactly `1.0`, and the printed result is `1.0`. That is a limit of finite-precision arithmetic, not of the mathematics. Chapter Three explains why this S-shape is useful.

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z = 0.24
e_neg = math.exp(-z)            # e raised to the power -z
denominator = 1.0 + e_neg
a = 1.0 / denominator           # a = sigma(z)
print("e =", round(math.e, 5))
print("e^(-0.24) =", round(e_neg, 4))
print("1 + e^(-0.24) =", round(denominator, 4))
print("sigma(0.24) =", round(a, 6), "=", f"{100 * a:.2f}%")
print("sigma(0) =", sigmoid(0.0))
for value in [-10, -6, -4, -2, 0, 2, 4, 6, 10]:
    print(f"  z = {value:+3d}   sigma = {sigmoid(value):.6f}")
print("sigma(10) < 1 ?", sigmoid(10) < 1.0)
print("sigma(40) as stored =", sigmoid(40))
assert abs(a - 0.5597136492671929) < 1e-12
```

### Exercise 17 — competing objectives

**Implement.**
Run the companion program `ch2_exercise_17_competing_objectives.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
bias change   z      a         L(target 1)  L(target 0)  total
+0.00         0.24  0.559714  0.193852     0.313279     0.507131
-0.24         0.00  0.500000  0.250000     0.250000     0.500000
-0.20         0.04  0.509999  0.240101     0.260099     0.500200
+0.20         0.44  0.608259  0.153461     0.369979     0.523440
```

**By hand (first row).** \(a \approx 0.559714\). Target 1: \((0.559714 - 1)^2 = (-0.440286)^2 \approx 0.193852\). Target 0: \((0.559714 - 0)^2 \approx 0.313279\). Total \(\approx 0.507131\).

**Complete-square form of the collective introductory meter** (C2-170).

\[
L_{\mathrm{total}}=(a-1)^2+a^2=2a^2-2a+1=2(a-0.5)^2+0.5.
\]

The minimum value on this two-target toy is therefore \(0.5\), attained at \(a=0.5\).

**Interpretation.** This is **one prediction compared with two hypothetical targets** — as if the same input had been labelled "apple" by one person and "not-apple" by another — not two different fruits. Raising the bias helps target 1 (`0.193852 → 0.153461`) but hurts target 0 (`0.313279 → 0.369979`), and the **total gets worse** (`0.523440`). Lowering it does the opposite, and the total improves; the total is smallest, `0.5`, when \(a = 0.5\) (bias change `-0.24`, so \(z = 0\)), the point where the two curves of Figure 2.42 cross. No single output satisfies both targets. That is why training is defined by a **collective objective** — the error added up (or averaged) over many examples — and seeks the parameters that make that total small. How to find them systematically (gradients) is Chapter Four.

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def squared_loss(a, y_star):          # the introductory meter L = (a - y*)^2
    return (a - y_star) ** 2

print("bias change   z      a         L(target 1)  L(target 0)  total")
for change in [0.0, -0.24, -0.2, 0.2]:
    z = 0.24 + change
    a = sigmoid(z)
    loss_1 = squared_loss(a, 1.0)
    loss_0 = squared_loss(a, 0.0)
    print(f"{change:+.2f}         {z:.2f}  {a:.6f}  {loss_1:.6f}     {loss_0:.6f}     {loss_1 + loss_0:.6f}")
```

### Exercise 18 — final integrative laboratory

**Implement.**
Run the companion program `ch2_exercise_18_final_integrative_laboratory.py`. The expected computational output and scientific interpretation remain below.


**Expected output:**

```text
features: normalized mass (range 0.10-0.60 kg, clipped), redness score 0-1
untrained continuity neuron (decide apple if score > 50%):
  Apple         z = 0.24  apple score = 55.97%  decision = 1  label = 1
  Banana        z = 0.35  apple score = 58.66%  decision = 1  label = 0
  Orange        z = 0.28  apple score = 56.95%  decision = 1  label = 0
  Another apple z = 0.12  apple score = 53.00%  decision = 1  label = 1
untrained correct: 2 of 4
training stopped after epoch 3
final w = [-0.2  0.8]  b = -0.5
boundary: x2 = 0.250 * x1 + 0.625
unseen [0.55 0.85]: z = +0.07 -> prediction 1
```

**By hand (step 2).** Orange: \(0.5 \times 0.4 + (-0.2) \times 0.1 + 0.10 = 0.20 - 0.02 + 0.10 = 0.28\). Another apple: \(0.5 \times 0.4 + (-0.2) \times 0.9 + 0.10 = 0.20 - 0.18 + 0.10 = 0.12\). **Step 4.** Solving \(w_1x_1 + w_2x_2 + b = 0\) for \(x_2\) (allowed because \(w_2 \ne 0\)): \(x_2 = -(w_1/w_2)\,x_1 - b/w_2 = -(-0.2/0.8)\,x_1 - (-0.5/0.8) = 0.25\,x_1 + 0.625\).

**Step 6 — what has been established.**
- The arithmetic of a single neuron: weighted sum, bias, score, threshold.
- The untrained continuity neuron calls every fruit an apple (2 of 4 correct by coincidence), so it fails to distinguish apples from non-apples on this four-example teaching set. (That is a narrow result about these four rows; it is not a general test of fruit recognition.)
- The toy perceptron fits all four training rows after 12 presentations and 5 updates, ending with \(\mathbf{w} = [-0.2, 0.8]\), \(b = -0.5\) and boundary \(x_2 = 0.25\,x_1 + 0.625\).
- The four training points are linearly separable.
- Inference leaves the parameters unchanged.

**What remains unknown.**
- How accurate the trained model is on new, labelled fruit (generalization was not measured).
- Whether the unseen point `[0.55, 0.85]` really is an apple — no label exists.
- Whether two features suffice for real fruit (the tomato collision of Section 1.4 suggests not).
- How robust the result is: the apple's score \(z = 0.02\) lies very near the boundary, and a different presentation order could give different parameters.
- How the redness feature would actually be measured.
- Nothing here bears on the measured Chapter Zero scores (95% / 60% / 100%), which remain unchanged.
:::

```python
import math
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

names = ["Apple", "Banana", "Orange", "Another apple"]
X = np.array([[0.6, 0.8], [0.5, 0.0], [0.4, 0.1], [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

# Step 1: features
print("features: normalized mass (range 0.10-0.60 kg, clipped), redness score 0-1")

# Step 2: untrained continuity neuron
w0 = np.array([0.5, -0.2])
b0 = 0.10
correct = 0
print("untrained continuity neuron (decide apple if score > 50%):")
for name, x, y in zip(names, X, y_star):
    z = float(np.dot(w0, x) + b0)
    score = sigmoid(z)
    decision = 0
    if score > 0.5:
        decision = 1
    if decision == y:
        correct += 1
    print(f"  {name:13s} z = {z:.2f}  apple score = {100 * score:.2f}%  decision = {decision}  label = {y}")
print(f"untrained correct: {correct} of 4")

# Step 3: train the toy perceptron
eta = 0.5
w = np.array([0.0, 0.0])
b = 0.0
for epoch in range(1, 8):
    mistakes = 0
    for x, y in zip(X, y_star):
        error = int(y) - predict(x, w, b)
        if error != 0:
            mistakes += 1
            w = w + eta * error * x
            b = b + eta * error
    if mistakes == 0:
        break
print("training stopped after epoch", epoch)

# Step 4: parameters and boundary  (w1*x1 + w2*x2 + b = 0  ->  x2 = -(w1/w2)*x1 - b/w2)
print("final w =", np.round(w, 3), " b =", round(b, 3))
print(f"boundary: x2 = {-w[0] / w[1]:.3f} * x1 + {-b / w[1]:.3f}")

# Step 5: inference on an unseen point (no label exists)
unseen = np.array([0.55, 0.85])
z_unseen = float(np.dot(w, unseen) + b)
print(f"unseen {unseen}: z = {z_unseen:+.2f} -> prediction {predict(unseen, w, b)}")
```

## Knowledge Map companion exercise solutions

### KM-E1 — Transpose of a tall matrix (Knowledge Map E1)

**By hand.** \(A\) has shape \((3,2)\). Its transpose swaps rows and columns:
\[
A^{\top}=\begin{bmatrix}0&2&4\\1&3&5\end{bmatrix},
\]
shape \((2,3)\). Check: entry \(A_{32}=5\) becomes \(A^{\top}_{23}=5\).

**Program.** `km_m1_transpose.py` (and the same identity \((A^{\top})^{\top}=A\)).

**Section reference:** Chapter Two §3.3; Knowledge Map M1.


### KM-E2 — Rotation preserves length (Knowledge Map E2)

**By hand.** \(R(90^\circ)=\begin{bmatrix}\cos 90^\circ&-\sin 90^\circ\\\sin 90^\circ&\cos 90^\circ\end{bmatrix}=\begin{bmatrix}0&-1\\1&0\end{bmatrix}\).
\[
R(90^\circ)\begin{bmatrix}1\\0\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}.
\]
Length: \(\|(0,1)\|=\sqrt{0+1}=1=\|(1,0)\|\). Rotation preserves Euclidean length.

**Program.** `km_m2_trigonometry_rotation.py`.

**Section reference:** Chapter Two §4.4; Knowledge Map M2.

