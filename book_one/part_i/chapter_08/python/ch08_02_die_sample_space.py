# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Eight — Probability and Statistics
# Complete Python program: Listing a die sample space and an even-face event
# Requirements: standard library only.
# Run: python ch08_02_die_sample_space.py

omega = [1, 2, 3, 4, 5, 6]
even = [outcome for outcome in omega if outcome % 2 == 0]

print("sample space =", omega)
print("event even =", even)
print("P(even) =", len(even) / len(omega))
