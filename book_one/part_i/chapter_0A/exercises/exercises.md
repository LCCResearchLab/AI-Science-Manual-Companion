<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter 0A — Practical Exercises

## Practical Exercises

**Exercise 1.** Using test example ID 20, show why the human rule predicts 0 while the ground-truth label is 1. Using ID 4, show why the label is 0 even though a rounded weight of 0.150 looks borderline.

**Exercise 2.** Run the companion program:

```bash
python3 ch0_rules_vs_learning.py
```

Confirm rules 95%, NN test 60%, NN train 100%. If your results differ, record your Python version and output. Keep any newly produced results file separate from the original recorded experimental results.

**Exercise 3.** Using the original recorded experimental results, list the final `b2` value. Compare it with the initial `b2`. In one sentence, what does the change show?

**Exercise 4.** Using the training ideas in Section 6: (a) in your own words, define epoch, learning rate and SGD. Everyday definitions are enough; the detailed mathematics is taught later, including Book Two, Chapter Seven for epochs and SGD. (b) the network makes one update after each training example, there are 100 training examples, and training lasts 600 epochs — how many small updates is that?

**Exercise 5.** Using the original recorded training table, identify one heavier training example whose training label is 1 and whose weight is above 0.32. State the label that the test definition would assign. Then say why that observation, by itself, is not yet a complete explanation of the network’s 60% test accuracy.

---
