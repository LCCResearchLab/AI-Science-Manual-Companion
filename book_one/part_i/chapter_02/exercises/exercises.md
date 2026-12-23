# Chapter Two — Exercises

**Solutions:** [`../solutions/exercise_solutions.md`](../solutions/exercise_solutions.md)

---

## Practical Exercises

The exercises are arranged in three levels. **Reproducing** the chapter's programs is only the first stage of learning; the second level asks you to apply the same methods to new numbers, and the third asks you to investigate scientific questions. Solve each exercise yourself — by hand first where a calculation is involved — before reading the worked solution in `../solutions/exercise_solutions.md`.

### Level 1 — Guided exercises (reproduce and check)

1. Build the motivation pipeline in code: features → vector → print shape.
2. Create a scalar, a vector, a matrix and a small 3-axis tensor; print each shape and one tensor slice.
3. Add `[2, 0.5]` and `[0.5, 2]`; subtract the second from the first; scale the first by `3`, `-3` and `0`.
4. Reproduce the weighted sum `0.14` and `z = 0.24` by hand and in Python.
5. Compute Section 4.3's `W x` by hand and with `@`; then add the bias vector `[0.10, -0.05]`.
6. Using `A` and `B` from Section 4.4, compute `AB` and `BA` by hand and with a complete Python program, and note that they differ.
7. Demonstrate `*` versus `@` on the same matrices `A` and `B`.
8. Catch a matmul `ValueError` and correct it; print the error type.
9. Compute `||[0.24, 0.70]||` and the distance to `[0.35, 0.90]`; check that the distance is symmetric.
10. Show feature scaling changing distance, using kilograms, grams and normalized mass.
11. Normalize `[1, 1]` and `[10, 10]`; show cosine similarity `1`; then show what negative and zero scaling do.
12. Compute the cosine similarity for `[1, 0]` and `[1, 1]` and the angle it corresponds to; handle the zero-vector case; state the cosine values at 0°, 90° and 180°.

### Level 2 — Independent application (new numbers)

**I1. Displacement and distance.** Points sit at `7` and `-2`. By hand and in Python, compute both displacements and the distance.

**I2. Radians and cosines.** Convert 30°, 60° and 120° to radians (exact and decimal) and compute their cosines with Python. Explain why `math.cos(60)` gives the wrong answer for 60°.

**I3. Predict, execute, explain.** Predict what happens if the components of `x_neuron` are reversed to `[0.8, 0.6]` and fed to the continuity neuron. Does the shape change? Compute `z` by hand and in Python, and explain what has gone wrong.

**I4. Indexing a weight matrix.** For `W = [[1.0, -0.5], [0.2, 0.8], [0.0, 1.0]]`, retrieve `W[2, 0]`, row `W[1]` and column `W[:, 0]`. Give the mathematical (one-based) name of each and say what each means in the layer of Section 3.3. How many trainable parameters would a layer of 4 neurons with 3 inputs each have, including biases?

**I5. Same length, different direction.** For `u = [3, 4]` and `v = [4, -3]`, compute both lengths, the dot product, the cosine similarity and the distance, by hand and in Python.

![Figure 2.40 — Independent practice: u = (3, 4) and v = (4, −3) drawn on equal axes. Both have length 5; they are perpendicular (dot product 0, cosine 0); the distance between their tips is √50 ≈ 7.0711.](../figures/ch2_v36_fig27_independent_vectors.png)

**I6. Vector operations.** For `p = [1, 2]` and `q = [3, -1]`, compute `p + q`, `p - q`, `-2p`, `0p`, the element-wise product `p ⊙ q` and the dot product `p · q`. Which results are vectors and which are scalars?

**I7. A rectangular product.** For `M = [[1, 0, 2], [-1, 3, 1]]` and `v = [2, 1, 0]`, use the dimension rule to predict the shape of `M v`, compute it by hand, and check with `@`. Is `M @ M` defined? Why or why not?

**I8. Tensor shapes.** For `T = np.arange(24).reshape(4, 3, 2)`, predict the size, the shape of `T[0]`, and whether reshapes to `(6, 4)` and `(5, 5)` are possible. Check in Python, catching any error.

**I9. Cosine under scaling.** For `u = [2, 1]` and `v = [1, 3]`, compute the cosine similarity by hand. Then predict and check the cosine of `u` with `3v`, with `-v` and with `0v`.

### Level 3 — Scientific investigation

13. **Display versus neuron vectors: when a correct program is scientifically wrong.** Build `x_display = [0.24, 0.70]` and `x_neuron = [0.6, 0.8]`. Show they are different vectors with the **same shape**. Compute the continuity `z` from `x_neuron`, then compute what `z` *would* be if `x_display` were fed in by mistake. Write a shape check that both inputs pass. Explain why Python accepts both, and why no shape check can catch this error.
14. **Feature sufficiency: four objects, two rules.** Using `[mass_kg, redness, sweetness_index]`, build the red apple `[0.24, 0.70, 0.60]`, the tomato `[0.24, 0.70, 0.15]`, a sweeter tomato `[0.24, 0.70, 0.55]` and the greener apple `[0.20, 0.30, 0.55]`. Apply the redness-only rule and the combined redness-and-sweetness rule of Section 1.4 to all four. Tabulate the results against the correct labels and explain what the table shows about adding features.
15. **Training versus inference.** Train the toy perceptron of Section 7.4 on the four-row table, then run inference on the unseen points `[0.55, 0.85]` and `[0.45, 0.05]`. Print their scores `z`, the parameters before and after inference, and whether the training data changed. Say which of `x`, `y*`, `w`, `b` changed during training and which during inference, and explain why the two unseen predictions are not evidence of generalization.
16. **Sigmoid behaviour.** Starting only from the formula in the Section 4.2 preview box, compute `e^(-0.24)`, `1 + e^(-0.24)` and `σ(0.24)` step by step with `math.exp`; check `σ(0) = 0.5`; then tabulate `σ(z)` for `z = -10, -6, -4, -2, 0, 2, 4, 6, 10`. Explain why `σ(z)` approaches `0` and `1` without ever reaching them for finite inputs — and why Python nevertheless prints `1.0` for `σ(40)`. Use Figure 2.41.

![Figure 2.41 — Sigmoid preview. The S-shaped curve σ(z) = 1/(1 + e^(−z)) for z from −8 to 8 approaches the dashed lines at 0 and 1 without reaching them; σ(0) = 0.5 and the continuity point σ(0.24) ≈ 0.5597 are marked, with a zoom near z = 0.24 and a table of values from z = −10 to z = 10. Full treatment in Chapter Three.](../figures/ch2_v36_fig31_sigmoid_preview.png)

17. **Competing objectives.** Take the single continuity prediction `a = σ(0.24) ≈ 0.559714`. Compare it with **two hypothetical targets** for the same prediction — `y* = 1` and `y* = 0` (two targets, not two fruits). Compute the squared loss for each, and their total. Then change the bias by `-0.24`, `-0.2` and `+0.2` and recompute. Which change lowers each individual loss, and which lowers the total? Explain why training needs an objective defined over many examples together. Use Figure 2.42.

![Figure 2.42 — Competing loss objectives. For one prediction a (horizontal axis, 0 to 1), the loss against target 1, (a − 1)², falls as a rises, while the loss against target 0, a², rises. Raising b from 0.10 to 0.30 moves a from 0.5597 to 0.6083: the target-1 loss drops from 0.193852 to 0.153461 and the target-0 loss rises from 0.313279 to 0.369979. The table also lists b = −0.10.](../figures/ch2_v36_fig32_competing_loss_objectives.png)

18. **Final integrative laboratory — four fruits from start to finish.** Using the four-row table of Section 7.3:
    1. State the features, their units and scales (including the normalization range for mass).
    2. Compute the **untrained** continuity neuron's `z` and apple score for all four fruits, and count how many it classifies correctly with the 50% threshold.
    3. Train the toy perceptron of Section 7.4.
    4. Report the final parameters and the decision boundary equation.
    5. Run inference on the unseen point `[0.55, 0.85]`.
    6. Write two short lists: what this laboratory **has established**, and what remains **unknown**.

## Knowledge Map companion exercises

### KM-E1 — Transpose of a tall matrix (Knowledge Map E1)

Write the transpose \(A^{\top}\) of
\[
A=\begin{bmatrix}0&1\\2&3\\4&5\end{bmatrix}.
\]
State the shape of \(A\) and of \(A^{\top}\). Then verify with the companion program `km_m1_transpose.py` using this matrix (or by hand and with NumPy). Manual back-reference: Chapter Two §3.3 / Knowledge Map M1.


### KM-E2 — Rotation preserves length (Knowledge Map E2)

Show that \(\|R(90^\circ)(1,0)\|=1\), where \(R(\theta)\) is the planar rotation matrix of §4.4 / Knowledge Map M2. Compute \(R(90^\circ)(1,0)\) by hand, then check the length. Verify with `km_m2_trigonometry_rotation.py`. Manual back-reference: Chapter Two §4.4.

