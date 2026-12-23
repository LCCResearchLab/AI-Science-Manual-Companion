<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Eight — complete educational collection

This collection preserves 16 review questions, including R21, 42 exercises, and their answers and worked solutions. The printed Chapter Eight ending keeps three selected questions and three selected exercises. R21 and its complete answer are retained here in full.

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

:::review_questions
## Review Questions

**R1.** What is the difference between a sample space and an event?  
**R2.** What does `P(A|B)` mean?  
**R3.** Give two equivalent definitions of independence.  
**R4.** In Bayes’ rule, what are prior, evidence, and posterior?  
**R5.** What does a Bernoulli variable represent?  
**R6.** What assumptions turn a sum of Bernoulli trials into a binomial model?  
**R7.** Why can an expected die value be 3.5 when no face is 3.5?  
**R8.** Why are population variance and sample variance different for `1..5`?  
**R9.** How do variance, SD, and SE differ?  
**R10.** What is the exact lower-tail value for `P(X<=60 | n=100,p=0.85)`?  
**R11.** What does a Wilson interval measure?  
**R12.** What does nominal 95% coverage mean for discrete binomial data?  
**R13.** Why do `3/5` and `600/1000` have different Wilson widths?  
**R14.** Which cells does McNemar’s test use?  
**R15.** What did `p≈0.8676` establish, and what did it not establish?  
**R21.** Which results in this chapter come from previously recorded research experiments? Which examples were created for teaching purposes? How can we distinguish both from quantities calculated using recorded measurements?  
:::

---

:::answers
## Answers and Worked Solutions

### Beginner solutions

#### B1. Sample space

\[
\Omega=\{H,T\}
\]

The event heads is:

\[
A=\{H\}
\]

#### B2. Die event

The event is:

\[
\{5,6\}
\]

For a fair die:

\[
P(X>4)=\frac{2}{6}=\frac13
\]

#### B3. Complement

\[
P(A^c)=1-P(A)=1-0.37=0.63
\]

#### B4. Conditional probability

Given the result is greater than 3, the remaining outcomes are:

```text
4, 5, 6
```

Only 5 is odd. Therefore:

\[
P(odd\mid result>3)=\frac13
\]

#### B5. Independence

\[
P(H_1\cap H_2)=P(H_1)P(H_2)
\]

\[
=\frac12\cdot\frac12=\frac14
\]

#### B6. Bayes update

\[
P(red)=0.80(0.10)+0.30(0.90)=0.35
\]

\[
P(apple\mid red)
=\frac{0.80(0.10)}{0.35}
=0.228571\ldots
\]

Rounded:

\[
P(apple\mid red)\approx0.2286
\]

#### B7. Bernoulli table

| `x` | `P(X=x)` |
|---:|---:|
| 0 | 0.3 |
| 1 | 0.7 |

#### B8. Exactly two heads

\[
P(X=2)=\binom32(0.5)^2(0.5)=3(0.125)=0.375
\]

#### B9. Sample mean

\[
\bar x=\frac{2+4+4+6}{4}=\frac{16}{4}=4
\]

#### B10. Population variance

The data are `1,2,3,4,5`. The mean is

\[
\mu=\frac{1+2+3+4+5}{5}=\frac{15}{5}=3
\]

| Value | Deviation from mean | Squared deviation |
| ---: | ---: | ---: |
| 1 | \(-2\) | 4 |
| 2 | \(-1\) | 1 |
| 3 | 0 | 0 |
| 4 | 1 | 1 |
| 5 | 2 | 4 |
| Total | 0 | 10 |

Population variance divides by \(n=5\):

\[
\sigma^2=\frac{10}{5}=2
\]

#### B11. Sample variance

Reuse the B10 table: the sum of squared deviations from the sample mean is again 10. Sample variance divides by \(n-1=4\) (Bessel's correction):

\[
s^2=\frac{10}{5-1}=\frac{10}{4}=2.5
\]

The same squared-deviation total yields a larger sample variance than the population variance because the denominator is smaller.

#### B12. SD versus SE

Standard deviation describes spread of individual values in the original units. Standard error describes sampling variation of an estimator such as a sample mean or proportion.

#### B13. Experimental probability

The question assumes a **fair-coin** theoretical model with \(P(H)=1/2\). Experimental frequency from the observed flips:

\[
\hat p=\frac{54}{100}=0.54
\]

Theoretical fair-coin probability:

\[
p=0.50
\]

The experimental rate estimates the model probability under sampling assumptions; a single run need not equal \(0.50\) exactly.

#### B16. Unfair coin counting

The two named outcomes are not equally likely. The shortcut “favorable divided by total outcomes” requires equal outcome probabilities. Here the probability comes from the stated model:

\[
P(H)=0.80
\]

#### B17. Continuous probability density

The Section 4 teaching-example uniform model on \([100,200]\) grams is not measured fruit data. The constant density is

\[
f(x)=\frac{1}{200-100}=0.01\ \mathrm{g}^{-1}
\]

for \(100\le x\le 200\), and \(f(x)=0\) otherwise. Units are probability per gram. The interval probability is the area:

\[
P(125\le X\le 175)=(175-125)\times 0.01=0.50
\]

Under a continuous model, a single exact mass has probability zero:

\[
P(X=150)=0
\]

**Interpretation.** Density is not itself a point probability. Positive probability attaches to intervals of positive width.

### Intermediate solutions

#### I1. Conditional table

Among A-correct items, 43 of 60 are also B-correct:

\[
P(B+\mid A+)=\frac{43}{60}\approx0.7167
\]

Among A-wrong items, 19 of 40 are B-correct:

\[
P(B+\mid A-)=\frac{19}{40}=0.475
\]

#### I2. Pairing

Pairing says which two observations belong to the same unit. Dependence is a property of the joint probability distribution, so pairing alone does not logically force dependence. Here, same-item difficulty can affect both outcomes, and the complete paired table is available, so a paired analysis preserves relevant information.

#### I3. Expected die value

\[
E[X]=\frac{1+2+3+4+5+6}{6}=\frac{21}{6}=3.5
\]

#### I4. Bernoulli variance

For `p=0.7`:

\[
E[X]=p=0.7
\]

\[
Var(X)=p(1-p)=0.7(0.3)=0.21
\]

\[
SD(X)=\sqrt{0.21}\approx0.4583
\]

#### I5. Standard error

\[
\widehat{SE}(\hat p)
=\sqrt{\frac{0.6(0.4)}{100}}
=\sqrt{0.0024}
\approx0.0490
\]

This Wald-style SE is not itself the Wilson interval.

#### I6. Sample-size comparison

Using the chapter Wilson table (same observed rate \(60\%\); nominal 95%):

For \(3/5\):

\[
[0.2307,\ 0.8824],\qquad \text{width}=0.8824-0.2307=0.6517
\]

For \(600/1000\):

\[
[0.5693,\ 0.6299],\qquad \text{width}=0.6299-0.5693=0.0606
\]

Both point estimates equal \(0.60\). With \(\hat p\) and the confidence level held fixed, the larger \(n\) yields a much narrower interval under the binomial sampling model. (In general, Wilson width also depends on \(\hat p\) and the chosen level—not on \(n\) alone; see I18.)

#### I7. Wilson interpretation

Correct:

> The nominal 95% Wilson procedure applied to 60 successes in 100 trials produced `[0.502003,0.690599]` as a range compatible with the underlying binomial success proportion.

Incorrect:

> There is a 95% probability that the fixed `p` lies inside this already-calculated interval.

The incorrect statement uses posterior-probability language without a Bayesian model.

#### I8. Wilson and one answer

The interval is calculated from an aggregate count across 100 modeled trials. It estimates a success proportion. It contains no answer-specific evidence about item 47.

#### I9. Sol decision

\[
CI=[0.825343,0.960123]
\]

\[
0.825343<0.85
\]

The full rules are: Pass when the lower endpoint is at least 0.85; Fail when the observed proportion is below 0.85; Inconclusive when the observed proportion is at least 0.85 but the lower endpoint is below 0.85. Sol’s observed `64/70` exceeds 0.85, but its lower endpoint does not. The recorded result is **INCONCLUSIVE**.

#### I10. McNemar inputs

Concordant:

- both correct: 43;
- both wrong: 21.

Discordant:

- A only correct: 17;
- B only correct: 19.

McNemar uses the discordant counts.

#### I11. McNemar statistic

\[
\chi^2_{CC}
=\frac{(|17-19|-1)^2}{17+19}
\]

\[
=\frac{(2-1)^2}{36}
=\frac{1}{36}
=0.027778
\]

#### I12. Scientific conclusion

Supported:

> The experiment did not establish a statistically significant format difference.

Not supported:

> The two formats are proven equivalent.

#### I16. Independent Bayes problem

\[
P(B)=0.75(0.20)+0.25(0.80)=0.35
\]

\[
P(A\mid B)=\frac{0.75(0.20)}{0.35}
=\frac{0.15}{0.35}
\approx0.4286
\]

#### I17. Same mean, different spread

Dataset A: `2,2,2,2`.

\[
\bar x_A=\frac{2+2+2+2}{4}=2
\]

All deviations are 0, so the sum of squared deviations is 0 and

\[
\sigma^2_A=\frac{0}{4}=0
\]

Dataset B: `0,1,3,4`.

\[
\bar x_B=\frac{0+1+3+4}{4}=\frac{8}{4}=2
\]

| Value | Deviation | Squared |
| ---: | ---: | ---: |
| 0 | \(-2\) | 4 |
| 1 | \(-1\) | 1 |
| 3 | 1 | 1 |
| 4 | 2 | 4 |
| Total | 0 | 10 |

\[
\sigma^2_B=\frac{10}{4}=2.5
\]

The common mean hides that one dataset is constant and the other is numerically spread out.

#### I18. Independent Wilson problem

For \(k=18\), \(n=25\), \(\hat p=18/25=0.72\).

**Two normal quantiles.** The chapter laboratory and many hand calculations use the rounded critical value \(z=1.96\). The chapter Wilson function uses the more precise standard-normal quantile

\[
z=1.959963984540054
\]

With \(z=1.96\) (Section 8 Lab 3 and Section 8.6):

\[
[0.524230,\ 0.857163],\qquad \text{width}\approx 0.332933
\]

With the chapter-function quantile \(z=1.959963984540054\):

\[
[0.524234,\ 0.857161],\qquad \text{width}\approx 0.332928
\]

The two conventions agree to about four decimals after the point; reported six-decimal endpoints should name which \(z\) was used.

**Width comparison with measured 60/100.** Under the chapter-function \(z\), the measured A interval has width \(\approx 0.188596\). The independent \(18/25\) interval is wider. That difference is **not** due to sample size alone: \(n\) differs (\(25\) vs \(100\)), \(\hat p\) differs (\(0.72\) vs \(0.60\)), and the confidence level is the same nominal 95%. The same-rate table in Section 7 isolates the \(n\) effect by holding \(\hat p=0.60\) fixed.

The previously recorded Adventures in AI, Book Six confirmation counts remain unchanged. This exercise is a Wilson check created for teaching.

#### I19. Independent paired comparison

The A margin is \(30+10=40\), and the B margin is \(30+20=50\), so:

\[
\hat\Delta=\frac{20-10}{100}=0.10
\]

\[
\chi^2_{CC}=\frac{(|10-20|-1)^2}{10+20}
=\frac{81}{30}=2.7
\]

The one-degree-of-freedom asymptotic p-value is about 0.10, so this illustration would not reject at a prespecified 0.05 level. That is not proof of equivalence or practical unimportance.

### Advanced solutions

#### A1. Bayes from counts

Out of 1,000:

| Type | Total | Red | Not red |
|---|---:|---:|---:|
| Apple | 100 | 80 | 20 |
| Not apple | 900 | 270 | 630 |
| Total | 1000 | 350 | 650 |

Among 350 red fruits, 80 are apples:

\[
\frac{80}{350}=0.228571\ldots
\]

#### A2. Binomial lower tail

**Assumptions.** Fixed \(n=100\) independent Bernoulli trials with common success probability \(p=0.85\) under the binomial model; \(k=60\) is the upper index of the lower tail. The function below has no input validation beyond Python's arithmetic (for example it does not check \(0\le k\le n\) or \(0\le p\le 1\)).

```python
from math import comb


def binom_cdf_le(k, n, p):
    return sum(
        comb(n, i) * p**i * (1 - p) ** (n - i)
        for i in range(k + 1)
    )


print(f"{binom_cdf_le(60, 100, 0.85):.6e}")
```

**Operations.** `comb(n, i)` is the binomial coefficient \(\binom{n}{i}\). The loop adds \(P(X=i)\) for \(i=0,\ldots,k\). The f-string formats the sum in scientific notation with six digits after the decimal point in the coefficient.

**Expected output:**

```text
1.187706e-09
```

**Complete executable solution:** *Binomial lower-tail probability for the recorded success count* — GitHub educational companion.

#### A3. Linearity proof

**Assumption.** \(X\) is a discrete random variable whose expectation \(E[X]\) exists as an absolutely convergent sum (so rearranging the finite linear combination below is justified).

\[
E[aX+b]
=\sum_x(ax+b)P(X=x)
\]

Distribute:

\[
=a\sum_xxP(X=x)+b\sum_xP(X=x)
\]

Because probabilities sum to one:

\[
=aE[X]+b
\]

#### A4. Variance identity

**Assumption.** \(E[X]\) and \(E[X^2]\) exist and are finite (finite second moment), so \(Var(X)\) is well-defined and finite.

Let `mu=E[X]`.

\[
Var(X)=E[(X-\mu)^2]
\]

\[
=E[X^2-2\mu X+\mu^2]
\]

\[
=E[X^2]-2\mu E[X]+\mu^2
\]

Since `E[X]=mu`:

\[
Var(X)=E[X^2]-2\mu^2+\mu^2
\]

\[
Var(X)=E[X^2]-E[X]^2
\]

#### A5. Bessel correction

The sample mean is chosen from the same data to minimize the sum of squared deviations. Consequently, deviations around the fitted sample mean are, on average, smaller than deviations around the unknown population mean. Dividing by `n-1` corrects this downward bias under the standard independent, identically distributed finite-variance assumptions.

#### A6. Wilson implementation

**Normal quantile.** The default

\[
z=1.959963984540054
\]

is the standard-normal critical value for a two-sided nominal 95% level (leaving 2.5% in each tail), stored at higher precision than the common rounding \(z=1.96\). See also I18 and Book One · Part II — Scientific Depth for Professionals, Section A8.4 for the score-interval derivation (not reprinted here).

**Assumptions / limitations.** Under the binomial sampling model the trial count \(n\) is fixed in advance, while the success count \(K\) is random before observation. After the sample is observed, the realized count \(k\) is a fixed input to the Wilson calculation for that sample. The program therefore requires integer inputs with \(n>0\) and \(0\le k\le n\); it does not validate those constraints. This educational program is not a new research experiment.

```python
import math


def wilson(k, n, z=1.959963984540054):
    p = k / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n)) / den
    half = z/den * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return center - half, center + half


for k, n in [(60,100), (62,100), (64,70), (3,5), (12,20), (600,1000)]:
    lo, hi = wilson(k, n)
    print(k, n, f"{lo:.6f}", f"{hi:.6f}")
```

**Operations.** `p=k/n` is \(\hat p\). `den`, `center`, and `half` implement the Wilson center and half-width. The loop prints six distinct \((k,n)\) pairs; the `60/100` row also serves the same-rate table, giving seven displayed roles in the chapter narrative.

**Expected stdout:**

```text
60 100 0.502003 0.690599
62 100 0.522098 0.709024
64 70 0.825343 0.960123
3 5 0.230724 0.882379
12 20 0.386582 0.781193
600 1000 0.569309 0.629925
```

**Complete executable solution:** *Wilson intervals for the recorded and teaching counts* — GitHub educational companion.

#### A7. Nominal versus actual coverage

For fixed `n`, the count `k` can take only integer values `0,1,...,n`, so only finitely many interval endpoint pairs occur. On any region where the set of counts whose intervals cover \(p\) stays unchanged, coverage is a sum of binomial probability terms and varies continuously with \(p\). When \(p\) crosses an interval endpoint, membership of a count can change and coverage can jump. It is therefore not simply a step function, and exact constant 0.95 coverage at every \(p\) is generally impossible for a non-randomized interval.

#### A8. Reconstruct margins

A correct total:

\[
43+17=60
\]

B correct total:

\[
43+19=62
\]

Thus the paired mosaic reproduces 60/100 and 62/100.

#### A9. Exact McNemar

**Assumptions.** Pairs are independent across items for the conditional binomial model used here. Conditional on the \(36\) discordant pairs, the null of equal directional probability assigns each discordant pair to A-only or B-only with probability \(1/2\) independently. Concordant pairs do not enter the exact discordant-tail calculation.

Conditional on 36 discordant pairs and the null of equal directional probability, let:

\[
X\sim Binomial(36,0.5)
\]

The observed smaller count is 17. A two-sided exact value can be written:

\[
p_{exact}
=2P(X\le17)
\]

with a cap at 1:

\[
p_{exact}
=\min\left(1,\,
2\sum_{j=0}^{17}\binom{36}{j}0.5^{36}
\right)
\]

Because 17 and 19 are very near the center 18, the doubled tail is large:

\[
p_{exact}\approx0.867939
\]

The chapter’s required `0.8676` is the continuity-corrected asymptotic McNemar value; the exact conditional calculation is approximately `0.8679`.

#### A10. Difference interval

\[
\hat\Delta=\frac{19-17}{100}=0.02
\]

\[
SE=\sqrt{
\frac{17+19-(19-17)^2/100}{100^2}
}
\]

\[
=\sqrt{\frac{35.96}{10000}}
\approx0.059967
\]

\[
0.02\pm1.959964(0.059967)
\]

\[
\approx0.02\pm0.1175
\]

\[
\approx[-0.0975,0.1375]
\]

#### A11. Equivalence design

Choose a scientifically meaningful equivalence margin before examining the result. Then design an adequately powered paired equivalence test or interval procedure to determine whether the entire compatible effect range lies inside that margin.

### Laboratory cross-links and educational simulations

Cross-links to Section 8.6 concise laboratory solutions:

| Laboratory item | Section 8.6 / Section 8 locus | Related exercises |
| --- | --- | --- |
| Lab 1 frequencies / alternative seed | Section 8.2; Section 8.6 row “Lab 1 alternative seed” | B13; educational multi-seed table below |
| Lab 3 Wilson \(18/25\) | Section 8.4; Section 8.6 (`z=1.96`) | I18; A6 |
| Lab 4 mosaic / exact McNemar | Section 8.5; Section 8.6 | I10–I12; I19; A8–A10 |

**Wilson derivation follow-up.** The complete score-interval derivation remains in **Book One · Part II — Scientific Depth for Professionals, Section A8.4**. The exercises implement and interpret Wilson numerically (I6, I18, A6) without reprinting that derivation.

**Lab 1 multi-seed educational table** (teaching example simulation from *Coin and die frequencies*; not measured physical coins/dice; not a new historical research experiment). Theoretical fair-coin \(P(H)=0.50\); fair-die \(P(6)=1/6\approx0.167\).

| Seed | Heads/100 | \(\hat P(H)\) | Sixes/600 | \(\hat P(6)\) |
| --- | ---: | ---: | ---: | ---: |
| `20261206` (documented Lab 1) | 54 | 0.54 | 113 | 0.188 |
| `1` | 46 | 0.46 | 89 | 0.148 |
| `42` | 56 | 0.56 | 103 | 0.172 |
| `7` | 51 | 0.51 | 98 | 0.163 |
| `99` | 56 | 0.56 | 104 | 0.173 |

Different seeds may change counts or coincidentally match. Surprising counts under a fair model are not automatic program errors. Reproducibility of a seeded simulation is not scientific validity of the model.


### Review answers

**R1.** A sample space contains all possible outcomes under the specified model; an event is a subset.  
**R2.** Probability of `A` given that `B` occurred.  
**R3.** `P(A|B)=P(A)` when defined; equivalently `P(A∩B)=P(A)P(B)`.  
**R4.** Prior is belief before evidence; evidence is the observed event and its total probability; posterior is the updated conditional probability.  
**R5.** One binary trial coded 0/1.  
**R6.** Fixed number of trials, common `p`, independence, and binary outcomes under the model.  
**R7.** Expected value is a probability-weighted center, not a required outcome.  
**R8.** Population variance divides by `n`; unbiased sample variance divides by `n-1`. Here they are 2 and 2.5.  
**R9.** Variance is squared spread, SD is spread in original units, and SE is sampling spread of an estimator.  
**R10.** `1.187706e-09`.  
**R11.** Sampling uncertainty in an estimated success proportion under a Bernoulli/binomial model.  
**R12.** Target repeated-sampling coverage is 95%; actual discrete coverage varies with `n` and `p`.  
**R13.** Larger samples usually produce more precise estimates; the widths are 0.6517 and 0.0606.  
**R14.** The discordant paired cells only.  
**R15.** No statistically significant difference was established; equivalence was not proven.  
**R21.** The previously recorded research results are the Adventures in AI, Book Six confirmation, pilot, mosaic and Sol counts. The Wilson endpoints, the paired interval, and the McNemar statistic and p-value are calculated from those recorded counts under the stated formulas and assumptions. The fruit Bayes numbers and the continuity-neuron scores are examples created for teaching purposes.  
:::
