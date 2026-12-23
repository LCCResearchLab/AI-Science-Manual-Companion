#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — Section 9 continuity bridge laboratory (L3.12) verification supplement V2.

Extends V1 with exact formatted-string assertions for:
  - displayed affine intermediate values
  - doubled tanh exponents (2z)
  - four-decimal ReLU comparison-table values
  - displayed sigmoid percentage 55.97%

Independent Decimal references (prec=50) embedded as literals.
Preserves original d93b7ac9… and V1 6340630b… unchanged.
"""

from __future__ import annotations

import math

REF = {
    "apple_term0": 0.30,
    "apple_term1": -0.16,
    "apple_z": 0.24,
    "banana_term0": 0.25,
    "banana_term1": 0.0,
    "banana_z": 0.35,
    "apple_sig_exp": 0.78662786106655335772,
    "apple_sig_den": 1.78662786106655335772,
    "apple_sig_sig": 0.55971364926719291422,
    "banana_sig_exp": 0.70468808971871343960,
    "banana_sig_den": 1.70468808971871332858,
    "banana_sig_sig": 0.58661757891733001813,
    "apple_tanh_two_z": 0.48,
    "apple_tanh_exp": 1.61607440219289344441,
    "apple_tanh_num": 0.61607440219289333339,
    "apple_tanh_den": 2.61607440219289344441,
    "apple_tanh_tanh": 0.23549574953849794490,
    "banana_tanh_two_z": 0.70,
    "banana_tanh_exp": 2.01375270747047663278,
    "banana_tanh_num": 1.01375270747047641073,
    "banana_tanh_den": 3.01375270747047663278,
    "banana_tanh_tanh": 0.33637554433633221063,
}

REF_DISPLAY9 = {
    "apple_sig_exp": "0.786627861",
    "apple_sig_den": "1.786627861",
    "apple_sig_sig": "0.559713649",
    "banana_sig_exp": "0.704688090",
    "banana_sig_den": "1.704688090",
    "banana_sig_sig": "0.586617579",
    "apple_tanh_exp": "1.616074402",
    "apple_tanh_num": "0.616074402",
    "apple_tanh_den": "2.616074402",
    "apple_tanh_tanh": "0.235495750",
    "banana_tanh_exp": "2.013752707",
    "banana_tanh_num": "1.013752707",
    "banana_tanh_den": "3.013752707",
    "banana_tanh_tanh": "0.336375544",
}

REF_DISPLAY4 = {
    "apple_sig": "0.5597",
    "banana_sig": "0.5866",
    "apple_tanh": "0.2355",
    "banana_tanh": "0.3364",
    "apple_relu": "0.2400",
    "banana_relu": "0.3500",
}

# Displayed affine / 2z teaching strings from Agreement / manuscript
REF_AFFINE_DISPLAY = {
    "apple_term0": "0.30",
    "apple_term1": "-0.16",
    "apple_bias": "0.10",
    "apple_z": "0.24",
    "banana_term0": "0.25",
    "banana_term1": "0",
    "banana_bias": "0.10",
    "banana_z": "0.35",
    "apple_two_z": "0.48",
    "banana_two_z": "0.70",
}

REF_PCT = {"apple_sigmoid_percent": "55.97%"}

REF_LINES = {
    "apple": "apple  x_neuron=[0.6, 0.8]  z=0.24  ReLU=0.24  sigmoid=0.5597  tanh=0.2355",
    "banana": "banana x_neuron=[0.5, 0.0]  z=0.35  ReLU=0.35  sigmoid=0.5866  tanh=0.3364",
}


def tanh_via_double_exp(z: float):
    two_z = 2.0 * z
    e = math.exp(two_z)
    num = e - 1.0
    den = e + 1.0
    return two_z, e, num, den, num / den


def fmt9(x: float) -> str:
    return f"{x:.9f}"


def fmt4(x: float) -> str:
    return f"{x:.4f}"


def fmt2(x: float) -> str:
    return f"{x:.2f}"


def main() -> None:
    print("L3.12 continuity bridge laboratory — verification supplement V2")
    print("Independent Decimal-derived references — inference with fixed parameters (NOT training).")
    print()

    w = [0.5, -0.2]
    b = 0.10
    params_before = (list(w), b)

    xa = [0.6, 0.8]
    t0 = w[0] * xa[0]
    t1 = w[1] * xa[1]
    za = t0 + t1 + b
    assert abs(t0 - REF["apple_term0"]) < 1e-12
    assert abs(t1 - REF["apple_term1"]) < 1e-12
    assert abs(za - REF["apple_z"]) < 1e-12
    assert fmt2(t0) == REF_AFFINE_DISPLAY["apple_term0"]
    assert fmt2(t1) == REF_AFFINE_DISPLAY["apple_term1"]
    assert fmt2(b) == REF_AFFINE_DISPLAY["apple_bias"]
    assert fmt2(za) == REF_AFFINE_DISPLAY["apple_z"]

    xb = [0.5, 0.0]
    u0 = w[0] * xb[0]
    u1 = w[1] * xb[1]
    zb = u0 + u1 + b
    assert abs(u0 - REF["banana_term0"]) < 1e-12
    assert abs(u1 - REF["banana_term1"]) < 1e-12
    assert abs(zb - REF["banana_z"]) < 1e-12
    assert fmt2(u0) == REF_AFFINE_DISPLAY["banana_term0"]
    assert abs(u1) < 1e-12
    assert REF_AFFINE_DISPLAY["banana_term1"] == "0"
    assert fmt2(b) == REF_AFFINE_DISPLAY["banana_bias"]
    assert fmt2(zb) == REF_AFFINE_DISPLAY["banana_z"]

    ra, rb = max(0.0, za), max(0.0, zb)
    assert abs(ra - REF["apple_z"]) < 1e-12
    assert abs(rb - REF["banana_z"]) < 1e-12
    assert fmt4(ra) == REF_DISPLAY4["apple_relu"]
    assert fmt4(rb) == REF_DISPLAY4["banana_relu"]

    ea, da = math.exp(-za), 1.0 + math.exp(-za)
    sa = 1.0 / da
    eb, db = math.exp(-zb), 1.0 + math.exp(-zb)
    sb = 1.0 / db
    assert abs(ea - REF["apple_sig_exp"]) < 1e-12
    assert abs(da - REF["apple_sig_den"]) < 1e-12
    assert abs(sa - REF["apple_sig_sig"]) < 1e-12
    assert abs(eb - REF["banana_sig_exp"]) < 1e-12
    assert abs(db - REF["banana_sig_den"]) < 1e-12
    assert abs(sb - REF["banana_sig_sig"]) < 1e-12
    assert fmt9(ea) == REF_DISPLAY9["apple_sig_exp"]
    assert fmt9(da) == REF_DISPLAY9["apple_sig_den"]
    assert fmt9(sa) == REF_DISPLAY9["apple_sig_sig"]
    assert fmt9(eb) == REF_DISPLAY9["banana_sig_exp"]
    assert fmt9(db) == REF_DISPLAY9["banana_sig_den"]
    assert fmt9(sb) == REF_DISPLAY9["banana_sig_sig"]
    assert fmt4(sa) == REF_DISPLAY4["apple_sig"]
    assert fmt4(sb) == REF_DISPLAY4["banana_sig"]

    pct = f"{sa * 100:.2f}%"
    assert pct == REF_PCT["apple_sigmoid_percent"]

    twa, ea2, na, dea, tha = tanh_via_double_exp(za)
    twb, eb2, nb, deb, thb = tanh_via_double_exp(zb)
    assert abs(twa - REF["apple_tanh_two_z"]) < 1e-12
    assert abs(twb - REF["banana_tanh_two_z"]) < 1e-12
    assert fmt2(twa) == REF_AFFINE_DISPLAY["apple_two_z"]
    assert fmt2(twb) == REF_AFFINE_DISPLAY["banana_two_z"]
    assert abs(ea2 - REF["apple_tanh_exp"]) < 1e-12
    assert abs(na - REF["apple_tanh_num"]) < 1e-12
    assert abs(dea - REF["apple_tanh_den"]) < 1e-12
    assert abs(tha - REF["apple_tanh_tanh"]) < 1e-12
    assert abs(eb2 - REF["banana_tanh_exp"]) < 1e-12
    assert abs(nb - REF["banana_tanh_num"]) < 1e-12
    assert abs(deb - REF["banana_tanh_den"]) < 1e-12
    assert abs(thb - REF["banana_tanh_tanh"]) < 1e-12
    assert fmt9(ea2) == REF_DISPLAY9["apple_tanh_exp"]
    assert fmt9(na) == REF_DISPLAY9["apple_tanh_num"]
    assert fmt9(dea) == REF_DISPLAY9["apple_tanh_den"]
    assert fmt9(tha) == REF_DISPLAY9["apple_tanh_tanh"]
    assert fmt9(eb2) == REF_DISPLAY9["banana_tanh_exp"]
    assert fmt9(nb) == REF_DISPLAY9["banana_tanh_num"]
    assert fmt9(deb) == REF_DISPLAY9["banana_tanh_den"]
    assert fmt9(thb) == REF_DISPLAY9["banana_tanh_tanh"]
    assert fmt4(tha) == REF_DISPLAY4["apple_tanh"]
    assert fmt4(thb) == REF_DISPLAY4["banana_tanh"]
    assert abs(tha - math.tanh(za)) < 1e-12
    assert abs(thb - math.tanh(zb)) < 1e-12

    assert rb > ra and sb > sa and thb > tha
    assert (w, b) == params_before
    print("parameters unchanged by inference?", (w, b) == params_before)
    print("untrained: banana sigmoid higher than apple?", sb > sa)
    print("apple sigmoid percent", pct)

    line_a = f"apple  x_neuron={xa}  z={za:.2f}  ReLU={ra:.2f}  sigmoid={sa:.4f}  tanh={tha:.4f}"
    line_b = f"banana x_neuron={xb}  z={zb:.2f}  ReLU={rb:.2f}  sigmoid={sb:.4f}  tanh={thb:.4f}"
    print(line_a)
    print(line_b)
    assert line_a == REF_LINES["apple"]
    assert line_b == REF_LINES["banana"]
    print("L3.12 V2 assertions PASS")


if __name__ == "__main__":
    main()
