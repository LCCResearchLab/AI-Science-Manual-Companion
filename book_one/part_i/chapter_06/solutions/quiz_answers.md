<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Six — Gradients, Gradient Descent and the Inverse Problem — Review Answers

## Accepted chapter answers

## Review Answers

**Answer 1.** Choose the update

\[
\Delta=-\eta\nabla L.
\]

To first order,

\[
L(\theta+\Delta)\approx L(\theta)+\nabla L\cdot\Delta=L(\theta)-\eta\lVert\nabla L\rVert^2.
\]

The first-order term is negative whenever the learning rate \(\eta\) is positive and the gradient \(\nabla L\) is not the zero vector. That first-order prediction is not the same as the actual loss change: a sufficiently small positive learning rate reduces the loss when the gradient is nonzero, but an excessively large learning rate may overshoot and raise the loss.

**Answer 2.** B computes all three partials at the same point and then updates all parameters together; A updates one parameter at a time, evaluating each partial at the newest point. In the recorded teaching demonstration both needed nearly the same number of rounds (for example \(17\) and \(17\) from the continuity start), but B used far fewer forward evaluations (\(18\) versus \(52\)) because A recomputes the forward pass before every coordinate. That does not make B universally superior: the problem is tiny and specially structured, A's cost could be cut by incremental score updates, coordinate methods are effective on other problem classes, A made slightly more progress per round from the saturated start, and the timing is machine-specific.

**Answer 3.** \(z^*=\ln(a^*/(1-a^*))=\ln(0.995/0.005)=\ln199\approx5.293305\). The single condition \(0.6w_1+0.8w_2+b=5.293305\) is one equation in three unknowns — a plane of solutions — so, for example, \((0.5,-0.2,5.153305)\) and \((8.922175,-0.2,0.10)\) both give \(a=0.995\). Three linearly independent input-and-bias equations with finite target logits determine a unique parameter vector. Additional equations may be consistent or inconsistent with that solution. If no exact solution exists, an appropriate loss can be minimized.

## Complete companion answers preserved from the former combined chapter

### Q4-10 — Answer

Choose the update
\[
\Delta=-\eta\nabla L.
\]
To first order,
\[
L(\theta+\Delta)\approx L(\theta)+\nabla L\cdot\Delta=L(\theta)-\eta\lVert\nabla L\rVert^2.
\]
The first-order term is negative whenever the learning rate \(\eta\) is positive and the gradient \(\nabla L\) is not the zero vector. That first-order prediction is not the same as the actual loss change: a sufficiently small positive learning rate reduces the loss when the gradient is nonzero, but an excessively large learning rate may overshoot and raise the loss.

### Q4-11 — Answer

For the two-parameter bowl
\[
L=(w_1-3)^2+(w_2+1)^2,
\]
the gradient is
\[
\nabla L=(2(w_1-3),\,2(w_2+1)).
\]
At the start point \((1,1)\):
\[
\nabla L=(-4,4).
\]

### Q4-20 — Answer

B computes all three partials at the same point and then updates all parameters together; A updates one parameter at a time, evaluating each partial at the newest point. In the recorded provisional demonstration both needed nearly the same number of rounds (for example \(17\) and \(17\) from the continuity start), but B used far fewer forward evaluations (\(18\) versus \(52\)) because A recomputes the forward pass before every coordinate. That does not make B universally superior: the problem is tiny and specially structured, A's cost could be cut by incremental score updates, coordinate methods are effective on other problem classes, A made slightly more progress per round from the saturated start, and the timing is machine-specific.

### Q4-21 — Answer

\(z^*=\ln(a^*/(1-a^*))=\ln(0.995/0.005)=\ln199\approx5.293305\). The single condition \(0.6w_1+0.8w_2+b=5.293305\) is one equation in three unknowns — a plane of solutions — so, for example, \((0.5,-0.2,5.153305)\) and \((8.922175,-0.2,0.10)\) both give \(a=0.995\). Three linearly independent input-and-bias equations with finite target logits determine a unique parameter vector. Additional equations may be consistent or inconsistent with that solution. If no exact solution exists, an appropriate loss can be minimized.
