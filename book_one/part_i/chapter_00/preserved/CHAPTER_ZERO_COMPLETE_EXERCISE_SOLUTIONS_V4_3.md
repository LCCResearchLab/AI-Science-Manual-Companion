# Chapter Zero — Solutions


Study the chapter first. Work Beginner items before Advanced items. Solutions are in this chapter’s `solutions/` folder — attempt each item before reading answers.

---

## Solutions — Practical exercises

**Exercise 1.** Overtime rule that works for any hours \(h\ge 0\) at hourly rate \(r\):
\[
\mathrm{pay}=r\cdot\min(h,40)+1.5\,r\cdot\max(h-40,0).
\]
Equivalently: if \(h\le 40\), pay \(=r\cdot h\); if \(h>40\), pay \(=40r+1.5r(h-40)\).  
Do **not** write a formula that silently assumes \(h\ge 40\).

Trace at \(r=20\):
- \(h=45\): regular \(40\times 20=800\); overtime \(5\times 30=150\); total **$950** before tax.
- \(h=30\): no overtime; pay \(=30\times 20=\) **$600** before tax.

*Reasoning:* the rule is fixed in advance; no example-driven weight update occurs.

**Exercise 2.** Use the recorded teaching numbers (six-decimal masses).

**Fruit / ID 20.** Mass \(0.167351\) kg; redness \(0.598472\).  
- Test-definition label is **1** (apple-like) because mass is in \([0.15, 0.32]\) and redness \(\ge 0.58\).  
- Traditional rule predicts **0** because redness must be \(> 0.60\), and \(0.598472\) fails that stricter cut.  
So the program is wrong on a case the definition counts as apple-like — rule brittleness at the boundary.

**Fruit / ID 4.** Mass \(0.149986\) kg; redness \(0.770765\); expected label **0**.  
- Minimum mass in the definition is \(0.150000\) kg.  
- Difference: \(0.150000 - 0.149986 = 0.000014\) kg \(= 14\) milligrams below the threshold.  
- Rounding mass to three decimals as \(0.150\) would hide that gap; six decimals keep the label honest. The traditional program correctly predicts **0**; a neural-network score near \(1\) can still be wrong.

*Reasoning:* compare rule output to the ground-truth label row-by-row with the sealed precision; do not “fix” labels to flatter the rule.

**Exercise 3.** From `book_one/part_i/chapter_0A/python/`, run `ch0_rules_vs_learning.py` (companion educational copy — portable; no private research path). Educational sealed targets taught in the chapter: rules test accuracy **95%**, neural-net test **60%**, neural-net train **100%**. If your run differs, record Python version and full stdout.  
*Reasoning:* disagreement is a scientific event to document, not a prompt to edit seeds.

**Exercise 4.** From `book_one/part_i/chapter_0A/datasets/ch0_dual_experiment_results.json` (companion-shipped):
- initial `b2` = **0.0**
- final `b2` = **−0.40875**

*Reasoning:* the change shows that learning adjusted an internal parameter using examples — unlike a fixed rule.

**Exercise 5.** Bridge answers will vary. A complete answer names (i) what was taught/changed, (ii) what behavioral evidence was shown, (iii) what further evidence would be needed before trusting an internal explanation.  
*Reasoning:* Adventures books report research evidence; the Manual teaches instruments without substituting for that evidence.

**Exercise 6.** (a) Epoch ≈ one full pass over the training examples; learning rate ≈ step size of each update; SGD ≈ updating from one example (or a small batch) at a time.  
(b) One update per example × 100 examples × 600 epochs = **60 000** small updates in total (also equal to 100 updates per epoch × 600 epochs).  
*Reasoning:* the question asks for the **total** update count across the whole training run, not only the per-epoch figure.


## Solutions — Advanced / review items

**A1.** Traditional programming uses human-written rules that the computer executes. Supervised learning adjusts model parameters using examples so outputs better match desired answers.

**A2.** Memory holds the running program and working data; the processor fetches instructions from memory and executes them.

**A3.** No. The name reflects historical inspiration. Artificial networks are mathematical/engineering systems, not accurate biological replicas.

**A4.** Inputs: x1, x2. Parameters: w1, w2, b.

**A5.** z = 0.5(0.6) + (-0.2)(0.8) + 0.1 = 0.24.

**A6.** Otherwise differences could reflect different questions, not different methods.

**A7.** Rule wrong: ID 20. NN wrong: IDs 1, 2, 4, 10, 11, 12, 13, 15.

**A8.** Observed: perfect train accuracy and much lower test accuracy on this run; rule beat NN on the shared test set. Overclaim: asserting a fully proven single cause (for example, “definitely only overfitting”) without further controls.

**A9.** Example: Perceptrons aimed at trainable classification; succeeded on certain linearly separable tasks; limited on richer patterns (Minsky and Papert, 1969). Other Section 5 examples are also valid.

**A10.** (b).
