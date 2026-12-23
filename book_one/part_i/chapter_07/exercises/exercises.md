<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Seven — Automatic Differentiation and Neural Network Learning — Practical Exercises

## Accepted chapter exercises

## Practical Exercises

**Exercise 1.** Reproduce the PyTorch apple example of Section 2.1. Inspect the gradients stored in `w.grad` and `b.grad` after calling `backward()`. Compare them with the derivatives calculated by hand.

**Exercise 2.** Reproduce five healthy and saturated learning steps on the same apple. Use \(\mathbf{w}=[0.5,-0.2]\), \(\mathbf{x}=[0.6,0.8]\), \(y^*=1\), learning rate \(1.0\), and squared loss. The healthy start uses bias \(0.10\). The saturated start uses bias \(-6.0\). Compare the initial and final loss, and interpret the saturated case.

**Exercise 3.** Design a hypothetical multi-fruit evaluation experiment: features, labels, train/test split, metrics, and success criteria. Explain why Chapter Three's XOR verifier is not a valid test set for the one-apple continuity learner. This is an exercise in scientific design, not an executed laboratory result.

## Complete companion exercises preserved from the former combined chapter

10. Reproduce the PyTorch example and inspect `.grad`.

11. Demonstrate intentional accumulation using a fresh forward pass.

12. Demonstrate intentional accumulation using `retain_graph=True`.

13. Compare sigmoid slopes at $z=0.24$ and $z=6$.

14. Reproduce five healthy and saturated learning steps.

15. Run all Chapter Four experiments and count PASS results (runner must not treat 0/0 as success).

16. Design a hypothetical multi-fruit evaluation experiment (features, labels, train/test split, metrics, success criteria). Explain why Chapter Three's XOR verifier is not a valid test set for the one-apple continuity learner. This is an exercise in scientific design — not an executed laboratory result.

17. *(Section 5.2b)* For the untrained continuity neuron, compute the Chapter Two banana's prediction, its loss with the correct label $0$ and with the wrong label $1$, and its loss after the five apple-only updates of Section 11.

20. *(Section 8 teaching box)* Carry out the three phases of one learning step — forward, backward, update — for the Chapter Two banana alone, with $\eta=1$. Why is $\partial L/\partial w_2$ exactly zero, and what happens to the apple's output?

21. *(Section 9.4)* In PyTorch, compute the apple and banana predictions in one tensor operation, back-propagate their **mean** loss, and take one SGD step with `lr=1.0`. Identify which line performs each of the first three PyTorch roles, and verify that the mean-loss gradient equals the arithmetic mean of the two individual example gradients using the recorded values associated with §9.4.
