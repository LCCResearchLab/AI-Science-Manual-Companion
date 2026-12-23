<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Install on Linux

These instructions are prepared for beginners. They have not yet been verified on a Linux computer.

1. Install Python 3 and the virtual-environment package if needed.
2. Open a terminal and move to the companion folder.
3. Create a virtual environment and install the requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements.txt
```

4. Run the first experiment:

```bash
cd book_one/part_i/chapter_0A/python
python ch0_rules_vs_learning.py
```

Expected result: rules 95.00%, network test 60.00%, network train 100.00%.


## Verification status

This companion was executed on macOS. Windows and Linux instructions are included for beginners and have not yet been verified on those platforms.
