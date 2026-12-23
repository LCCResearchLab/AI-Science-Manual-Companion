# Chapter Zero — Quiz Answers

Open this file only after attempting [`../quizzes/quizzes.md`](../quizzes/quizzes.md).

Each answer includes the correct result, a plain-English explanation, calculations when needed, and a book section reference.

---

### Q0-01 — Answer

**Correct result.** A fixed human rule is a decision procedure written by a person and left unchanged by data; a learned model adjusts its parameters from examples so that its outputs move toward labeled targets.

**Plain English.** Rules are authored; models are fitted. The scientific question later is not “did code run?” but “did learning on training examples produce honest performance on unused examples?”

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §1–§3 (traditional rules vs learning from examples).

**If you missed this.** A neural network that never updates weights is still “code,” but it is not learning in the Manual’s sense.


### Q0-02 — Answer

**Correct result.** A printed number can look precise or “confident” while resting on a flawed split, a leaked test set, an ILLUSTRATIVE teaching value treated as MEASURED evidence, or a bug that still produces tidy decimals.

**Plain English.** Scientific reliability is about provenance and protocol, not typography. A confident printout is not a sealed claim.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7 (first practical comparative experiment; honest reading of outputs).


### Q0-03 — Answer

**Correct result.** Keeping a test set unused during teaching means those rows never influence parameter updates, model selection, or “peeking” decisions before the final examination score is reported.

**Plain English.** The test set is the sealed exam. If it coaches the student, the grade is no longer independent.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7.1–§7.4 (task definition; training vs unused test examples).


### Q0-04 — Answer

**Correct result.** Comparing rules and learning on the same examples isolates the method difference: any score gap then reflects procedure, not a quietly changed dataset.

**Plain English.** If each method saw different fruit rows, you could not tell whether learning helped or whether the data changed.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7.1 / §7.8 (same independent test for both methods).


### Q0-05 — Answer

**Correct result.** Record the mismatched quantity, the laboratory program name/version, the random seed (if any), the environment notes, and whether the Manual labels the target MEASURED, DERIVED, ILLUSTRATIVE, or NOT_RECOVERED.

**Plain English.** Differences are scientific events. Logging provenance lets you diagnose a local bug versus a real disagreement with sealed evidence.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7 / Scientific Appendix reproducibility notes.


### Q0-06 — Answer

**Correct result.** Training accuracy of 100% can mean memorization of the teaching rows; it does not by itself prove performance on unused examples or on the real task outside the toy set.

**Plain English.** Perfect homework is not the same as a fair exam. Later chapters formalize independent-test metrics for this reason.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7.4–§7.5 (tiny network train accuracy vs test performance).


### Q0-07 — Answer

**Correct result.** Changing seeds after seeing poor test results is a form of peeking: you are selecting a lucky random draw using test information, which inflates apparent performance and destroys pre-registered honesty.

**Plain English.** Re-rolling dice until the exam looks good is not science. Seeds belong in the protocol before the sealed exam is opened.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7.4 (training configuration / seeds as protocol).


### Q0-08 — Answer

**Correct result.** An ILLUSTRATIVE number is a teaching example chosen for clarity; a MEASURED sealed result is a recovered educational measurement with provenance that must not be silently “improved.”

**Plain English.** Illustrative values explain ideas. Measured seals are evidence. Mixing the labels turns a classroom sketch into a false claim.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero evidence labels / §7 provenance discussion.


### Q0-09 — Answer

**Correct result.** The Scientific Appendix can hold denser proofs, formal definitions, and extended derivations; the main chapter still teaches the beginner path first in plain English and worked examples.

**Plain English.** Appendix depth supports the chapter; it does not replace the teaching sequence for readers without a mathematics background.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero Scientific Appendix §A (deepens without replacing the beginner path).


### Q0-10 — Answer

**Correct result.** Python executes procedures and reproduces numbers; the science is the definitions, protocols, evidence labels, and claims. Treating runnable code as automatically correct confuses the instrument with the measurement theory.

**Plain English.** A microscope is not the biology. Python is the laboratory instrument the Manual uses to check teaching calculations.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter Zero §7 bridge; Chapter One §1 (Python as scientific instrument).
