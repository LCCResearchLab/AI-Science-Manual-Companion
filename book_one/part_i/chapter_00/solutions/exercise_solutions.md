<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Zero — Worked Solutions

Attempt the exercises before reading these solutions. The complete earlier solution bank is preserved in [`../preserved/CHAPTER_ZERO_COMPLETE_EXERCISE_SOLUTIONS_V4_3.md`](../preserved/CHAPTER_ZERO_COMPLETE_EXERCISE_SOLUTIONS_V4_3.md). The fruit-experiment exercises now belong to Chapter 0A.

## Practical Exercises

**Exercise 1.** Overtime rule that works for any hours \(h\ge 0\) at hourly rate \(r\):
\[
\mathrm{pay}=r\cdot\min(h,40)+1.5\,r\cdot\max(h-40,0).
\]
Equivalently: if \(h\le 40\), pay \(=r\cdot h\); if \(h>40\), pay \(=40r+1.5r(h-40)\).
Do not write a formula that silently assumes \(h\ge 40\).

Trace at \(r=20\):
- \(h=45\): regular \(40\times 20=800\); overtime \(5\times 30=150\); total **$950** before tax.
- \(h=30\): no overtime; pay \(=30\times 20=\) **$600** before tax.

The rule is fixed in advance; no example-driven weight update occurs.

**Exercise 2.** Bridge answers will vary. A complete answer names what was taught or changed, what behavioral evidence was shown, and what further evidence would be needed before trusting an internal explanation.

## Advanced / review items

**A1.** Traditional programming uses human-written rules that the computer executes. Supervised learning adjusts model parameters using examples so outputs better match desired answers.

**A2.** Memory holds the running program and working data; the processor fetches instructions from memory and executes them.

**A3.** No. The name reflects historical inspiration. Artificial networks are mathematical and engineering systems, not accurate biological replicas.

**A4.** Inputs: x1, x2. Parameters: w1, w2, b.

**A5.** z = 0.5(0.6) + (-0.2)(0.8) + 0.1 = 0.24.

**A9.** Example: Perceptrons aimed at trainable classification; succeeded on certain linearly separable tasks; limited on richer patterns (Minsky and Papert, 1969). Other Section 5 examples are also valid.
