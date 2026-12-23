# Chapter Zero — Exercises

## Practical Exercises

**Exercise 1.** Write, on paper, a traditional rule for salary with overtime after 40 hours at 1.5× pay. Your formula must be correct for **any** non-negative hours worked (including fewer than 40 hours), not only for weeks that already exceed 40. Trace: 45 hours at $20/hour before tax. Also state the pay for 30 hours at $20/hour before tax.

**Exercise 2.** Using test example ID 20, show why the human rule predicts 0 while the ground-truth label is 1. Using ID 4, show why the label is 0 even though a rounded weight of 0.150 looks borderline.

**Exercise 3.** From `book_one/part_i/chapter_0A/python/`, run the companion educational script `ch0_rules_vs_learning.py`. Confirm rules 95%, NN test 60%, NN train 100%. If your results differ, record your Python version and output. (Do **not** require a private research checkout. Optional educational copies of results JSON also live under `book_one/part_i/chapter_0A/datasets/`.)

**Exercise 4.** Open the companion educational results JSON  
`book_one/part_i/chapter_0A/datasets/ch0_dual_experiment_results.json`  
(or the matching fields written by `ch0_rules_vs_learning.py`). List the **initial** `b2` value and the **final** `b2` value. In one sentence, what does the change show?

**Exercise 5.** (Research-book bridge.) From *Adventures in AI* Book One or Two, write three sentences: what was taught or changed, what behavioral evidence was reported and what additional evidence you would want before accepting an internal explanation.

**Exercise 6.** (Training vocabulary.) Using the glossary box in Section 7.4: (a) in your own words, define epoch, learning rate and SGD; (b) the network makes one update after each training example, there are 100 training examples, and training lasts 600 epochs — how many small updates is that **in total**?

---

## Advanced / review items

Attempt these after Exercises 1–6. Answers are in [`CHAPTER_ZERO_COMPLETE_EXERCISE_SOLUTIONS_V4_3.md`](CHAPTER_ZERO_COMPLETE_EXERCISE_SOLUTIONS_V4_3.md) under **Solutions — Advanced / review items**.

**A1.** In one or two sentences, contrast traditional programming with supervised learning.

**A2.** What does memory hold while a program runs, and what does the processor do with instructions?

**A3.** Does the name “neural network” mean the model is a biological brain replica? Answer yes or no and justify briefly.

**A4.** In the Section 4.3 teaching neuron, name the two inputs and the three parameters (\(w_1\), \(w_2\), \(b\)).

**A5.** Using the sealed teaching values \(x_1=0.6\), \(w_1=0.5\), \(x_2=0.8\), \(w_2=-0.2\), \(b=0.1\), compute \(z\).

**A6.** Why must rules and learning be scored on the **same** independent test examples?

**A7.** From the sealed 20-fruit table: which test ID does the traditional rule get wrong? List the test IDs the neural network gets wrong.

**A8.** State one **observed** result from the sealed experiment and one **overclaim** you should not make from that single run.

**A9.** Give one historical example from Section 5 with motivation, achievement, and remaining limitation.

**A10.** Multiple choice — Independent-test accuracy of 60% with training accuracy of 100% most nearly means: (a) the model is ready for any fruit photograph; (b) strong training performance alone does not prove independent-test performance; (c) the traditional rule must be deleted; (d) seeds should be changed until the network wins.
