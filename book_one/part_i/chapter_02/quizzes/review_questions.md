# Chapter Two — Review Questions

Attempt every question before opening the answers.

**Answers:** [`../solutions/quiz_answers.md`](../solutions/quiz_answers.md)

The same 31 questions are also listed as Q2-01 to Q2-31 in [`quizzes.md`](quizzes.md). Questions Q1 to Q28 correspond to Q2-01 to Q2-28. Problems A, B and C correspond to Q2-29, Q2-30 and Q2-31.

---

## Review Questions

Try every question on paper before reading the answers.

**Conceptual**

**Q1.** Why must a neural network turn a fruit, image or word into numbers before it can process it?

**Q2.** What is the difference between a scalar, a vector, a matrix and a tensor? Explain why a 768-component vector is "768-dimensional" yet has NumPy shape `(768,)`.

**Q3.** How do vector components differ from geometric direction?

**Q4.** Why can we still use vector formulas when a vector has 768 components we cannot draw?

**Mathematical**

**Q5.** Compute `[1, 2, 3] · [0, 1, -1]` by hand, showing every multiplication and addition.

**Q6.** For `W = [[2, 0], [1, 1]]` and `x = [3, 4]`, compute `W x` showing every multiply and add.

**Q7.** Compute `||[3, 4]||` and explain where the formula comes from.

**Q8.** Compute the cosine similarity of `[1, 0]` and `[1, 1]`, showing the numerator, both lengths and the division. What angle does it correspond to?

**Practical**

**Q9.** In NumPy, what is the difference between `*` and `@`? Illustrate with the same two matrices.

**Q10.** What exception appears when matrix inner dimensions disagree, and why is the error *type* a better check than the exact message?

**Scientific**

**Q11.** Why can changing measurement units change Euclidean distance dramatically? Is this true of every way of measuring distance?

**Q12.** Why is high cosine similarity alone not proof that two embeddings encode identical knowledge?

**Q13.** Which quantities in this chapter are illustrative continuity numbers, and which Chapter Zero scores are frozen measured evidence?

**The neuron and the apple experiment**

**Q14.** In the continuity neuron, name the input features, weights, bias, label, `z` and output `a` (with its value). How does the weight `0.5` differ from the mass `0.24` kg, and why is `x_display = [0.24, 0.70]` never fed into the neuron whose input is `x_neuron = [0.6, 0.8]`?

**Q15.** An apple and a tomato both have mass `0.24` kg and redness `0.70`. What must a deterministic predictor output for the two, and what might help? Then state what changes during **training** and what stays fixed during **inference**, and whether a single hidden neuron can be called "the apple neuron".

**Sigmoid preview and loss meter**

**Q16.** Write the sigmoid formula used in Section 4.2. What is `e`, which chapter teaches it fully, and what value does the formula give for `z = 0.24`? Why must every sigmoid percentage in this chapter be read as a *preview*?

**Q17.** What is the squared loss `L = (a − y*)²` in this chapter, what is it *not*, and which chapter explains how to reduce it systematically?

**Further review**

**Q18.** Points sit at `-4` and `1` on a number line. Give the displacement from the first to the second, the displacement from the second to the first, and the distance between them. Why can a distance never be negative?

**Q19.** Using the range 0.10–0.60 kg with clipping, normalize masses of `0.62` kg and `0.80` kg. What information has been lost?

**Q20.** Explain the difference between *feature normalization* and *vector normalization*, with one example of each.

**Q21.** For `[2, 0]` and `[5, 0]`, compute the cosine similarity and the distance. What does cosine similarity ignore that distance does not?

**Q22.** Why is the cosine similarity with a zero vector undefined? What does this chapter's function return, and how does that differ from a cosine of `0.0`?

**Q23.** For `A = [[1, 1], [0, 1]]` and `B = [[1, 0], [1, 1]]`, compute `AB` and `BA`. What does the result show?

**Q24.** An array has shape `(4, 3, 2)`. How many entries does it have? What is the shape of its first slice `T[0]`? Can it be reshaped to `(6, 4)`? To `(5, 5)`?

**Q25.** For the continuity neuron the decision boundary is `x2 = 2.5 x1 + 0.5`. What is the boundary if the bias changes from `0.10` to `0.30`? What changed and what did not?

**Q26.** Why does the untrained continuity neuron give the banana a higher apple score than the apple, and what does that show?

**Q27.** The toy perceptron classifies all four training rows correctly. Has it been shown to generalize? Why or why not?

**Q28.** The banana's apple score is 58.66%. Does that mean there is a 58.66% chance that the banana is an apple? Explain.

**Independent reasoning problems**

**Problem A.** Two objects have exactly the same feature vector but different correct labels. What must any deterministic classifier do with them? What is the best possible accuracy on these two objects, and what could improve it?

**Problem B.** Is it possible for two vectors to have cosine similarity `1` and Euclidean distance `100`? If so, give an example and explain what each measurement tells you.

**Problem C.** A classifier is correct on all four of its training examples. What additional evidence would you need before claiming that it recognizes apples?
