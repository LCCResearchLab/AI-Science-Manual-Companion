<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Eight — Probability and Statistics — Practical Exercises

## Complete exercises

The questions come first. Worked solutions begin only after all questions.

### Beginner exercises

**B1. Sample space.**  
Write the sample space for one fair coin flip and the event “heads.”

**B2. Die event.**  
For one fair die, list the event “greater than 4” and calculate its probability.

**B3. Complement.**  
If `P(A)=0.37`, find `P(not A)`.

**B4. Conditional probability.**  
For a fair die, calculate `P(odd | result > 3)`.

**B5. Independence.**  
Two independent fair coins are flipped. Calculate the probability that both are heads.

**B6. Bayes update.**  
Using `P(apple)=0.10`, `P(red|apple)=0.80`, and `P(red|not apple)=0.30`, compute `P(red)` and `P(apple|red)`.

**B7. Bernoulli table.**  
For `X ~ Bernoulli(0.7)`, write the PMF table for `X=0` and `X=1`.

**B8. Binomial probability.**  
For three independent fair coin flips, calculate `P(exactly two heads)`.

**B9. Sample mean.**  
Calculate the mean of `2,4,4,6`.

**B10. Population variance.**  
Calculate the population variance of `1,2,3,4,5`.

**B11. Sample variance.**  
Calculate the sample variance of `1,2,3,4,5`.

**B12. SD versus SE.**  
In one sentence each, define standard deviation and standard error.

**B13. Experimental probability.**  
A coin produces 54 heads in 100 flips. Under a **fair-coin** model (`P(H)=1/2`), state the experimental and theoretical heads probabilities.

**B16. Unfair coin counting.**  
An unfair coin has `P(H)=0.80`. Explain why “one favorable outcome out of two named outcomes” does not give the correct probability of heads.

**B17. Continuous probability density.**  
A fruit's mass \(X\) (grams) is modeled as uniform between 100 and 200 (Section 4 teaching-example model, not measured fruit data). Calculate the density \(f(x)\) on that interval, \(P(125\le X\le 175)\), and \(P(X=150)\). State units and interpret the results.

### Intermediate exercises

**I1. Conditional table.**  
From the paired mosaic `43/17/19/21`, compute:

1. `P(B correct | A correct)`;
2. `P(B correct | A wrong)`.

**I2. Pairing.**  
Explain why pairing observations does not automatically prove statistical dependence, and why same-item outcomes should nevertheless be analyzed as paired here.

**I3. Expected die value.**  
Calculate the expected value of a fair die.

**I4. Bernoulli variance.**  
Calculate the mean, variance, and SD of `Bernoulli(0.7)`.

**I5. Standard error.**  
Using the plug-in formula, calculate the approximate SE of `p-hat=0.60` for `n=100`.

**I6. Sample-size comparison.**  
The rate is 60% for `n=5` and `n=1000`. Use the chapter’s Wilson table to compare widths and explain the result.

**I7. Wilson interpretation.**  
Write one correct and one incorrect interpretation of the Wilson interval `[0.502003,0.690599]`.

**I8. Wilson and one answer.**  
Explain why the interval for 60/100 cannot be called “the confidence of answer 47.”

**I9. Sol decision.**  
Sol scored 64/70, with Wilson lower bound `0.825343`. Apply an 85% lower-bound floor.

**I10. McNemar inputs.**  
Identify the concordant and discordant cells in `43/17/19/21`.

**I11. McNemar statistic.**  
Calculate the continuity-corrected statistic for discordant counts 17 and 19.

**I12. Scientific conclusion.**  
State the conclusion supported by `p≈0.8676`, then state the equivalence claim it does not support.

**I16. Independent Bayes problem.**  
In a **teaching example** population, `P(A)=0.20`, `P(B|A)=0.75`, and `P(B|not A)=0.25`. Compute `P(B)` and `P(A|B)`.

**I17. Same mean, different spread.**  
Compute the population mean and variance of `2,2,2,2` and `0,1,3,4`. Explain what the means hide.

**I18. Independent Wilson problem.**  
Use the chapter function to compute the Wilson 95% interval for 18 successes in 25 trials. Compare its width with the measured 60/100 interval.

**I19. Independent paired comparison.**  
For the **Teaching example** mosaic “both correct 30, A only 10, B only 20, both wrong 40,” calculate both margins, the paired difference, and the continuity-corrected McNemar statistic. State a restrained conclusion.

### Advanced exercises

**A1. Bayes from counts.**  
Construct the 1,000-fruit frequency table for the Bayes example and verify the posterior.

**A2. Binomial lower tail.**  
Write a complete pure-Python function to calculate `P(X<=k)` and reproduce `1.187706e-09` for `k=60`, `n=100`, `p=0.85`.

**A3. Expected-value proof.**  
Prove `E[aX+b]=aE[X]+b` for a discrete random variable.

**A4. Variance identity.**  
Prove:

\[
Var(X)=E[X^2]-E[X]^2
\]

**A5. Bessel correction.**  
Explain in words why dividing by `n` after estimating the sample mean tends to underestimate population variance.

**A6. Wilson implementation.**  
Implement the Wilson function without external packages and reproduce all seven interval rows in the supplied script.

**A7. Nominal versus actual coverage.**  
Explain why discrete binomial counts prevent smooth exact 95% coverage at every `p`.

**A8. Reconstruct margins.**  
Use the mosaic to prove that A scored 60 and B scored 62.

**A9. Exact McNemar.**  
Under the null, treat the 36 discordant items as `Binomial(36,0.5)`. Write the two-sided exact-tail expression for observing 17 versus 19 or a result at least as imbalanced.

**A10. Difference interval.**  
Reproduce the paired Wald interval `[-0.0975,0.1375]` from the chapter’s formula.

**A11. Non-significance versus equivalence.**  
Design the outline of an equivalence study: name the extra quantity that must be chosen before data analysis.

review_questions
