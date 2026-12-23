<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Five — Loss Functions and the Chain Rule — Practical Exercises

## Accepted chapter exercises

## Practical Exercises

**Exercise 1.** Calculate the full apple gradient for the continuity neuron
\[
\mathbf{x}=[0.6,0.8],\quad \mathbf{w}=[0.5,-0.2],\quad b=0.10,\quad y^*=1,
\]
with squared loss \(L=(a-y^*)^2\) and sigmoid activation \(a=\sigma(z)\). First compute \(z\), \(a\), the residual \(\mathrm{err}=a-y^*\), and \(\frac{dL}{dz}\). Then report \(\frac{\partial L}{\partial w_1}\), \(\frac{\partial L}{\partial w_2}\) and \(\frac{\partial L}{\partial b}\). This exercise is self-contained: it does not require any other practical exercise.

**Exercise 2.** Implement a central finite difference for the apple loss (predict the match to hand \(\partial L/\partial w_1\) before running).

**Exercise 3.** State why the target weight \(3\) is not a parameter obtained from the fruit-classification experiment.

## Complete companion exercises preserved from the former combined chapter

4. Calculate $a$ and $L$ for the continuity apple-like input.

5. Compute $\frac{\partial L}{\partial w_1}$ through all four local factors.

6. Calculate the full apple gradient.

9. Implement a central finite difference for the apple loss (predict the match to hand $\partial L/\partial w_1$ before running).
