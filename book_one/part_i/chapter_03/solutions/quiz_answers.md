# Chapter Three — Quiz Answers

Open this file only after attempting [`../quizzes/quizzes.md`](../quizzes/quizzes.md).

Each answer includes the correct result, a plain-English explanation, calculations when needed, and a book section reference.

---
### Q3-01 — Answer

**Correct result.** In \(f(x)=2x+1\), \(x\) is the input, \(2\) is the slope/multiplier, \(+1\) is the additive intercept, and \(f(x)\) is the output value of the affine map.

**Plain English.** Each symbol is a role: input, scale, shift, output—not decoration.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §1.1 (Symbols, one at a time).


### Q3-02 — Answer

**Correct result.** Stacked affine maps alone remain affine; nonlinear activations are required to represent nonlinear decision regions such as XOR-style fruit rules.

**Plain English.** Without nonlinearity, depth does not buy new function shapes beyond one affine map.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §3 (Why stacked affine maps are not enough).


### Q3-03 — Answer

**Correct result.** Multiplication scales numbers; \(2^3\) is repeated multiplication (exponentiation); \(\log_2(8)\) asks which power of 2 yields 8 (here 3). They are inverse-related operations, not synonyms.

**Plain English.** Powers build; logs undo powers.

**Calculation.** \(2^3=8\) and \(\\log_2(8)=3\).

**Book reference.** Chapter Three §5.1 (Three different questions: multiply, power, log).


### Q3-04 — Answer

**Correct result.** A sigmoid always outputs a number in \((0,1)\), but calibration requires that reported values match empirical frequencies. The squash alone does not guarantee that \(0.80\) means “about 80% of the time.”

**Plain English.** Range \((0,1)\) ≠ probability semantics.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §6.2 (Sigmoid range vs calibrated probability).


### Q3-05 — Answer

**Correct result.** \(u=2x+1\), \(y=3u-0.5=3(2x+1)-0.5=6x+2.5\), which is again affine (one multiply-and-add in \(x\)).

**Plain English.** Composition of affine maps is affine—motivation for needing nonlinear activations later.

**Calculation.** \(y=3(2x+1)-0.5=6x+3-0.5=6x+2.5\).

**Book reference.** Chapter Three §3.1 / Appendix B (Affine composition collapses).


### Q3-06 — Answer

**Correct result.** The §3.3 inequalities show the XOR-style fruit labeling is not linearly separable: no single affine boundary can satisfy all four required half-plane constraints at once.

**Plain English.** If a line could separate them, the inequalities would be jointly feasible; they are not.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three — §3.3 XOR fruit / affine impossibility


### Q3-07 — Answer

**Correct result.** \((1+1/12)^{12}\\approx 2.61304\) (five decimals), while \(e\\approx 2.71828\). The compound-interest sequence approaches \(e\) as \(n\\to\\infty\), but \(n=12\) is still visibly below \(e\).

**Plain English.** Finite compounding underestimates the continuous limit.

**Calculation.** Compute \((13/12)^{12}\) carefully to five decimals: \(2.61304\); compare to \(e\\approx2.71828\).

**Book reference.** Chapter Three §4.1 (Compounding experiment toward \(e\)).


### Q3-08 — Answer

**Correct result.** For \(z=-1\): ReLU\(=0\), \(\\sigma(-1)\\approx0.26894\), \(\\tanh(-1)\\approx-0.76159\). For \(z=1\): ReLU\(=1\), \(\\sigma(1)\\approx0.73106\), \(\\\tanh(1)\\approx0.76159\).

**Plain English.** ReLU kills negatives; sigmoid stays in (0,1); tanh is odd and in (-1,1).

**Calculation.** ReLU\((z)=\\max(0,z)\); \(\\sigma(z)=1/(1+e^{-z})\); \(\\tanh(z)=(e^{z}-e^{-z})/(e^{z}+e^{-z})\).

**Book reference.** Chapter Three §6.1–§6.4 (ReLU, sigmoid, tanh comparison).


### Q3-09 — Answer

**Correct result.** A correct program loops over `n in (1,2,12,365,10000)`, prints `(1+1/n)**n` (and optionally `math.e` for comparison). Exact source lives in the companion laboratory/exercise solutions—not expanded here as a second full listing.

**Plain English.** The educational point is the table approaching \(e\), not a novel algorithm.

**Calculation.** Evaluate \((1+1/n)^n\) for each listed \(n\) and compare to \(e\).

**Book reference.** Chapter Three §4.1 (Compounding table).


### Q3-10 — Answer

**Correct result.** A correct program applies a soft mapping (sigmoid/softmax-style teaching function used in the demo) to logits `0.24` and `0.10` and prints the resulting soft probabilities—distinct from the continuity neuron’s sealed \(z\) pathway. Use the companion program/solution for the exact listing.

**Plain English.** Demo logits ≠ automatically the continuity apple state.

**Calculation.** Substitute `0.24` and `0.10` into the chapter’s soft-probability demo formulas.

**Book reference.** Chapter Three §7 (Softmax foreshadow; demo logits).


### Q3-11 — Answer

**Correct result.** Architecture choices and the educational fruit feature definitions are hand-designed; the numeric weights/bias that training would adjust are the learned parameters (previewed here; trained systematically from Chapter Four/Seven onward).

**Plain English.** Design the skeleton; learn the dials.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §3.4 (Hand-designed nonlinear architecture).


### Q3-12 — Answer

**Correct result.** The Chapter Zero rules-vs-learning comparison scores that the Manual labels as sealed MEASURED educational evidence are frozen; do not retune them locally and rebrand the new numbers as the sealed figures.

**Plain English.** Frozen measured evidence is cited, not casually overwritten.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three continuity with Chapter Zero §7 MEASURED scores.


### Q3-13 — Answer

**Correct result.** Equal-increment saturation shows outputs changing less and less as \(z\) moves far positive/negative—preparing the idea that “slope gets small” before Chapter Four names derivatives. It is a forward-map observation, not a training update, and it distinguishes looking at activations (inference-style) from updating weights (training).

**Plain English.** You feel diminishing sensitivity before you compute \(\sigma'(z)\).

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §8 (Saturation with equal input increments).


### Q3-14 — Answer

**Correct result.** Four different “0.24” roles appear across Chapters Two–Three (including display mass \(0.24\\,\\mathrm{kg}\), continuity pre-activation \(z=0.24\), and other teaching uses called out in the chapter). The value fed into ReLU/sigmoid/tanh comparisons in the activation tables is the pre-activation \(z\) (e.g., \(z=\\pm1\) in Q3-08; continuity uses \(z=0.24\) for \(\\sigma\)).

**Plain English.** Same decimal, different meaning—always name the quantity.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three §9.1 (Two input vectors, two jobs; meanings of 0.24).


### Q3-15 — Answer

**Correct result.** Section 9.2 is inference with fixed educational weights (no learning step): the banana scoring higher than the apple shows that an untrained/unaligned neuron’s forward scores are not fruit competence.

**Plain English.** Forward pass ≠ trained recognizer.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Three — §9.2 banana vs apple under inference

