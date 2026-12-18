"""Core computations for ARA 1634 (standard library only)."""
def compute(d):
    hardness_mohs = float(d.get("hardness_mohs", 6.5))
    density_g_cm3 = float(d.get("density_g_cm3", 2.7))
    grain_mm = float(d.get("grain_mm", 1.2))
    silica_pct = float(d.get("silica_pct", 72))
    if not (1 <= hardness_mohs <= 10) or not (1 <= density_g_cm3 <= 8) or not (0.01 <= grain_mm <= 50) or not (35 <= silica_pct <= 80):
        raise ValueError("input out of range")
    felsic_score = (silica_pct * 0.9 + hardness_mohs * 3.0)
    mafic_index_pct = (100.0 - silica_pct)
    scratch_resistance = (hardness_mohs * hardness_mohs)
    density_excess = (density_g_cm3 - 2.65)
    grain_class_score = (grain_mm * 10.0 / (grain_mm + 1.0))
    return {"felsic_score": round(felsic_score, 4), "mafic_index_pct": round(mafic_index_pct, 4), "scratch_resistance": round(scratch_resistance, 4), "density_excess": round(density_excess, 4), "grain_class_score": round(grain_class_score, 4)}

DEMO_INPUT = {"hardness_mohs": 6.5, "density_g_cm3": 2.7, "grain_mm": 1.2, "silica_pct": 72}
def demo():
    return {"input": DEMO_INPUT, "result": compute(DEMO_INPUT)}
