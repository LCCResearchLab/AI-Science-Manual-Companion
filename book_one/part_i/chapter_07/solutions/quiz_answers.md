<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Seven — Automatic Differentiation and Neural Network Learning — Review Answers

## Accepted chapter answers

## Review Answers

**Answer 1.** Finite differences estimate from perturbed evaluations; autodiff applies local derivative rules to the recorded computation.

**Answer 2.** \(z=-5.86\) puts sigmoid in a flat tail, so its tiny derivative weakens the chain-rule signal even though \(L\approx0.994322\).

**Answer 3.** The apple-only updates increased the shared mass weight and bias. The banana's score depends on both, so its activation also increased, from \(0.586618\) to \(0.762085\) after five updates in the recorded example. Reducing the training loss on one apple therefore did not demonstrate reliable fruit classification. Independent evaluation is necessary.

## Complete companion answers preserved from the former combined chapter

### Q4-12 — Answer

Record relevant tensor operations so derivatives can be computed.

### Q4-13 — Answer

In `.grad` on leaf tensors such as `w` and `b`.

### Q4-14 — Answer

PyTorch normally frees saved graph information after backward.

### Q4-15 — Answer

Gradients accumulate in `.grad` when they are not cleared. One intentional procedure is to run a fresh forward pass and call `backward()` again without clearing `.grad` between the two backward calls. An alternative is to pass `retain_graph=True` on the first `backward()` so the same graph can be reused for a second backward call; again, do not clear `.grad` if accumulation is desired. Clearing (for example with `optimizer.zero_grad()`) prevents accumulation.

### Q4-16 — Answer

Finite differences estimate from perturbed evaluations; autodiff applies local derivative rules to the recorded computation.

### Q4-17 — Answer

\(z=-5.86\) puts sigmoid in a flat tail, so its tiny derivative weakens the chain-rule signal even though \(L\approx0.994322\).

### Q4-18 — Answer

One training example provides no varied, held-out evidence.

### Q4-22 — Answer

Forward pass: computes the prediction \(a\) and the loss \(L\) using ordinary tensor operations. Backward pass: `loss.backward()` computes the gradient \(\nabla L\) by the chain rule and stores results in `.grad`. Optimization: `optimizer.step()` changes the parameters, \(\theta\leftarrow\theta-\eta\nabla L\). Gradient clearing is separate from optimization: `optimizer.zero_grad()` clears accumulated gradients and must be appropriately positioned in the training loop (typically after the update, before the next backward pass, or at the start of the next step according to the intended accumulation policy). Backpropagation uses the sigmoid's derivative at the current point, not its inverse; it returns a local direction, not the parameter values that would produce the desired output, and it works for networks where no direct inversion exists.

### Q4-24 — Answer

The apple-only updates increased the shared mass weight and bias. The banana's score depends on both, so its activation also increased, from \(0.586618\) to \(0.762085\) after five updates in the recorded example. Reducing the training loss on one apple therefore did not demonstrate reliable fruit classification. Independent evaluation is necessary.
