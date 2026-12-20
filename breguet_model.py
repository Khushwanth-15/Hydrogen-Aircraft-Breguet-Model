"""First-order Breguet mass and range model for a liquid-hydrogen (LH2) aircraft.
Companion script for Section 5.2 of the manuscript. Parameters are those of Table 4.
Run: python3 breguet_model.py
"""
import math

W0, OEW, PL = 75000.0, 42000.0, 16000.0      # kg
M = W0 - OEW - PL                            # fuel-system allowance, kg
ETA0, LD = 0.36, 17.0                        # overall efficiency, kerosene L/D
EK, EH, G = 43e6, 120e6, 9.81                # J/kg, J/kg, m/s^2

def r_k_prime():
    return ETA0 * LD * EK / G / 1000.0       # km

def r_h_prime(delta):
    return ETA0 * (1 - delta) * LD * EH / G / 1000.0

def range_kerosene():
    return r_k_prime() * math.log(W0 / (W0 - M))

def range_hydrogen(gi, delta=0.0):
    """Range with the fuel-system allowance M carrying hydrogen mass GI*M."""
    return r_h_prime(delta) * math.log(W0 / (W0 - gi * M))

def mass_ratio(gi, R, delta=0.0):
    """Hydrogen over kerosene fuel-system mass at equal range R (km)."""
    num = 1 - math.exp(-R / r_h_prime(delta))
    den = gi * (1 - math.exp(-R / r_k_prime()))
    return num / den

def breakeven_gi(R, delta=0.0):
    """GI at which the mass ratio equals 1 (bisection)."""
    lo, hi = 0.05, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if mass_ratio(mid, R, delta) > 1 else (lo, mid)
    return 0.5 * (lo + hi)

if __name__ == "__main__":
    print(f"Kerosene range: {range_kerosene():.0f} km")
    for d in (0.0, 0.05, 0.10):
        print(f"delta={d:.2f}  short-range limit break-even GI = {0.358/(1-d):.3f}")
        for R in (500, 3000, 6000):
            print(f"   break-even GI at R={R} km: {breakeven_gi(R, d):.3f}")
        print("   hydrogen range at GI 0.20/0.25/0.30/0.35:",
              [round(range_hydrogen(g, d)) for g in (0.20, 0.25, 0.30, 0.35)])
    for gi in (0.2, 0.3):
        print(f"GI={gi}: mass ratio at 500/3000/6000 km:",
              [round(mass_ratio(gi, R), 2) for R in (500, 3000, 6000)])
