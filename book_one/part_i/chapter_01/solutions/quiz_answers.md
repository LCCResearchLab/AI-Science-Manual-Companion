# Chapter One — Quiz Answers

Open this file only after attempting [`../quizzes/quizzes.md`](../quizzes/quizzes.md).

Each answer includes the correct result, a plain-English explanation, calculations when needed, and a book section reference.

---

### Q1-01 — Answer

**Correct result.** Python is treated as a scientific instrument because it must reproduce teaching calculations under a stated protocol, not because “the code ran” is itself a scientific claim.

**Plain English.** Instruments can be misused. The Manual’s standard is transparent, checkable computation tied to provenance—not automation for its own sake.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §1 (Python as a scientific instrument).


### Q1-02 — Answer

**Correct result.** Source code states the procedure; the interpreter executes that procedure; the operating system manages files and processes; the processor performs the arithmetic; memory holds the working values. Together they implement the laboratory, but none of them alone is the scientific claim.

**Plain English.** Think of a written recipe (source), a cook following it (interpreter), the kitchen (OS), the hands (CPU), and the counters (memory).

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §1.3 (From Python text to processor and memory).


### Q1-03 — Answer

**Correct result.** A terminal application is the window/program that displays text I/O; a shell is the command language interpreter inside it that reads commands such as `pwd` or `python` and launches programs.

**Plain English.** The terminal is the room; the shell is the conversation partner that understands commands.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §2.4 (Terminal vs shell prompts).


### Q1-04 — Answer

**Correct result.** AI-generated code can execute without error while implementing the wrong formula, the wrong split, the wrong provenance, or a silent approximation—so successful execution is not scientific correctness.

**Plain English.** A program that “runs” only shows that Python accepted the instructions and produced some output. It does not certify that those instructions match the Manual’s mathematics, protocol, or sealed evidence. Interpreters check that statements are executable; they do not check educational honesty. Chapter Zero’s warnings apply inside generated scripts too.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §8 (AI-mistake demonstrations; runnable vs scientifically correct).

### Q1-05 — Answer

**Correct result.** The ordinary mean is \(\frac{0.5+0.5+1.0}{3}=\frac{2}{3}\approx 0.666666\ldots\)

**Plain English.** Add the values, divide by how many there are. Do not hard-code a rounded “pretty” mean if the laboratory asks for the computed value.

**Calculation.**
\[
\bar x=\frac{0.5+0.5+1.0}{3}=\frac{2.0}{3}=0.666666\ldots
\]

**Book reference.** Chapter One §5.6 (Mean function / laboratory mean).


### Q1-06 — Answer

**Correct result.** \(0.20\times 3.0=0.60\).

**Plain English.** This is ordinary multiplication; the educational point is to trust the instrument’s arithmetic and write the exact product used downstream.

**Calculation.**
\[
0.20\times 3.0=0.60
\]

**Book reference.** Chapter One §4 (Variables, data types and operators).


### Q1-07 — Answer

**Correct result.** Starting from \(0.0\), the running total becomes \(0.10\), then \(0.30\), then \(0.60\).

**Plain English.** A cumulative sum walks through the list once, adding each value to a running total—the same pattern later laboratories use for totals and means.

**Calculation.**
\[
\begin{align*}
t_0&=0.0\\
t_1&=0.0+0.10=0.10\\
t_2&=0.10+0.20=0.30\\
t_3&=0.30+0.30=0.60
\end{align*}
\]

**Book reference.** Chapter One §5.3–§5.4 (Loops; running totals).


### Q1-08 — Answer

**Correct result.** `pwd` (print working directory).

**Plain English.** Before running a laboratory, confirm you are in the intended folder so relative paths resolve to the companion files you think you are using.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §2.5–§2.7 (Workspace and terminal commands).


### Q1-09 — Answer

**Correct result.** The quotation marks mark a string literal—the characters `Hello, AI` as data—not a variable name or a numeric expression.

**Plain English.** Quotes say “treat this as text.” Without them, Python would look for names or operators instead of printing the phrase.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §3.3 (Anatomy of print).


### Q1-10 — Answer

**Correct result.** Indentation marks which statements belong to the `if` body; Python uses indentation as structure, not as optional decoration.

**Plain English.** Lined-up spaces tell Python “these lines happen only when the condition is true.”

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §5.1–§5.2 (Indentation; conditions).


### Q1-11 — Answer

**Correct result.** No. `def add(a, b):` only defines the function object; the addition runs later when `add(...)` is called.

**Plain English.** Defining a recipe does not cook the meal. Calling the function executes the body.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §5.5 (Functions — add).


### Q1-12 — Answer

**Correct result.** Section 8 demonstrates (1) AI-generated code that runs while implementing the wrong scientific procedure, and (2) plausible-looking numeric output that is still educationally unacceptable without protocol/provenance checks.

**Plain English.** The lesson is dual: wrong method, and over-trusted output—even when the terminal looks happy.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §8 (AI-mistake demonstrations).


### Q1-13 — Answer

**Correct result.** The documented Chapter Zero rules-test accuracy is **95%** (`rule_test_accuracy = 0.95`).

**Plain English.** When a quiz asks for the sealed teaching figure, quote that figure—do not retune a local run and present a different number as if it were the Manual’s documented score.

**Calculation / provenance.** Companion sealed educational JSON (`book_one/part_i/chapter_0A/datasets/ch0_dual_experiment_results.json` and `ch0_rules_vs_learning.py`) records:
- rules test accuracy = 0.95 (95%),
- neural-net test = 0.60 (60%),
- neural-net train = 1.00 (100%).

**Book reference.** Chapter One §9 / continuity with Chapter Zero dual experiment; Chapter Zero rules-vs-learning laboratory.

### Q1-14 — Answer

**Correct result.** Changing Chapter Zero seeds after seeing neural-network results would use outcome information to select a luckier protocol, damaging honesty and breaking comparability with sealed educational evidence.

**Plain English.** Beautifying results by re-seeding is peeking. Seeds are part of the sealed protocol.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §9 / Chapter Zero seed discipline.


### Q1-15 — Answer

**Correct result.** The JSON example must **compute** `mean` from the listed values so the saved artifact reflects the procedure. Typing `0.7` by hand can disagree with the data.

**Plain English — two different failure modes.**
1. **Undocumented rounding / hard-coding error:** someone may write `0.7` thinking it is a harmless round of \(2/3\approx 0.666\ldots\). That is still scientifically wrong in a laboratory artifact because the stored field no longer matches the computation the notebook claims.
2. **Deliberate falsification:** the same typed `0.7` can also be used to invent a prettier result. The Manual cannot read intent from the file; therefore the protocol requires a computed field so honest mistakes and dishonest edits are both rejected by the same check.

**Calculation.** For inputs whose true mean is \(2/3\), hard-coding `0.7` already mismatches the computed mean by \(0.7-2/3\approx 0.0333\ldots\).

**Book reference.** Chapter One §7 / save-results laboratory (computed fields in saved JSON).

### Q1-16 — Answer

**Correct result.** Saving outputs and asserting known values catch many local mistakes, but reproducibility also needs documented protocol, seeds, versions, provenance labels, and independence of the evaluation set—assertions alone cannot invent a missing scientific design.

**Plain English.** Tests are guards, not the whole laboratory notebook.

**Calculation.** Not required for this conceptual item — the result is a definition / distinction, not a numeric evaluation.

**Book reference.** Chapter One §7 (save+assert vs full reproducibility).
