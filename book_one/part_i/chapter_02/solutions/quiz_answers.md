# Chapter Two — Quiz Answers

Open this file only after attempting [`../quizzes/quizzes.md`](../quizzes/quizzes.md).

Each answer includes the correct result, a plain-English explanation, calculations when needed, and a book section reference.

---
### Q2-01 — Answer

**Correct result.** A neural network’s arithmetic acts on numbers. A fruit, image, or word must be encoded as numeric features (or embeddings) before weights and activations can process it.

**Plain English.** Computers do not “see apples”; they see vectors. Representation is the bridge from the world to the linear algebra of later chapters.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §1.2–§1.3 (computers process numbers; input definitions).


### Q2-02 — Answer

**Correct result.** A scalar is a single number; a vector is an ordered list of numbers; a matrix is a 2-D array of numbers; a tensor is a general multi-way array. A 768-component vector is called 768-dimensional because it has 768 coordinates; NumPy shape `(768,)` records that one-axis length (not a 768×something matrix).

**Plain English.** “Dimension” here means count of components. Shape `(768,)` is a 1-D array with 768 entries—not a row matrix of shape `(1,768)` unless you reshape it.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §3 (Scalars, vectors, matrices and tensors).


### Q2-03 — Answer

**Correct result.** Components are the numeric coordinates in a chosen basis/feature list; geometric direction is the arrow’s orientation in space. Two vectors can point the same way with different lengths, and high-dimensional “direction” is defined by the same formulas even when you cannot draw it.

**Plain English.** Do not confuse “the second feature equals 0.7” with “the arrow points northeast” without stating the geometry you mean.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §2.1 / §3.2 (coordinates vs geometric direction).


### Q2-04 — Answer

**Correct result.** Vector formulas (dot product, norm, cosine) are algebraic identities on components. They do not require a drawable picture; 768 components simply make a longer sum.

**Plain English.** If the algebra is valid in 2-D, the same algebra applies coordinate-wise in 768-D.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §1.5 / §3.2 (formulas beyond drawable dimensions).


### Q2-05 — Answer

**Correct result.** \([1,2,3]\cdot[0,1,-1]=-1\).

**Plain English.** Multiply matching components, then add.

**Calculation.** \[
1\cdot 0 + 2\cdot 1 + 3\cdot(-1)=0+2-3=-1.
\]

**Book reference.** Chapter Two §4.2 (Dot product).


### Q2-06 — Answer

**Correct result.** \(Wx=[6,7]\).

**Plain English.** Each output entry is a row-of-\(W\) dotted with \(x\).

**Calculation.** \[
W=\begin{bmatrix}2&0\\1&1\end{bmatrix},\quad x=\begin{bmatrix}3\\4\end{bmatrix}.
\]
First entry: \(2\cdot3+0\cdot4=6\). Second: \(1\cdot3+1\cdot4=7\). So \(Wx=[6,7]\).

**Book reference.** Chapter Two §4.3 (Matrix–vector multiplication).


### Q2-07 — Answer

**Correct result.** \(\|[3,4]\|=5\). The formula is the Pythagorean length \(\sqrt{3^2+4^2}\).

**Plain English.** Euclidean length treats components as orthogonal legs of a right triangle in that coordinate system.

**Calculation.** \(\sqrt{3^2+4^2}=\sqrt{9+16}=\sqrt{25}=5\).

**Book reference.** Chapter Two §5.1 (Length / Euclidean norm).


### Q2-08 — Answer

**Correct result.** Cosine similarity is \(1/\sqrt{2}\approx0.7071\), corresponding to a \(45^\circ\) angle.

**Plain English.** Cosine is the normalized dot product. Equal-length axis vector and diagonal vector meet at 45°.

**Calculation.** Numerator: \(1\cdot1+0\cdot1=1\). Lengths: \(\|[1,0]\|=1\), \(\|[1,1]\|=\sqrt{2}\). Cosine \(=1/(1\cdot\sqrt{2})=1/\sqrt{2}\). Angle \(=\arccos(1/\sqrt{2})=45^\circ\).

**Book reference.** Chapter Two §6.1–§6.3 (Cosine similarity).


### Q2-09 — Answer

**Correct result.** `*` is elementwise multiplication (Hadamard); `@` is matrix multiplication. For compatible square matrices, `A*B` multiplies matching entries, while `A@B` computes row–column dots.

**Plain English.** Mixing `*` and `@` is a common silent bug: both can “run” while meaning different mathematics.

**Calculation.** Illustrate with any two same-shape matrices in the chapter laboratory: compare `A*B` entrywise against `A@B`.

**Book reference.** Chapter Two §4.5 (NumPy `*` versus `@`).


### Q2-10 — Answer

**Correct result.** NumPy raises a shape/`ValueError`-class failure when inner dimensions disagree. Checking the exception *type* (and the shapes) is more robust than matching an exact English message that can change across versions.

**Plain English.** Scientific tests should assert structure (shapes, ranks), not brittle string equality of error text.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §4.6 (Dimension mismatch).


### Q2-11 — Answer

**Correct result.** Euclidean distance depends on the numeric scale of each coordinate, so changing units (grams vs kilograms) can dominate distance. This is not true of every comparison: cosine similarity depends on direction/scale-invariant ratios of the dot product to lengths, and some metrics are designed to be scale-aware differently.

**Plain English.** Always ask: is my distance secretly a unit choice?

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §5.2–§5.3 (Distance; feature scaling and units).


### Q2-12 — Answer

**Correct result.** High cosine similarity means the vectors point in similar directions under the chosen embedding; it does not prove identical knowledge, identical training data, or identical downstream behavior.

**Plain English.** Geometry of embeddings is not a certificate of sameness of meaning.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §6.4–§6.5 (Cosine range and scientific limits).


### Q2-13 — Answer

**Correct result.** Continuity neuron quantities such as \(x_{\mathrm{neuron}}=[0.6,0.8]\), weights/bias teaching values, \(z=0.24\), and \(a=\sigma(0.24)\) are ILLUSTRATIVE continuity numbers. Chapter Zero rules-vs-learning scores cited as sealed educational measurements are MEASURED evidence and must not be silently altered.

**Plain English.** Keep provenance labels. Continuity sketches explain; sealed scores claim.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §1 / continuity notes; Chapter Zero §7 MEASURED scores.


### Q2-14 — Answer

**Correct result.** Inputs \(x_{\mathrm{neuron}}=[0.6,0.8]\); teaching weights include \(w\) components such as \(0.5\) and \(-0.2\) with bias \(0.10\) in the continuity setup; label \(y^*\) for the apple teaching is \(1\); pre-activation \(z=0.24\); output \(a=\sigma(0.24)\approx0.5597\). The weight \(0.5\) is a learned/parameter number; mass \(0.24\,\mathrm{kg}\) is a physical feature. Display features \(x_{\mathrm{display}}=[0.24,0.70]\) are never fed into the neuron that expects \(x_{\mathrm{neuron}}=[0.6,0.8]\).

**Plain English.** Two different vectors, two jobs: human-readable display vs educational neuron input. Mixing them breaks continuity.

**Calculation.** Check \(z=w\cdot x+b=0.24\) and \(a=1/(1+e^{-0.24})\\approx0.559714\).

**Book reference.** Chapter Two §7.2 / §1.3 (continuity apple neuron inventory).


### Q2-15 — Answer

**Correct result.** A deterministic predictor given identical feature vectors must output the same prediction for apple and tomato; improving the situation requires richer features or accepting an irreducible conflict. During training, parameters (weights/bias) change; during inference, parameters stay fixed and only the forward map is evaluated. A single hidden neuron should not be ontologically named “the apple neuron” as if it exclusively represents apples in a deep network.

**Plain English.** Identical inputs force identical deterministic outputs. Training edits parameters; inference uses them.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §1.3–§1.4 (identical features; training vs inference caution).


### Q2-16 — Answer

**Correct result.** \(\sigma(z)=1/(1+e^{-z})\). Here \(e\) is Euler’s number, taught fully in Chapter Three. For \(z=0.24\), \(\sigma(0.24)\\approx0.5597\). Every sigmoid “percentage” in Chapter Two is a preview, not a calibrated probability claim.

**Plain English.** Preview means: you see the shape of the squash; calibration and probability semantics come later.

**Calculation.** \(a=1/(1+e^{-0.24})\\approx0.559714\).

**Book reference.** Chapter Two §7 / sigmoid preview; Chapter Three §4–§6 for \(e\) and sigmoid.


### Q2-17 — Answer

**Correct result.** Squared loss \(L=(a-y^*)^2\) is a numeric penalty for mismatch between prediction and label. It is not a probability, not accuracy, and not yet a full training algorithm. Chapter Four explains systematic reduction via derivatives/gradients.

**Plain English.** Loss grades a prediction; it does not by itself update weights until you add a learning rule.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §7 (squared-loss preview); Chapter Four §5 for descent.


### Q2-18 — Answer

**Correct result.** Displacement from \(-4\) to \(1\) is \(+5\); from \(1\) to \(-4\) is \(-5\); distance is \(5\). Distance is an absolute length and cannot be negative.

**Plain English.** Displacement has sign; distance does not.

**Calculation.** \(1-(-4)=5\), \((-4)-1=-5\), distance \(=|5|=5\).

**Book reference.** Chapter Two §2.1 (displacement vs distance).


### Q2-19 — Answer

**Correct result.** With range \(0.10\)–\(0.60\) and clipping, \(0.62\) and \(0.80\) both clip to the top of the range, so both normalize to \(1.0\) (after mapping clipped mass into \([0,1]\)). Distinguishing information among overweight masses above \(0.60\) is lost.

**Plain English.** Clipping throws away how far past the fence a value went.

**Calculation.** Any mass \(\ge0.60\) clips to \(0.60\), then maps to the top normalized value.

**Book reference.** Chapter Two §5.3 (Feature scaling / normalization with clipping).


### Q2-20 — Answer

**Correct result.** Feature normalization rescales individual coordinates (e.g., mass into \([0,1]\)); vector normalization rescales a whole vector to unit length (divide by \(\|v\|\)).

**Plain English.** One edits features one-by-one; the other edits the vector’s overall length.

**Calculation.** Example feature: mass clipping map. Example vector: \(v/\|v\|\).

**Book reference.** Chapter Two §5.3 / §6.2 (feature normalization vs vector normalization).


### Q2-21 — Answer

**Correct result.** For \([2,0]\) and \([5,0]\), cosine similarity is \(1\) (same direction) while Euclidean distance is \(3\). Cosine ignores magnitude differences that distance reports.

**Plain English.** Parallel arrows of different lengths are cosine-identical and distance-apart.

**Calculation.** Dot \(=10\), lengths \(2\) and \(5\), cosine \(=10/10=1\); distance \(=|5-2|=3\).

**Book reference.** Chapter Two §5.2 / §6.1 (distance vs cosine on collinear vectors).


### Q2-22 — Answer

**Correct result.** Cosine similarity divides by the product of lengths; a zero vector has length \(0\), so the expression is undefined. The chapter’s safe function returns a defined sentinel/NaN-handling result rather than pretending the cosine is \(0.0\). A cosine of \(0.0\) would mean orthogonal nonzero vectors—not a zero vector.

**Plain English.** Undefined is not the same as “angle 90°.”

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §6.5 (Zero vectors and scientific limits).


### Q2-23 — Answer

**Correct result.** \(AB=\begin{bmatrix}2&1\\1&1\end{bmatrix}\) and \(BA=\begin{bmatrix}1&1\\1&2\end{bmatrix}\). Thus \(AB\\neq BA\): matrix multiplication is not commutative.

**Plain English.** Order matters for matrix products—unlike multiplying ordinary numbers.

**Calculation.** \(A=\begin{bmatrix}1&1\\0&1\end{bmatrix}\), \(B=\begin{bmatrix}1&0\\1&1\end{bmatrix}\).
\(AB=\begin{bmatrix}2&1\\1&1\end{bmatrix}\), \(BA=\begin{bmatrix}1&1\\1&2\end{bmatrix}\).

**Book reference.** Chapter Two §4.4 (Matrix–matrix multiplication; non-commutativity).


### Q2-24 — Answer

**Correct result.** An array of shape `(4,3,2)` has \(4\times3\times2=24\) entries. The first slice `T[0]` has shape `(3,2)`. It can be reshaped to `(6,4)` because \(6\times4=24\). It cannot be reshaped to `(5,5)` because \(25\neq24\).

**Plain English.** Reshape preserves the number of entries; it does not invent components.

**Calculation.** \(4\\times3\\times2=24\); \(6\\times4=24\); \(5\\times5=25\\neq24\).

**Book reference.** Chapter Two §3.4 (Tensors; shape and reshape).


### Q2-25 — Answer

**Correct result.** Original boundary \(x_2=2.5 x_1+0.5\) came from \(0.5 x_1-0.2 x_2+0.10=0\) (continuity weights). Raising bias from \(0.10\) to \(0.30\) shifts the intercept: solve \(0.5 x_1-0.2 x_2+0.30=0\\Rightarrow x_2=2.5 x_1+1.5\). The slope \(2.5\) is unchanged; the intercept changes.

**Plain English.** Bias moves the boundary without rotating it for this linear setup.

**Calculation.** From \(0.5 x_1-0.2 x_2+b=0\\Rightarrow x_2=(0.5/0.2)x_1+b/0.2=2.5 x_1+5b\). For \(b=0.30\), intercept \(1.5\).

**Book reference.** Chapter Two §7.2 (decision boundary / bias for the continuity neuron).


### Q2-26 — Answer

**Correct result.** With untrained continuity weights, the banana’s apple-score can exceed the apple’s. That shows an untrained (or poorly aligned) neuron is not a fruit recognizer—forward numbers alone are not competence.

**Plain English.** A working forward pass is not evidence of a learned concept.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §7.2 / continuity banana vs apple scores.


### Q2-27 — Answer

**Correct result.** No. Correctness on the four training rows shows fit to those rows only; generalization requires unused examples (and, later, honest protocol).

**Plain English.** Homework perfection ≠ exam proof.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §7 (toy perceptron fit vs generalization).


### Q2-28 — Answer

**Correct result.** No. \(58.66\%\) is a sigmoid preview output (apple-score style), not a calibrated probability that “the banana is an apple.”

**Plain English.** Do not read educational sigmoid percentages as real-world chances without a calibration argument.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §7 / sigmoid score vs probability language.


### Q2-29 — Answer

**Correct result.** Any deterministic classifier must assign the same prediction to both objects. On those two conflicting items, at most one can be correct, so the best possible accuracy on the pair is \(50\%\). Better features (or a stochastic/non-deterministic policy outside this chapter’s deterministic setting) would be needed to separate them.

**Plain English.** Identical inputs + conflicting labels ⇒ irreducible error for deterministic maps.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §1.4 (limitations of input information; conflicting labels).


### Q2-30 — Answer

**Correct result.** Yes. Example: \(u=[0,0]\) wait — use \(u=[1,0]\) and \(v=[101,0]\). Cosine \(=1\), Euclidean distance \(=100\). Cosine says “same direction”; distance says “far apart in magnitude.”

**Plain English.** Parallel vectors can be arbitrarily far apart.

**Calculation.** \(u=[1,0]\), \(v=[101,0]\): \(\\cos=1\), \(\\|v-u\\|=100\).

**Book reference.** Chapter Two §6.1–§6.2 (cosine 1 with nonzero distance after scaling).


### Q2-31 — Answer

**Correct result.** You need independent evaluation evidence on unused examples (and a stated task/protocol)—training perfection alone never licenses a recognition claim.

**Plain English.** This is the Chapter Zero/Seven honesty theme in miniature.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Two §7 (training fit is not sufficient evidence).

