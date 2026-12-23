# Chapter One — Solutions

## Answers and Worked Solutions

### Review questions — worked reasoning

1. **Python as instrument.** We use it to calculate, experiment and verify AI ideas.  
2. **Execution chain.** Source is human-readable instructions written in the Python language; the interpreter (the installed program) manages execution; OS mediates resources; processor/memory perform operations (Chapter Zero).  
3. **Terminal vs shell.** The terminal is the window application; the shell is the command interpreter running inside it, which reads your commands and carries them out.  
4. **AI code risk.** Running proves only the syntax and execution levels, not scientific correctness (Section 8.1).  
5. **Mean.** Sum `2.0`, mean `2/3 ≈ 0.6667` (Python displays `0.6666666666666666`).  
6. **Scaling.** `0.20 * 3.0 = 0.60` (Python displays `0.6000000000000001`; Section 4.4).  
7. **Trace.** `0.10` → `0.30` → `0.60` (a step-by-step Python loop displays `0.1`, `0.30000000000000004`, `0.6000000000000001`).  
8. **`pwd`.**  
9. **A string: data that is displayed, not calculated.**  
10. **Those lines belong to the `if` block and run only when the condition is `True`.**  
11. **No — definition only; call executes.**  
12. **Wrong ordinary mean (`/(n-1)`) and wrong human-rule threshold (`>= 0.50` vs `> 0.60`).**  
13. **95%.**  
14. **Breaks reproducibility and honesty.**  
15. **Otherwise the file records a claim you never computed; science needs calculated evidence plus independent checks.**
16. **Save+assert verifies a calculation; reproducibility also needs enough information to repeat the experiment.**

### Practical exercises — complete worked solutions

### Exercise 1
**Reasoning.** Ask the interpreter for its version, then write it down.  
**Commands.** macOS/Linux Terminal: `python3 --version`. Windows PowerShell: `python --version` (if that fails: `py --version`).  
**Expected:** one line beginning `Python 3.`, for example `Python 3.14.5`.  
**Record.** Copy the line into `lab_notes.txt` in `ai_lab`, together with the date and your operating system.  
**Verification.** The recorded line begins with `Python 3.`.

### Exercise 2
**Reasoning.** Plain-text file + correct working directory.  
**Step 1 — create and enter the workspace** (macOS/Linux):

```text
cd ~/Documents
mkdir ai_lab
cd ai_lab
pwd
```

Windows PowerShell: `cd ~\Documents`, `mkdir ai_lab`, `cd ai_lab`, `pwd`.  
`pwd` must end with `ai_lab`.

**Step 2 — save the program** in the editor as `Documents/ai_lab/hello.py` (Windows: `Documents\ai_lab\hello.py`), plain text, name exactly `hello.py`:

<!-- verify id=ex2_hello mode=stdout file=hello.py -->
```python
print("Hello, AI Science Manual")
print("2 + 3 =", 2 + 3)
```

**Step 3 — check the file is there:** `ls` (Windows: `dir`) lists `hello.py`, not `hello.py.txt`.  
**Step 4 — run:** `python3 hello.py` (Windows: `python hello.py`).  
**Expected output:**

<!-- expected id=ex2_hello -->
```text
Hello, AI Science Manual
2 + 3 = 5
```

Note the spaces in `2 + 3 = 5` (digit, space, plus, space, digit, space, equals, space, digit).

**Verification.** Matches expected lines exactly.

### Exercise 3
`print` = function name; `(...)` = parentheses holding the argument; `"Hello, AI"` = string (data, displayed exactly).

### Exercise 4
**Code:**

<!-- verify id=ex4 mode=stdout file=ex4_reassign.py -->
```python
x = 5
print(x)
x = x + 2
print(x)
```

**Expected output:**

<!-- expected id=ex4 -->
```text
5
7
```

**Verification.** Second print shows reassignment.

### Exercise 5
**Code:**

<!-- verify id=ex5 mode=stdout file=ex5_sample.py -->
```python
sample = {"weight_kg": 0.24, "redness": 0.70, "label": 1}
print(sample["weight_kg"])
print(sample["redness"])
print(sample["label"])
```

**Expected output:**

<!-- expected id=ex5 -->
```text
0.24
0.7
1
```

(Python prints `0.7` for the float value `0.70`.)

### Exercise 6
**Code:**

<!-- verify id=ex6 mode=stdout file=ex6_rule.py -->
```python
def rule_predict(weight_kg, redness):
    if 0.15 <= weight_kg <= 0.30 and redness > 0.60:
        return 1
    return 0

print(rule_predict(0.24, 0.70))
print(rule_predict(0.35, 0.90))
```

**Expected output:**

<!-- expected id=ex6 -->
```text
1
0
```

**Verification.** Second sample fails the weight upper bound `0.30`.

### Exercise 7
**Code** (Section 5.3):

<!-- verify id=ex7 mode=stdout file=ex7_loop.py -->
```python
redness_scores = [0.60, 0.80, 0.70]
total = 0.0
for r in redness_scores:
    total = total + r
print(total)
```

**Table:** iteration 1 → `0.60`, iteration 2 → `1.40`, iteration 3 → `2.10`.  
**Expected output:**

<!-- expected id=ex7 -->
```text
2.0999999999999996
```

**Verification.** Hand sum `2.10`. The display is the result of three rounded floating-point additions of approximately stored inputs; it is one small step below the float that Python uses for `2.1` (Section 4.4). The `enumerate` version is in Section 5.4.

### Exercise 8
**Code** (function bodies use four spaces, as in Section 5.1; final `print` calls are top-level):

<!-- verify id=ex8 mode=stdout file=ex8_functions.py -->
```python
def add(a, b):
    result = a + b
    return result

def mean(values):
    total = sum(values)
    return total / len(values)

print(add(4, 2))
print(mean([0.6, 0.8, 0.7]))
```

**Every instruction:**

- `def add(a, b):` — define `add` with parameters `a`, `b`; nothing runs yet.  
- `result = a + b` and `return result` — a local sum, sent back to the caller.  
- `def mean(values):` — define `mean` with one parameter, a list.  
- `total = sum(values)` — add the items.  
- `return total / len(values)` — divide by the number of items and send the result back.  
- `print(add(4, 2))` — call `add` with arguments `4` and `2`, then display the returned `6`. Python works from the inside out: first the call, then `print`.  
- `print(mean([0.6, 0.8, 0.7]))` — call `mean` with the list as its one argument, then display the returned value.

**Expected output:**

<!-- expected id=ex8 -->
```text
6
0.7000000000000001
```

**Floating-point note.** The second line is **not** the float nearest to `0.7` (that float displays as `0.7`). The inputs are stored approximately, and the summation and the division are each rounded, so the result lands one small step above it (Python 3.12 or newer; Section 5.6). Older versions may show `0.6999999999999998`. Either agrees with `0.7` under `math.isclose`.  
**Verification.** Hand calculations `4 + 2 = 6` and `2.1 / 3 = 0.7`.

### Exercise 9
**Broken program** (`ex9_broken.py`) — uses `total` before giving it a value:

<!-- verify id=ex9_broken mode=error:NameError file=ex9_broken.py -->
```python
print(total)
```

**Representative error message:**

<!-- expected id=ex9_broken -->
```text
Traceback (most recent call last):
  File "your_project/ai_lab/ex9_broken.py", line 1, in <module>
    print(total)
          ^^^^^
NameError: name 'total' is not defined
```

**Diagnosis.** Last line: `NameError`; line 1; the name `total` was never assigned.  
**Corrected program** (`ex9_fixed.py`):

<!-- verify id=ex9_fixed mode=stdout file=ex9_fixed.py -->
```python
total = 1
print(total)
```

**Expected output of the corrected program:**

<!-- expected id=ex9_fixed -->
```text
1
```

**Verification.** Re-run: the program prints `1` and no error appears.

### Exercise 10
**Step 1 — create and activate the environment** inside `ai_lab` (Section 9.1): macOS/Linux `python3 -m venv .venv` then `source .venv/bin/activate`; Windows PowerShell `python -m venv .venv` then `.\.venv\Scripts\Activate.ps1`. The prompt begins with `(.venv)`.  
**Step 2 — install:** `python -m pip install numpy`.  
**Step 3 — verify the environment:** `python -m pip show numpy` prints `Name: numpy` and a `Version:` line. Record the version.  
**Step 4 — run** `numpy_intro.py` (Section 9.2) with `python numpy_intro.py`.  
**Expected:**

```text
[0.72 0.7 ]
1.42
```

**Verification.** Hand calculation `0.24 x 3.0 + 0.70 x 1.0 = 0.72 + 0.70 = 1.42`. If you see `ModuleNotFoundError: No module named 'numpy'`, NumPy is not installed in the Python that ran the program: either the environment is not active in this window (activate it and run again), or NumPy was not installed in it (repeat Step 2 with the environment active).

### Exercise 11
**Reasoning.** Calculate the mean from data, write JSON, reload JSON, then assert. The program below prints one line per stage.

<!-- verify id=ex11 mode=stdout file=ex11_stages.py checkfile=ex11_results.json:ex11_json -->
```python
import json
import math
from pathlib import Path

values = [0.6, 0.8, 0.7]
mean = sum(values) / len(values)
print("1 Calculated mean:", mean)
results = {"values": values, "mean": mean}
out = Path("ex11_results.json")
out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print("2 Saved file:", out.name)
loaded = json.loads(out.read_text(encoding="utf-8"))
print("3 Reloaded values:", loaded["values"], "mean:", loaded["mean"])
assert math.isclose(loaded["mean"], 0.7)
assert loaded["values"] == values
print("4 Verification: PASS")
```

New details: `out.name` is the file-name part of the path. `loaded["values"] == values` compares two lists item by item. Using `==` is safe here because Python’s `json` module writes each ordinary finite float with enough digits for Python to read back exactly the same float. That guarantee belongs to Python’s `json` module and to ordinary finite floats such as these; other JSON software, or special values such as infinity and “not a number”, may not restore values exactly.

**Expected output:**

<!-- expected id=ex11 -->
```text
1 Calculated mean: 0.7000000000000001
2 Saved file: ex11_results.json
3 Reloaded values: [0.6, 0.8, 0.7] mean: 0.7000000000000001
4 Verification: PASS
```

**Saved file `ex11_results.json`:**

<!-- expected id=ex11_json -->
```json
{
  "values": [
    0.6,
    0.8,
    0.7
  ],
  "mean": 0.7000000000000001
}
```

**Changed-input cycle:** run `save_results_changed.py` (Section 9.3): values `[0.5, 0.5, 1.0]`, expected mean `2/3`, output `Verified loaded mean: 0.6666666666666666`.  
**Verification.** Both assertions pass; reloaded values equal the inputs. Companion program: `ch1_save_results.py` (Appendix G).

### Exercise 12
**Run the reader version of the Chapter Zero program** (Section 10.3). From the companion folder:

```text
python3 book_one/part_i/chapter_01/python/ch0_rules_vs_learning_reader.py \
  --out-path /tmp/ch0_results.json
```

The backslash continues the command onto the next line; both lines together are one command (or type them as one unbroken line).

**Expected:** `Traditional rules accuracy on test set: 95.00%`, `Tiny neural network accuracy on test set: 60.00%`, `Tiny neural network accuracy on train set: 100.00%`.  
**Full reproduction (optional):** `python3 book_one/part_i/chapter_01/python/ch1_reproduce_ch0_identified.py` adds the SHA-256 identity check of the protected Chapter 0A program (`a58658cd…a616` MATCH), the same-experiment check, and the recorded seeds; it ends with `RESULT: PASS`.  
**Record** your Python version and the three scores. If anything differs, record your output; do not change seeds.  
**Transparency note.** Appendix H prints the complete original program for scientific transparency. To run the experiment, use the reader version: it performs the identical experiment without overwriting the original documented files.

### Exercise 13
**Reasoning.** One example is not enough (Section 8.3). Paste the AI’s function body in place of the body below, keep the name `mean_from_ai`, and verify it on several independently calculated test cases, including the single-item edge case.

<!-- verify id=ex13 mode=stdout file=ex13_test_ai_mean.py -->
```python
import math

def mean_from_ai(values):
    return sum(values) / len(values)

print(math.isclose(mean_from_ai([0.6, 0.8, 0.7]), 0.7))
print(math.isclose(mean_from_ai([1, 2, 3]), 2.0))
print(math.isclose(mean_from_ai([5]), 5.0))
print(math.isclose(mean_from_ai([0, 0, 0]), 0.0))
print(math.isclose(mean_from_ai([0.5, 0.5, 1.0]), 2.0 / 3.0))
```

**Expected output for a correct function:**

<!-- expected id=ex13 -->
```text
True
True
True
True
True
```

**Verification.** Accept the AI’s function only if every line prints `True` and nothing crashes. Reject an answer that returns `1.05` for `[0.6, 0.8, 0.7]`, or crashes with `ZeroDivisionError` for `[5]`. Five passing tests are evidence that the function is correct **on these five cases**; they are not a proof that it is correct for every possible input. The more varied your independently calculated cases (ordinary, special and edge cases), the stronger the evidence.

### Exercise 14
**Prediction:** `True`, then `False` (fruits is now 4), then `4`.

**Program** — source code to type and save as `ex14_assign_compare.py`:

<!-- verify id=ex14 mode=stdout file=ex14_assign_compare.py -->
```python
fruits = 3
print(fruits == 3)
fruits = fruits + 1
print(fruits == 3)
print(fruits)
```

**Expected output:**

<!-- expected id=ex14 -->
```text
True
False
4
```

**Explanation.** `=` changed what `fruits` refers to; `==` only asked a question.

### Exercise 15
**Prediction:** `int`, `float` (decimal point), `str` (quotation marks), `bool` (a comparison).

**Program** — source code to type and save as `ex15_types.py`:

<!-- verify id=ex15 mode=stdout file=ex15_types.py -->
```python
print(type(7))
print(type(7.0))
print(type("7"))
print(type(7 == 7))
```

**Expected output:**

<!-- expected id=ex15 -->
```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

### Exercise 16

**Program** — source code to type and save as `ex16_modify.py`:

<!-- verify id=ex16 mode=stdout file=ex16_modify.py -->
```python
features = [0.24, 0.70]
features[0] = 0.30
print(features)
sample = {"weight_kg": 0.24, "redness": 0.70}
sample["label"] = 1
print(sample)
print(sample["label"])
```

**Expected output:**

<!-- expected id=ex16 -->
```text
[0.3, 0.7]
{'weight_kg': 0.24, 'redness': 0.7, 'label': 1}
1
```

**Explanation.** Index `0` is the **first** item. A new key adds a new entry at the end. Python drops unnecessary final zeros (`0.30` shows as `0.3`).

### Exercise 17
**Prediction:** `0.61 > 0.60` True → `quite red`; `0.60 > 0.60` False → `not that red`; `0.59 > 0.60` False → `not that red`.

**Program** — source code to type and save as `ex17_condition.py`:

<!-- verify id=ex17 mode=stdout file=ex17_condition.py -->
```python
def describe(redness):
    if redness > 0.60:
        return "quite red"
    else:
        return "not that red"

print(describe(0.61))
print(describe(0.60))
print(describe(0.59))
```

**Expected output:**

<!-- expected id=ex17 -->
```text
quite red
not that red
not that red
```

**Explanation.** Exactly at the boundary, `>` is `False`. Using `>=` instead would change the middle answer.

### Exercise 18
**Prediction:** `double_print(5)` shows `10` but stores `None`; `double_return(5)` shows nothing but stores `10`.

**Program** — source code to type and save as `ex18_print_return.py`:

<!-- verify id=ex18 mode=stdout file=ex18_print_return.py -->
```python
def double_return(x):
    return 2 * x

def double_print(x):
    print(2 * x)

a = double_return(5)
b = double_print(5)
print(a + 1)
print(b)
```

**Expected output:**

<!-- expected id=ex18 -->
```text
10
11
None
```

**Explanation.** The `10` comes from inside `double_print`. `a + 1` works because `a` holds the returned `10`. `b` is `None`; `b + 1` would stop with a `TypeError`.

### Exercise 19
Use the four broken programs and corrections of Sections 6.2–6.5.

- `broken_syntax.py` — `SyntaxError: '(' was never closed`, line 1. Repair: add the closing `)`. Corrected output: `Hello, AI`.  
- `broken_name.py` — `NameError: name 'totl' is not defined`, line 2. Repair: spell the name `total`. Corrected output: `1.4`.  
- `broken_type.py` — `TypeError: can only concatenate str (not "int") to str`, line 2. Repair: use a comma, `print("Number of fruits:", count)`. Corrected output: `Number of fruits: 5`.  
- `broken_indent.py` — `IndentationError: expected an indented block after 'if' statement on line 2`, line 3. Repair: indent `print` by 4 spaces. Corrected output: `quite red`.

**Verification.** Each corrected program runs without an error message and prints the output in the last column.

### Exercise 20
**Prediction:** list `* 3` repeats the items three times; array `* 3` multiplies each element. List `+` joins two lists; array `+` adds element by element. Run with the virtual environment active.

**Program** — source code to type and save as `ex20_list_array.py`:

<!-- verify id=ex20 mode=stdout file=ex20_list_array.py python=numpy -->
```python
import numpy as np

scores_list = [0.5, 1.0]
scores_array = np.array([0.5, 1.0])
print(scores_list * 3)
print(scores_array * 3)
print(scores_list + scores_list)
print(scores_array + scores_array)
```

**Expected output:**

<!-- expected id=ex20 -->
```text
[0.5, 1.0, 0.5, 1.0, 0.5, 1.0]
[1.5 3. ]
[0.5, 1.0, 0.5, 1.0]
[1. 2.]
```

**Explanation.** NumPy prints `3.` and `1.` for the floats `3.0` and `1.0`. NumPy’s `*` and `+` act element by element. For `+`, that is exactly how vectors are added in mathematics. But vectors also support operations that are **not** element-wise, such as the dot product, which combines two vectors into a single number (Section 9.2, Appendix E). Chapter Two develops these vector operations.

### Exercise 21

**Program** — source code to type and save as `ex21_assert.py`:

<!-- verify id=ex21 mode=error:AssertionError file=ex21_assert.py -->
```python
import math

values = [0.5, 0.5, 1.0]
mean = sum(values) / len(values)
assert math.isclose(mean, 2.0 / 3.0), "first check"
print("first check passed")
assert math.isclose(mean, 0.67), "0.67 is only a rounded value"
print("second check passed")
```

**Expected output** (the program stops at the second assertion):

<!-- expected id=ex21 -->
```text
first check passed
Traceback (most recent call last):
  File "your_project/ai_lab/ex21_assert.py", line 7, in <module>
    assert math.isclose(mean, 0.67), "0.67 is only a rounded value"
           ~~~~~~~~~~~~^^^^^^^^^^^^
AssertionError: 0.67 is only a rounded value
```

**Explanation.** `0.6666…` and `0.67` differ by about `0.0033`. The tolerance selected here is the default of `math.isclose`, which allows a difference of only about one billionth of the numbers’ size, so under this tolerance `0.67` is unacceptable and `second check passed` is never printed. A rounded value is not the exact expectation. Whether a difference of `0.0033` matters depends on the scientific question: if a quantity were only meaningful to two decimal places, a different, deliberately chosen tolerance (for example `abs_tol=0.005`) would accept `0.67`. Choose the tolerance from the precision the problem requires, before running, never afterwards to make a check pass (Section 5.7).

### Exercise 22
**Prediction by hand:** `0.6 x 0.5 = 0.30`, `0.8 x 0.2 = 0.16`, `0.30 + 0.16 + 0.10 = 0.56`.

**Program** — source code to type and save as `ex22_neuron.py`:

<!-- verify id=ex22 mode=stdout file=ex22_neuron.py -->
```python
import math

def weighted_sum(x, w, b):
    return x[0] * w[0] + x[1] * w[1] + b

x = [0.6, 0.8]
w = [0.5, 0.2]
b = 0.10
z = weighted_sum(x, w, b)
print(round(z, 2))
print(math.isclose(z, 0.56))
```

**Expected output:**

<!-- expected id=ex22 -->
```text
0.56
True
```

**Explanation.** Making the second weight positive turned the second contribution from `-0.16` into `+0.16`, so `z` rose by `0.32`, from `0.24` to `0.56`. Here **we** changed a parameter by hand. That is **not learning**: nothing in the program used training examples or a measured error to decide the change. Chapter Four shows how a learning procedure adjusts weights automatically from data. Restore `w = [0.5, -0.2]` to return to the continuity neuron (`z = 0.24`).
:::

---

