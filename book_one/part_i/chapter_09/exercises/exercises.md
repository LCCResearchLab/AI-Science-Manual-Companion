<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Nine — Information, Entropy and Probability Distributions — Practical Exercises

## Complete exercises

The questions come first. Worked solutions begin only after all questions.

### Beginner exercises

**B14. One bit.**  
Calculate `I(0.5)` and explain its meaning.

**B15. Fair coin entropy.**  
Calculate the entropy of `(0.5,0.5)`.

**B18. Bits and nats.**  
Calculate the Shannon entropy of a fair coin using base-2 logarithms (bits) and natural logarithms (nats). Show intermediate calculations and explain why the two results measure the same underlying uncertainty in different units.

### Intermediate exercises

**I13. Self-information ladder.**  
Calculate self-information for probabilities `1/2`, `1/4`, and `1/8`.

**I14. Binary entropy.**  
Explain without calculation why `h2(0.9)` is lower than `h2(0.5)`.

**I15. Neuron honesty.**  
Using the continuity neuron `w=[0.5,-0.2]`, `b=0.10` with input vectors `x_apple=[0.6,0.8]` and `x_banana=[0.5,0.0]`, recompute both `z` values and the corresponding sigmoid scores. Then distinguish (i) a normalized model probability in `(0,1)`, (ii) empirical calibration, and (iii) prediction correctness.

**I20. Entropy across outcome spaces.**  
Compute entropy for a uniform binary distribution and a uniform four-category distribution. Explain why the numerical comparison also reflects different outcome spaces.

**I21. Calibration versus accuracy.**  
A binary forecaster gives 100 cases probability 0.60 and 60 events occur. Discuss calibration and the accuracy obtained by thresholding at 0.50. Explain why the two properties differ.

**I22. Entropy versus variance.**  
Consider two equally probable numerical outcome pairs from Section 1: Distribution A with outcomes `0` and `1`, and Distribution B with outcomes `0` and `10`. For each distribution, calculate the expected value, the squared deviations from the mean, the population variance, and the Shannon entropy in bits. Explain why numerical spread and distributional uncertainty are different concepts. Chapter Eight taught variance. This exercise recalls that instrument and compares it with entropy.

**I23. Softmax and predictive uncertainty.**  
Using the teaching example fruit logits \((2,1,0)\) from Section 2 (apple, banana, orange), calculate the exponentials, the normalizing sum, the categorical probabilities, and the Shannon entropy in bits. Include intermediate values. Explain why normalization does not guarantee correctness or calibration. You may verify with the chapter's stable softmax laboratory program rather than rewriting it from scratch.

### Advanced exercises

**A12. Entropy maximum.**  
For a binary distribution, verify numerically that entropy is largest near `p=0.5`.

**A13. Flat versus peaked.**  
Calculate the entropies of `(1/3,1/3,1/3)` and `(0.90,0.05,0.05)`.

**A14. Confidently wrong.**  
Construct a low-entropy two-class output that assigns high probability to the wrong class. Explain why entropy alone cannot detect the error.

**A15. Distinguish the objects.**  
For each quantity below, identify whether it is a score, observed proportion, confidence interval, paired-test p-value, or distributional entropy:

1. `0.559714`;
2. `60/100`;
3. `[0.502003,0.690599]`;
4. `0.8676`;
5. `0.996483 bits`.

The observed proportion, Wilson interval and paired-test p-value were taught in Chapter Eight. This exercise asks you to distinguish those objects from a score and from entropy.
