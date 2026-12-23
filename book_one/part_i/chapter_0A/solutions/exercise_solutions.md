<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter 0A — Worked Solutions

**Exercise 1.** ID 20: weight 0.167351, redness 0.598472. Ground truth uses redness `>= 0.58`, so the label is 1. The human rule requires redness `> 0.60`, so it predicts 0. ID 4: weight 0.149986 is less than 0.15, so the ground-truth label is 0 even if a rounded display looks like 0.150.

**Exercise 2.** Default seeds with the companion program should match the chapter table: 95% / 60% / 100%.

**Exercise 3.** Initial `b2 = 0.0`; final `b2 ≈ -0.409`. Learning changed a stored parameter.

**Exercise 4.** (a) Epoch: one complete pass through the training dataset. Learning rate: controls the size of a parameter adjustment. The gradient of the loss points toward increasing loss; the negative gradient points toward decreasing loss, so the update steps opposite the gradient. Here the learning-rate setting is 0.4. SGD: uses gradients estimated from individual examples or small batches rather than from the entire dataset at once; in this experiment’s script, one update follows each training example. (b) `100 × 600 = 60,000` updates. Strong answers also say the settings are an illustrative protocol, not claimed to be optimal.

**Exercise 5.** One valid example is training ID 22: weight 0.376521, redness 0.789446, training label 1. The test definition rejects weights above 0.32, so it would assign label 0. This shows a real training–test discrepancy. It does not, by itself, prove that the discrepancy caused every network error or the 60% test accuracy. Some network errors, such as IDs 1, 4 and 11, are light fruits below 0.15. A complete causal account would require further controlled experiments.

---
