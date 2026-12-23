"""
Relay Setting Calculator (Overcurrent IDMT)
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Calculates relay pickup current, plug setting multiplier (PSM),
and operating time for IEC inverse-time overcurrent curves.

IEC 60255 curve formulas, t = TMS x k / (PSM^alpha - 1):
    Standard inverse : k = 0.14,  alpha = 0.02
    Very inverse     : k = 13.5,  alpha = 1.0
    Extremely inverse: k = 80.0,  alpha = 2.0

Note: For learning and preliminary checks only. Actual relay
settings must come from an approved protection coordination study.
"""

CURVES = {
    "standard inverse": (0.14, 0.02),
    "very inverse": (13.5, 1.0),
    "extremely inverse": (80.0, 2.0),
}


def pickup_current(full_load_current, pickup_factor=1.25):
    """Relay pickup (primary amps), typically 125% of full load."""
    return full_load_current * pickup_factor


def plug_setting_multiplier(fault_current, pickup):
    """PSM = fault current / pickup current."""
    return fault_current / pickup


def operating_time(psm, tms, curve="standard inverse"):
    """IDMT operating time in seconds for the given PSM and TMS."""
    if psm <= 1:
        return float("inf")  # relay will not operate
    k, alpha = CURVES[curve]
    return tms * k / (psm ** alpha - 1)


def main():
    print("=== Relay Setting Calculator (IDMT) ===")
    flc = float(input("Full-load current (A): "))
    ct_primary = float(input("CT primary rating (A) [400]: ") or 400)
    fault = float(input("Fault current (A): "))
    tms = float(input("Time multiplier setting TMS [0.1]: ") or 0.1)

    pickup = pickup_current(flc)
    psm = plug_setting_multiplier(fault, pickup)

    print(f"\nRelay pickup current: {pickup:.1f} A "
          f"({pickup / ct_primary * 100:.0f}% of CT primary)")
    print(f"Plug setting multiplier (PSM): {psm:.2f}")
    for curve in CURVES:
        t = operating_time(psm, tms, curve)
        print(f"  {curve:20s} operating time: {t:.2f} s")


if __name__ == "__main__":
    main()
