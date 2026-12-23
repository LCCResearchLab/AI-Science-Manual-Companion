<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Install on macOS

1. Install Python 3 if it is not already installed.
2. Open Terminal and move to the companion folder.
3. Create a virtual environment and install the requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements.txt
```

4. Confirm the scientific packages:

```bash
python -c "import numpy, matplotlib, torch; print(numpy.__version__, matplotlib.__version__, torch.__version__)"
```

5. Run the first experiment from Chapter 0A:

```bash
cd book_one/part_i/chapter_0A/python
python ch0_rules_vs_learning.py
```

Expected result: rules 95.00%, network test 60.00%, network train 100.00%.
A newly written results file stays in the program folder or in `outputs/`. It does not replace the recorded dataset.


## Verification status

This companion was executed on macOS. Windows and Linux instructions are included for beginners and have not yet been verified on those platforms.
