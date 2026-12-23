#!/usr/bin/env python3
"""Chapter One — first scientific instrument program.

Every character matters educationally:
  print  -> function name (asks Python to display something)
  ( )    -> parentheses enclose what we send to print
  "..."  -> quotation marks mark a text string
  2 + 3  -> arithmetic outside quotes is calculated

Verified expected output (exact lines):
Hello, AI Science Manual
2 + 3 = 5
"""

print("Hello, AI Science Manual")
print("2 + 3 =", 2 + 3)

if __name__ == "__main__":
    assert (2 + 3) == 5
    assert (4 + 1) == 5  # different expression, same numeric result — see chapter text
    assert (4 + 2) == 6  # informative experiment: result changes
