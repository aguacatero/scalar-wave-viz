"""Pure-Python competing-mechanism (H2) and reference propulsion comparators for Slice V2-B.

Implements frozen V2 Design Specification R4 (docs/V2_FORCE_STORY_SPEC.md, blob
7d4b66be574b937f3750d135f351d3b1e6e3f142), Sections 2.5, 4, 7.2.2, and 7.3:
- evaluate_h2_ion_wind_atmospheric(current_a, gap_m, mobility_m2_per_vs, pressure_regime)
- evaluate_h2_lorentz_lead_bound(current_a, length_m, b_field_t)
- evaluate_ref_photon_recoil(power_w)
- evaluate_ref_ion_exhaust(beam_current_a, accel_voltage_v, ion_mass_kg)

Scientific & validation invariants:
- Strict non-coercing validation (rejects bool, None, str, NaN, +/-Inf, out-of-range inputs).
- Never coerces invalid or out-of-validity-regime outputs to numeric 0.0 (always value: None).
- Never extrapolates atmospheric collisional ion drift (F = I*d/mu) into rarefied/high vacuum.
- Preserves exact 0.0 N results for legitimate zero-current / zero-power boundary inputs.
- Strictly segregated from frozen P0/P1 kernels and unaccepted Track B P2 work.
- WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED.
"""

from __future__ import annotations

import math
from typing import Any

SPEED_OF_LIGHT_M_PER_S: float = 299792458.0
ELEMENTARY_CHARGE_C: float = 1.602176634e-19
XENON_ION_MASS_KG: float = 2.1801714e-25

ALLOWED_PRESSURE_REGIMES: tuple[str, str] = (
    "atmospheric_1atm_collisional",
    "rarefied_or_high_vacuum",
)

H2_ION_BOUNDS = {
    "current_a": (0.0, 5.0e-4),
    "gap_m": (5.0e-3, 1.0e-1),
    "mobility_m2_per_vs": (1.2e-4, 2.5e-4),
}

H2_LORENTZ_BOUNDS = {
    "current_a": (0.0, 1.0e-1),
    "length_m": (5.0e-2, 1.0),
    "b_field_t": (2.5e-5, 6.5e-5),
}

REF_PHOTON_BOUNDS = {
    "power_w": (0.0, 1.0e3),
}

REF_ION_EXHAUST_BOUNDS = {
    "beam_current_a": (0.0, 1.0e-1),
    "accel_voltage_v": (1.0e2, 5.0e3),
    "ion_mass_kg": (1.67e-27, 4.0e-25),
}


def _invalid_input(reason_code: str, note: str, epistemic_class: str, charter_categories: list[str]) -> dict[str, Any]:
    return {
        "status": "INVALID_COMPARATOR_INPUT",
        "value": None,
        "reason_code": reason_code,
        "note": note,
        "epistemic_class": epistemic_class,
        "charter_categories": list(charter_categories),
    }


def _parse_strict_finite_float(val: Any, name: str) -> tuple[float | None, str | None]:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        return None, f"Parameter '{name}' must be a strict finite number (booleans, strings, and null rejected)."
    try:
        fval = float(val)
    except OverflowError:
        return None, f"Parameter '{name}' exceeds IEEE-754 float64 range (oversized integer rejected)."
    if not math.isfinite(fval):
        return None, f"Parameter '{name}' must be finite (NaN and +/-Infinity rejected)."
    return (0.0 if fval == 0.0 else fval), None


def _check_closed_range(fval: float, bounds: tuple[float, float], name: str) -> str | None:
    lo, hi = bounds
    if fval < lo or fval > hi:
        return f"Parameter '{name}' ({fval:.6g}) out of closed SI range [{lo:.6g}, {hi:.6g}]."
    return None


def evaluate_h2_ion_wind_atmospheric(
    current_a: Any,
    gap_m: Any,
    mobility_m2_per_vs: Any,
    pressure_regime: Any,
) -> dict[str, Any]:
    """Conditional 1D atmospheric collisional ion-drift upper-scale comparator: F_ion = I * d / mu (N).

    Priority contract (V2 Spec Section 7.2.2):
    1. Reject non-whitelisted pressure_regime -> INVALID_COMPARATOR_INPUT / UNSUPPORTED_PRESSURE_REGIME.
    2. Reject non-finite / wrong-type numeric inputs -> INVALID_COMPARATOR_INPUT / NON_FINITE_OR_TYPE_ERROR.
    3. Reject out-of-range numeric inputs -> INVALID_COMPARATOR_INPUT / OUT_OF_RANGE.
       (Note: invalid numeric inputs under rarefied_or_high_vacuum fail with INVALID_COMPARATOR_INPUT first.)
    4. For rarefied_or_high_vacuum with valid numerics -> OUT_OF_MODEL_VALIDITY_REGIME (value: None).
    5. For atmospheric_1atm_collisional with valid numerics -> CONDITIONAL_ESTIMATE (unit: 'N').
    """
    ep = "CONDITIONAL_CONFOUNDER_MODEL"
    charter = ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"]

    if not isinstance(pressure_regime, str) or pressure_regime not in ALLOWED_PRESSURE_REGIMES:
        return _invalid_input(
            "UNSUPPORTED_PRESSURE_REGIME",
            "pressure_regime must be strictly 'atmospheric_1atm_collisional' or 'rarefied_or_high_vacuum'.",
            ep,
            charter,
        )

    parsed: dict[str, float] = {}
    for pname, raw in (
        ("current_a", current_a),
        ("gap_m", gap_m),
        ("mobility_m2_per_vs", mobility_m2_per_vs),
    ):
        fval, err = _parse_strict_finite_float(raw, pname)
        if err is not None:
            return _invalid_input("NON_FINITE_OR_TYPE_ERROR", err, ep, charter)
        assert fval is not None
        parsed[pname] = fval

    for pname in ("current_a", "gap_m", "mobility_m2_per_vs"):
        rerr = _check_closed_range(parsed[pname], H2_ION_BOUNDS[pname], pname)
        if rerr is not None:
            return _invalid_input("OUT_OF_RANGE", rerr, ep, charter)

    if pressure_regime == "rarefied_or_high_vacuum":
        return {
            "status": "OUT_OF_MODEL_VALIDITY_REGIME",
            "value": None,
            "reason_code": "COLLISIONAL_DRIFT_INVALID_IN_VACUUM",
            "note": (
                "1D collisional drift formula F_ion = I*d/mu is invalid in rarefied or high-vacuum regimes "
                "(gas density drops ~7.88 orders of magnitude from 760 Torr to 10^-5 Torr, Tajmar & Schreiber 2020); "
                "never extrapolate via mu ~ 1/P."
            ),
            "epistemic_class": ep,
            "charter_categories": list(charter),
        }

    cur = parsed["current_a"]
    gap = parsed["gap_m"]
    mob = parsed["mobility_m2_per_vs"]
    force_n = 0.0 if cur == 0.0 else (cur * gap) / mob

    return {
        "status": "CONDITIONAL_ESTIMATE",
        "value_n": force_n,
        "unit": "N",
        "validity_regime": "atmospheric_1atm_collisional",
        "assumptions": [
            "Steady, unipolar, space-charge-limited collisional ion drift at ~1 atm (760 Torr, Kn = lambda/d << 1).",
            "Ion drift velocity dominates bulk airflow and neutral collisions transfer 100% of ion momentum to gas.",
            "Order-of-magnitude upper-scale atmospheric confounder bound; NEVER extrapolated into vacuum.",
        ],
        "what_if_parameters": ["current_a", "gap_m", "mobility_m2_per_vs"],
        "epistemic_class": ep,
        "charter_categories": list(charter),
    }


def evaluate_h2_lorentz_lead_bound(
    current_a: Any,
    length_m: Any,
    b_field_t: Any,
) -> dict[str, Any]:
    """Conditional straight-wire geomagnetic Lorentz upper-bound comparator: F_max = I * L * B (N)."""
    ep = "CONDITIONAL_CONFOUNDER_MODEL"
    charter = ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"]

    parsed: dict[str, float] = {}
    for pname, raw in (
        ("current_a", current_a),
        ("length_m", length_m),
        ("b_field_t", b_field_t),
    ):
        fval, err = _parse_strict_finite_float(raw, pname)
        if err is not None:
            return _invalid_input("NON_FINITE_OR_TYPE_ERROR", err, ep, charter)
        assert fval is not None
        parsed[pname] = fval

    for pname in ("current_a", "length_m", "b_field_t"):
        rerr = _check_closed_range(parsed[pname], H2_LORENTZ_BOUNDS[pname], pname)
        if rerr is not None:
            return _invalid_input("OUT_OF_RANGE", rerr, ep, charter)

    cur = parsed["current_a"]
    force_n = 0.0 if cur == 0.0 else cur * parsed["length_m"] * parsed["b_field_t"]

    return {
        "status": "CONDITIONAL_ESTIMATE",
        "value_n": force_n,
        "unit": "N",
        "validity_regime": "unshielded_straight_lead_perpendicular_b",
        "assumptions": [
            "Single unshielded straight current segment perpendicular to uniform ambient magnetic field B_ambient.",
            "Ignores twisted-pair/coaxial cancellation, AC EMI, electrostatic wire sag, and mechanical feedthrough creep.",
            "Order-of-magnitude upper bound on geomagnetic lead artifacts only.",
        ],
        "what_if_parameters": ["current_a", "length_m", "b_field_t"],
        "epistemic_class": ep,
        "charter_categories": list(charter),
    }


def evaluate_ref_photon_recoil(power_w: Any) -> dict[str, Any]:
    """Established textbook collimated electromagnetic radiation pressure comparator: F = P / c (N)."""
    ep = "ESTABLISHED_MODEL"
    charter = ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"]

    fval, err = _parse_strict_finite_float(power_w, "power_w")
    if err is not None:
        return _invalid_input("NON_FINITE_OR_TYPE_ERROR", err, ep, charter)
    assert fval is not None

    rerr = _check_closed_range(fval, REF_PHOTON_BOUNDS["power_w"], "power_w")
    if rerr is not None:
        return _invalid_input("OUT_OF_RANGE", rerr, ep, charter)

    force_n = 0.0 if fval == 0.0 else fval / SPEED_OF_LIGHT_M_PER_S

    return {
        "status": "CONDITIONAL_ESTIMATE",
        "value_n": force_n,
        "unit": "N",
        "validity_regime": "collimated_vacuum_em_beam",
        "assumptions": [
            "Unidirectional collimated electromagnetic beam in vacuum (exact SI c = 299,792,458 m/s).",
            "Demonstrates Maxwell EM momentum flux (~3.336 nN/W), requiring radiated energy carrying p = E/c.",
        ],
        "what_if_parameters": ["power_w"],
        "epistemic_class": ep,
        "charter_categories": list(charter),
    }


def evaluate_ref_ion_exhaust(
    beam_current_a: Any,
    accel_voltage_v: Any,
    ion_mass_kg: Any,
) -> dict[str, Any]:
    """Established textbook ideal propellant-expelling ion thruster comparator: F = I * sqrt(2*m*V/q) (N)."""
    ep = "ESTABLISHED_MODEL"
    charter = ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"]

    parsed: dict[str, float] = {}
    for pname, raw in (
        ("beam_current_a", beam_current_a),
        ("accel_voltage_v", accel_voltage_v),
        ("ion_mass_kg", ion_mass_kg),
    ):
        fval, err = _parse_strict_finite_float(raw, pname)
        if err is not None:
            return _invalid_input("NON_FINITE_OR_TYPE_ERROR", err, ep, charter)
        assert fval is not None
        parsed[pname] = fval

    for pname in ("beam_current_a", "accel_voltage_v", "ion_mass_kg"):
        rerr = _check_closed_range(parsed[pname], REF_ION_EXHAUST_BOUNDS[pname], pname)
        if rerr is not None:
            return _invalid_input("OUT_OF_RANGE", rerr, ep, charter)

    ib = parsed["beam_current_a"]
    force_n = (
        0.0
        if ib == 0.0
        else ib * math.sqrt((2.0 * parsed["ion_mass_kg"] * parsed["accel_voltage_v"]) / ELEMENTARY_CHARGE_C)
    )

    return {
        "status": "CONDITIONAL_ESTIMATE",
        "value_n": force_n,
        "unit": "N",
        "validity_regime": "monoenergetic_collimated_singly_ionized_exhaust",
        "assumptions": [
            "Monoenergetic, collimated, singly ionized (q_i = e = 1.602176634e-19 C) propellant exhaust beam.",
            "Ignores beam divergence and doubly charged ion fractions.",
            "Achieves thrust strictly by expelling physical propellant mass (Delta p_craft = -Delta p_exhaust).",
        ],
        "what_if_parameters": ["beam_current_a", "accel_voltage_v", "ion_mass_kg"],
        "epistemic_class": ep,
        "charter_categories": list(charter),
    }
