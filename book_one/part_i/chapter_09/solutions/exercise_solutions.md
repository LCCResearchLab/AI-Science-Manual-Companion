<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Nine — Information, Entropy and Probability Distributions — Worked Solutions

## Answers and Worked Solutions

### Beginner solutions

#### B14. One bit

\[
I(0.5)=-\log_2(0.5)=1\ bit
\]

It is the information gained by resolving one balanced yes/no uncertainty.

#### B15. Fair coin entropy

\[
H=-(0.5\log_20.5+0.5\log_20.5)=1\ bit
\]

#### B18. Bits and nats

Fair coin: \(P(H)=P(T)=1/2\).

Base 2 (bits):

\[
H_{\mathrm{bits}}=-(1/2\log_2(1/2)+1/2\log_2(1/2))=1\ \mathrm{bit}
\]

Natural logarithms (nats):

\[
H_{\mathrm{nats}}=-(1/2\ln(1/2)+1/2\ln(1/2))=\ln 2\approx 0.693147\ \mathrm{nats}
\]

Conversion:

\[
H_{\mathrm{nats}}=H_{\mathrm{bits}}\cdot\ln 2
\]

The underlying distribution is unchanged; only the logarithmic unit changes (Section 1).

### Intermediate solutions

#### I13. Self-information ladder

\[
I(1/2)=1\ bit
\]

\[
I(1/4)=2\ bits
\]

\[
I(1/8)=3\ bits
\]

Each halving adds one bit.

#### I14. Binary entropy

At `p=0.5`, the two outcomes are equally likely, so uncertainty is maximal. At `p=0.9`, one outcome is much more predictable, so average surprisal is lower.

#### I15. Neuron honesty

Inputs (self-contained): \(w=[0.5,-0.2]\), \(b=0.10\), \(x_{\mathrm{apple}}=[0.6,0.8]\), \(x_{\mathrm{banana}}=[0.5,0.0]\).

Apple logit:

\[
z=0.5(0.6)-0.2(0.8)+0.10=0.24
\]

Sigmoid substitution:

\[
\sigma(0.24)=\frac{1}{1+e^{-0.24}}
=\frac{1}{1+0.786628}
=\frac{1}{1.786628}
\approx 0.559714
\]

Banana logit:

\[
z=0.5(0.5)-0.2(0)+0.10=0.35
\]

\[
\sigma(0.35)=\frac{1}{1+e^{-0.35}}
=\frac{1}{1+0.704688}
=\frac{1}{1.704688}
\approx 0.586618
\]

Under a binary reading, the apple score \(a\approx 0.559714\) can be paired with the complementary probability \(1-a\approx 0.440286\). That pair is a **normalized binary** model assignment. An **individual** sigmoid score is **not** by itself a multiclass categorical distribution over apple / banana / orange; multiclass normalization uses softmax over several logits.

**Three distinctions.** (i) Sigmoid produces a model-assigned score in \((0,1)\) that can be treated as a binary model probability under an explicit model. (ii) **Empirical calibration** asks whether such scores match observed frequencies among comparable cases—an independent measurement. (iii) **Prediction correctness** concerns whether the chosen class is right. Here the untrained banana scores above the apple, so a probability-shaped score can be incorrect; calibration is not established by the formula alone.

#### I20. Entropy across outcome spaces

\[
H(1/2,1/2)=1\ bit
\]

\[
H(1/4,1/4,1/4,1/4)=2\ bits
\]

Both are maximum-entropy distributions on their own supports, but the four-category experiment has a larger outcome space. Entropy values across different outcome spaces require that qualification.

#### I21. Calibration versus accuracy

At this coarse group level, 60 events among 100 predictions of 0.60 is perfectly aligned with the stated frequency. Thresholding all scores at 0.50 predicts every case positive, so accuracy is 60%. Calibration evaluates probability meaning; accuracy evaluates decisions after a threshold. Neither determines the other.

#### I22. Entropy versus variance

**Distribution A** (equally likely \(0\) and \(1\)):

\[
E[X]=0(0.5)+1(0.5)=0.5
\]

Squared deviations: \((0-0.5)^2=0.25\) and \((1-0.5)^2=0.25\). Population variance:

\[
Var(X)=\frac{0.25+0.25}{2}=0.25
\]

Shannon entropy:

\[
H=-\bigl[0.5\log_2(0.5)+0.5\log_2(0.5)\bigr]
=-\bigl[0.5(-1)+0.5(-1)\bigr]
=-[-0.5-0.5]
=1\ \mathrm{bit}
\]

**Distribution B** (equally likely \(0\) and \(10\)):

\[
E[X]=0(0.5)+10(0.5)=5
\]

Squared deviations: \((0-5)^2=25\) and \((10-5)^2=25\). Population variance:

\[
Var(X)=\frac{25+25}{2}=25
\]

Entropy uses the same probability list \((1/2,1/2)\):

\[
H=-\bigl[0.5\log_2(0.5)+0.5\log_2(0.5)\bigr]=1\ \mathrm{bit}
\]

The entropies are identical because discrete Shannon entropy depends on the probabilities, not on the numerical labels. Variance differs (\(0.25\) vs \(25\)) because it measures **numerical spread around the mean**. Entropy measures **average self-information** (distributional uncertainty) (Section 1).

#### I23. Softmax and predictive uncertainty

teaching example logits \(z=(2,1,0)\) for apple, banana, orange (Section 2).

Exponentials:

\[
e^{2}\approx 7.389056,\qquad e^{1}\approx 2.718282,\qquad e^{0}=1
\]

Normalizing sum:

\[
S\approx 7.389056+2.718282+1=11.107338
\]

Probabilities (full precision used internally; six decimals for display):

\[
p=\left(\frac{7.389056}{S},\frac{2.718282}{S},\frac{1}{S}\right)
\approx(0.665241,\ 0.244728,\ 0.090031)
\]

or about \(66.52\%\), \(24.47\%\), \(9.00\%\).

| Class | Probability \(p\) | \(\log_2 p\) | Self-information \(I=-\log_2 p\) | Weighted \(p\cdot I\) |
| --- | ---: | ---: | ---: | ---: |
| Apple | 0.665241 | \(-0.588051\) | 0.588051 | 0.391196 |
| Banana | 0.244728 | \(-2.030746\) | 2.030746 | 0.496981 |
| Orange | 0.090031 | \(-3.473441\) | 3.473441 | 0.312716 |
| **Sum** | 1.000000 | — | — | **1.200893** |

Internally,

\[
H=-\sum_i p_i\log_2 p_i=1.200892977978363\ \mathrm{bits}
\]

which rounds to \(1.200893\) bits for presentation.

Softmax **normalizes** logits into a categorical distribution that sums to one. Normalization is not **calibration**, and neither guarantees **correctness**. Verify with the chapter laboratory program *Softmax and output entropy* (Section 3 Lab 3) rather than treating a hand rewrite as a new research instrument.

### Advanced solutions

#### A12. Entropy maximum

```python
import math


def h2(p):
    terms = [p, 1-p]
    return -sum(q * math.log2(q) for q in terms if q > 0)


for p in [0.1, 0.3, 0.5, 0.7, 0.9]:
    print(p, round(h2(p), 6))
```

**Complete executable solution:** *Binary entropy across five probability values* — GitHub educational companion.

**Expected output:**

```text
0.1 0.468996
0.3 0.881291
0.5 1.0
0.7 0.881291
0.9 0.468996
```

**Illustration versus proof.** These five evaluated points show that \(h_2(p)\) is largest at \(p=0.5\) among the sampled values and is symmetric about \(1/2\). That numerical scan **illustrates** the binary-entropy maximum; it does **not** prove that \(p=0.5\) is the global maximum for all \(p\in[0,1]\). The accepted Section 1 argument, with the formal statement in Book One · Part II — Scientific Depth for Professionals, uses concavity of \(f(p)=-p\log_2 p\) (with the continuity convention at 0) to establish the maximum on the full interval.

#### A13. Flat versus peaked

Flat:

\[
H(1/3,1/3,1/3)=\log_2 3\approx1.584963\ bits
\]

Peaked:

\[
H(0.90,0.05,0.05)
\]

\[
=-(0.90\log_20.90+2(0.05\log_20.05))
\]

\[
\approx0.568996\ bits
\]

#### A14. Confidently wrong

Let the true class be class 2, while the model outputs:

\[
(0.99,0.01)
\]

The entropy is low because the distribution is peaked. The prediction is wrong because the peak is on class 1. Entropy measures average self-information (distributional uncertainty), not correctness.

#### A15. Distinguish the objects

1. `0.559714`: sigmoid score.
2. `60/100`: observed success proportion.
3. `[0.502003,0.690599]`: Wilson confidence interval for a proportion.
4. `0.8676`: continuity-corrected McNemar p-value.
5. `0.996483 bits`: Shannon entropy of a two-class distribution.

### Laboratory cross-links

| Laboratory item | Locus | Related exercises |
| --- | --- | --- |
| Lab 1 entropy | Section 3.2 | B14–B15; B18; I13–I14; I20; I22; A12–A14 |
| Lab 2 neuron honesty | Section 3.3 | I15; A15 |
| Lab 3 softmax / entropy | Section 3.4 | I23 |
