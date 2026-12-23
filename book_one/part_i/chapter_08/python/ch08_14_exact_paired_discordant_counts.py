from math import comb

b, c = 17, 19
m = b + c
lower_tail = sum(
    comb(m, k) * 0.5**m
    for k in range(min(b, c) + 1)
)
p_exact = min(1.0, 2 * lower_tail)
print(f"Exact McNemar p-value = {p_exact:.7f}")
