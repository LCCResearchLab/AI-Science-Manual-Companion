#!/usr/bin/env python3
"""Chapter One — simple function before mean().

Defining add does not run it. Calling add(4, 2) executes the body.
return sends a value back; print displays a value.
"""

def add(a, b):
    result = a + b
    return result


answer = add(4, 2)
print(answer)

if __name__ == "__main__":
    assert answer == 6
    assert add(10, 1) == 11
