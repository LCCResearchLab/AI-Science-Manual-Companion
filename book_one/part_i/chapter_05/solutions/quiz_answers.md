<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Five — Loss Functions and the Chain Rule — Review Answers

## Accepted chapter answers

## Review Answers

**Answer 1.** The continuity neuron uses weights \(w=(0.5,-0.2)\), bias \(b=0.10\), and the continuity input \((x_1,x_2)=(0.6,0.8)\). Its score is

\[
z=0.5(0.6)+(-0.2)(0.8)+0.10=0.30-0.16+0.10=0.24.
\]

The activation is the sigmoid of that score:

\[
a=\sigma(0.24)=\frac{1}{1+\exp(-0.24)}\approx0.559714.
\]

The exponent is negative because the sigmoid formula uses Euler's \(e^{-z}\). The rounded figure \(0.5597\) is this same value to four decimals.

**Answer 2.** Start from sigmoid with Euler's number \(e\) (not the residual \(\mathrm{err}\)):

\[
\sigma(z)=(1+e^{-z})^{-1}.
\]

Let \(u=1+e^{-z}\). Then

\[
\frac{du}{dz}=-e^{-z},\qquad
\frac{d}{dz}u^{-1}=-u^{-2}\frac{du}{dz},
\]

and therefore

\[
\sigma'(z)=\frac{e^{-z}}{(1+e^{-z})^2}=\sigma(z)(1-\sigma(z)).
\]

**Answer 3.** Along a single computational path, each output change becomes the next operation's input change, so the local change ratios multiply (the chain rule). Where several paths contribute to the same variable, their derivative contributions are added.

## Complete companion answers preserved from the former combined chapter

### Q4-06 — Answer

The continuity neuron uses weights \(w=(0.5,-0.2)\), bias \(b=0.10\), and the continuity input \((x_1,x_2)=(0.6,0.8)\). Its score is
\[
z=0.5(0.6)+(-0.2)(0.8)+0.10=0.30-0.16+0.10=0.24.
\]
The activation is the sigmoid of that score:
\[
a=\sigma(0.24)=\frac{1}{1+\exp(-0.24)}\approx0.559714.
\]
The exponent is negative because the sigmoid formula uses Euler's \(e^{-z}\). The rounded figure \(0.5597\) is this same value to four decimals.

### Q4-07 — Answer

Start from sigmoid with Euler's number \(e\) (not the residual \(\mathrm{err}\)):
\[
\sigma(z)=(1+e^{-z})^{-1}.
\]
Let \(u=1+e^{-z}\). Then
\[
\frac{du}{dz}=-e^{-z},\qquad
\frac{d}{dz}u^{-1}=-u^{-2}\frac{du}{dz},
\]
and therefore
\[
\sigma'(z)=\frac{e^{-z}}{(1+e^{-z})^2}=\sigma(z)(1-\sigma(z)).
\]

### Q4-08 — Answer

\(w_1\to p_1\to s\to z\to a\to\mathrm{err}\to L\).

### Q4-09 — Answer

Along a single computational path, each output change becomes the next operation's input change, so the local change ratios multiply (the chain rule). Where several paths contribute to the same variable, their derivative contributions are added.

### Q4-19 — Answer

\(a=0.559714\) (the neuron's prediction), \(y^*=1\) (the supplied label), and \(L=(a-y^*)^2=0.193852\) (the grade). \(L\) is not a probability because (i) it measures a squared gap rather than a chance — the same \(a\) gives \(L=0.313279\) if the label is \(0\); and (ii) losses in general can exceed \(1\), as the bowls of Sections 5.1 and 7 show (\(L=4\) and \(L=8\)). With only apple labels, a model that outputs "apple" for every input achieves near-zero loss (\(w=[0,0]\), \(b=10\) gives apple loss about \(2\times10^{-9}\)), and apple-only updates even raised the Chapter Two banana's output from \(0.586618\) to \(0.762085\). In this supervised fruit-classification exercise, representative labeled examples of both classes and independent evaluation are needed to demonstrate classification competence (Section 12).

### Q4-23 — Answer

Each connected neuron performs differentiable operations. The chain rule multiplies local derivatives along a computational path, and contributions from multiple paths are added. Detailed multilayer calculations are developed in Level II.
