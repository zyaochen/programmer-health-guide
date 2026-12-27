#!/usr/bin/env python3
"""Command-line health arithmetic calculator for Programmer's Health Guide (HLT-01..16).

Pure Python standard library implementation unifying the 12 core physiological,
ergonomic, screening, and clinical biomarker formula families across the book:

  bmr        Mifflin-St Jeor / Roza-Shizgal / Katch-McArdle BMR, TDEE, Hall dynamic weight loss
  gl         Glycemic Load (GL), macronutrient gram allocation, TEF, WHO free-sugar caps
  budget     Weekly calorie budget mean reversion & overnight glycogen/sodium scale-jump split
  metabolic  MASLD 5%/7%/10% milestones, Na <-> NaCl salt, SI <-> mg/dL biomarker conversions
  sleep      Sleep Efficiency (SE), CBT-I TIB titration, Social Jetlag, cross-timezone jet lag
  caffeine   First-order elimination C(t) = C0 * 2^(-t/t_half) multi-dose sum & bedtime cutoff
  hr         Tanaka HRmax, Karvonen %HRR Zone 1-5, ACSM zones, Compendium METs kcal/duration
  ergo       Hansraj cervical flexion load & stature-based workstation geometry (160-190 cm)
  noise      NIOSH 3-dB exchange rate T(L), WHO-ITU H.870 weekly allowance & noise dose (%)
  hrv        Personal RMSSD baseline, SWC (+/-0.5 SD), yellow/red overload z-score triage
  screen     PHQ-9 & GAD-7 scoring with mandatory Item-9 P0 crisis hard override (12356)
  checkup    CKD-EPI 2021 race-free eGFRcr / eGFRcr-cys, non-HDL-C, Remnant-C, TG/HDL, FIB-4

Disclaimer: Evidence-based health literacy and self-management reference only; does not
substitute for clinical diagnosis or individualized medical care by licensed physicians.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from typing import Any

# Physical & clinical constants (strictly aligned with MAINLINE.md and calc/01..16.py)
KCAL_TO_KJ = 4.184
KCAL_PER_KG_ADIPOSE = 7700.0
HALL_SLOPE_KCAL_PER_KG = (
    100.0 / KCAL_TO_KJ
)  # ~23.9006 kcal/d per kg steady-state change

KCAL_PER_G_PROTEIN = 4.0
KCAL_PER_G_CARB = 4.0
KCAL_PER_G_FAT = 9.0
ETHANOL_KCAL_PER_G = 7.0
ETHANOL_DENSITY_G_PER_ML = 0.789

GLUCOSE_MMOL_TO_MGDL = 18.02
CHOL_MMOL_TO_MGDL = 38.67
TG_MMOL_TO_MGDL = 88.57
CR_MGDL_TO_UMOL = 88.4
UA_MGDL_TO_UMOL = 59.48

NACL_MW = 58.443
NA_MW = 22.990
NA_TO_SALT_EXACT = NACL_MW / NA_MW  # ~2.5421 g NaCl per g Na
NA_TO_SALT_WHO = 2.5  # WHO practical factor: 2000 mg Na = 5 g salt
ECF_NA_MMOL_PER_L = 140.0

LB_TO_KG = 0.45359237

# Westerterp (2004, PMC524030) diet-induced thermogenesis bounds (low, mid, high)
TEF_RATES: dict[str, tuple[float, float, float]] = {
    "protein": (0.20, 0.25, 0.30),
    "carb": (0.05, 0.075, 0.10),
    "fat": (0.00, 0.015, 0.03),
}

# Hansraj (2014, Surg Technol Int) cervical spine loads (lb) by flexion angle (deg)
HANSRAJ_LOADS_LB: dict[int, float] = {
    0: 11.0,
    15: 27.0,
    30: 40.0,
    45: 49.0,
    60: 60.0,
}

# 2024 Adult Compendium of Physical Activities (Herrmann et al., 2024)
COMPENDIUM_ACTIVITIES: list[tuple[str, str, float, str]] = [
    ("休闲共享单车通勤 (<16 km/h)", "01010", 4.0, "中等"),
    ("通勤/午间快走 (5.6-6.3 km/h)", "17200", 4.8, "中等"),
    ("居家全身体感拳击/健身 (中高强)", "22280", 5.0, "中等"),
    ("社交双打/单打羽毛球", "15030", 5.5, "中等"),
    ("慢速自由泳往返 (休闲配速)", "18240", 5.8, "中等"),
    ("中等通勤/公路车骑行 (16-19 km/h)", "01020", 6.8, "剧烈"),
    ("公园/跑步机自选配速慢跑", "12020", 7.5, "剧烈"),
    ("慢速节律跳绳 (<100 次/分)", "15552", 8.3, "剧烈"),
]


def rint(val: float) -> int:
    """Half-up integer rounding to match standard human arithmetic."""
    return math.floor(val + 0.5)


def r1(val: float) -> float:
    """Half-up 1-decimal rounding matching calc/02.py."""
    return math.floor(val * 10.0 + 0.5) / 10.0


def parse_clock(hhmm: str) -> float:
    """Parse HH:MM (00:00..23:59) into fractional hours."""
    parts = hhmm.strip().split(":")
    if len(parts) != 2:
        raise ValueError(f"invalid clock time {hhmm!r}, expected HH:MM")
    hour, minute = int(parts[0]), int(parts[1])
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(f"clock time out of range: {hhmm!r}")
    return hour + minute / 60.0


def fmt_clock(hour_float: float) -> str:
    """Format fractional 24-hour clock (modulo 24) as HH:MM."""
    mins = math.floor((hour_float % 24.0) * 60.0 + 0.5) % (24 * 60)
    return f"{mins // 60:02d}:{mins % 60:02d}"


def format_duration_hours(hours: float) -> str:
    """Format duration in hours into readable h / min / s string."""
    total_sec = hours * 3600.0
    if hours >= 1.0:
        h = int(hours)
        m = rint((hours - h) * 60.0)
        if m == 60:
            h += 1
            m = 0
        return f"{h} h {m:02d} min" if m > 0 else f"{h} h"
    if total_sec >= 60.0:
        m = int(total_sec // 60)
        s = rint(total_sec - m * 60)
        if s == 60:
            m += 1
            s = 0
        return f"{m} min {s:02d} s" if s > 0 else f"{m} min"
    return f"{total_sec:.1f} s"


# ---------------------------------------------------------------------------
# 1. BMR / TDEE / Hall dynamic weight-loss model (HLT-01)
# ---------------------------------------------------------------------------
def bmr_mifflin_st_jeor(
    weight_kg: float, height_cm: float, age_y: int, sex: str
) -> float:
    """Mifflin-St Jeor (1990) REE equation (kcal/d)."""
    base = 10.0 * weight_kg + 6.25 * height_cm - 5.0 * age_y
    return base + (5.0 if sex == "male" else -161.0)


def bmr_roza_shizgal(weight_kg: float, height_cm: float, age_y: int, sex: str) -> float:
    """Roza & Shizgal (1984) revised Harris-Benedict REE equation (kcal/d)."""
    if sex == "male":
        return 88.362 + 13.397 * weight_kg + 4.799 * height_cm - 5.677 * age_y
    return 447.593 + 9.247 * weight_kg + 3.098 * height_cm - 4.330 * age_y


def bmr_katch_mcardle(ffm_kg: float) -> float:
    """Katch-McArdle / Cunningham (1991) FFM REE equation (kcal/d)."""
    return 370.0 + 21.6 * ffm_kg


def calc_bmr_profile(
    weight_kg: float,
    height_cm: float,
    age_y: int,
    sex: str,
    pal: float = 1.2,
    body_fat_pct: float | None = None,
    waist_cm: float | None = None,
    deficit_kcal: float = 400.0,
    weeks: int = 12,
) -> dict[str, Any]:
    """Compute BMR (2-3 formulas), BMI/WHtR, TDEE, safe fat-loss window, and Hall curve."""
    if weight_kg <= 0 or height_cm <= 0 or age_y <= 0 or pal <= 0:
        raise ValueError("weight, height, age, and pal must be positive")
    h_m = height_cm / 100.0
    bmi = weight_kg / (h_m * h_m)
    if bmi < 18.5:
        bmi_cn = "偏瘦 (<18.5)"
    elif bmi < 24.0:
        bmi_cn = "正常 (18.5-23.9)"
    elif bmi < 28.0:
        bmi_cn = "超重 (24.0-27.9)"
    else:
        bmi_cn = "肥胖 (>=28.0)"

    if bmi < 18.5:
        bmi_who = "偏瘦 (<18.5)"
    elif bmi < 25.0:
        bmi_who = "正常 (18.5-24.9)"
    elif bmi < 30.0:
        bmi_who = "超重 (25.0-29.9)"
    else:
        bmi_who = "肥胖 (>=30.0)"

    msj = bmr_mifflin_st_jeor(weight_kg, height_cm, age_y, sex)
    rs = bmr_roza_shizgal(weight_kg, height_cm, age_y, sex)
    ffm_kg: float | None = None
    km: float | None = None
    if body_fat_pct is not None:
        if not (0.0 < body_fat_pct < 70.0):
            raise ValueError("body_fat_pct must be between 0 and 70")
        ffm_kg = weight_kg * (1.0 - body_fat_pct / 100.0)
        km = bmr_katch_mcardle(ffm_kg)

    tdee = msj * pal
    tdee_145 = msj * 1.45
    safe_hi = tdee - 300.0
    safe_lo = max(msj, tdee - 500.0)
    window_note = (
        "安全窗口落在 BMR 与 TDEE 之间"
        if safe_hi >= msj
        else "当前 PAL 下 TDEE-300 低于 BMR，优先通过步行/运动把 PAL 提到 1.40-1.45 再制造缺口"
    )

    days = weeks * 7
    static_kg = (deficit_kcal * days) / KCAL_PER_KG_ADIPOSE
    steady_state_kg = deficit_kcal / HALL_SLOPE_KCAL_PER_KG
    frac = 1.0 - math.pow(2.0, -days / 365.0)
    dynamic_kg = steady_state_kg * frac
    dynamic_1y_kg = steady_state_kg * 0.5

    whtr = (waist_cm / height_cm) if waist_cm is not None else None
    return {
        "sex": sex,
        "age_y": age_y,
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "bmi": round(bmi, 2),
        "bmi_china": bmi_cn,
        "bmi_who": bmi_who,
        "waist_cm": waist_cm,
        "whtr": round(whtr, 3) if whtr is not None else None,
        "body_fat_pct": body_fat_pct,
        "ffm_kg": round(ffm_kg, 2) if ffm_kg is not None else None,
        "bmr_mifflin_st_jeor": round(msj, 2),
        "bmr_roza_shizgal": round(rs, 2),
        "bmr_katch_mcardle": round(km, 2) if km is not None else None,
        "pal": pal,
        "tdee_kcal": round(tdee, 1),
        "tdee_pal145_kcal": round(tdee_145, 1),
        "safe_window_lo_kcal": round(safe_lo, 1),
        "safe_window_hi_kcal": round(safe_hi, 1),
        "window_note": window_note,
        "deficit_kcal": deficit_kcal,
        "weeks": weeks,
        "static_loss_kg": round(static_kg, 2),
        "hall_dynamic_loss_kg": round(dynamic_kg, 2),
        "hall_1y_loss_kg": round(dynamic_1y_kg, 2),
        "hall_steady_state_kg": round(steady_state_kg, 2),
    }


# ---------------------------------------------------------------------------
# 2. GI/GL, Macronutrient Allocation & TEF (HLT-02)
# ---------------------------------------------------------------------------
def classify_gi(gi: float) -> str:
    """ISO / Atkinson (2008, 2021) GI tier (glucose = 100)."""
    if gi <= 55.0:
        return "低 GI"
    if gi <= 69.0:
        return "中 GI"
    return "高 GI"


def classify_gl(gl: float) -> str:
    """Per-serving GL tier: <=10 low, 11-19 medium, >=20 high."""
    if gl <= 10.0:
        return "低 GL"
    if gl < 20.0:
        return "中 GL"
    return "高 GL"


def calc_gl(gi: float, available_carb_g: float) -> dict[str, Any]:
    """Glycemic Load: GL = GI * available_carb_g / 100."""
    if gi < 0 or available_carb_g < 0:
        raise ValueError("gi and available_carb_g must be non-negative")
    gl = gi * available_carb_g / 100.0
    return {
        "gi": gi,
        "gi_tier": classify_gi(gi),
        "available_carb_g": available_carb_g,
        "gl": round(gl, 2),
        "gl_tier": classify_gl(gl),
    }


def calc_macros_and_tef(
    total_kcal: float,
    weight_kg: float | None = None,
    protein_g_per_kg: float = 1.4,
    fat_pct: float = 28.0,
    protein_pct: float | None = None,
    carb_pct: float | None = None,
) -> dict[str, Any]:
    """Compute macronutrient grams, TEF bounds (Westerterp 2004), and WHO sugar caps."""
    if total_kcal <= 0:
        raise ValueError("total_kcal must be positive")
    if protein_pct is not None and carb_pct is not None:
        if abs((protein_pct + carb_pct + fat_pct) - 100.0) > 1e-4:
            raise ValueError("protein_pct + carb_pct + fat_pct must equal 100")
        p_kcal = total_kcal * protein_pct / 100.0
        c_kcal = total_kcal * carb_pct / 100.0
        f_kcal = total_kcal * fat_pct / 100.0
        p_g = p_kcal / KCAL_PER_G_PROTEIN
        c_g = c_kcal / KCAL_PER_G_CARB
        f_g = f_kcal / KCAL_PER_G_FAT
    else:
        if weight_kg is None or weight_kg <= 0:
            raise ValueError(
                "provide --weight or explicit --protein-pct and --carb-pct"
            )
        p_g = weight_kg * protein_g_per_kg
        p_kcal = p_g * KCAL_PER_G_PROTEIN
        f_kcal = total_kcal * (fat_pct / 100.0)
        f_g = f_kcal / KCAL_PER_G_FAT
        c_kcal = total_kcal - p_kcal - f_kcal
        if c_kcal < 0:
            raise ValueError("protein + fat kcal exceeds total_kcal")
        c_g = c_kcal / KCAL_PER_G_CARB
        protein_pct = (p_kcal / total_kcal) * 100.0
        carb_pct = (c_kcal / total_kcal) * 100.0

    tef_low = (
        p_kcal * TEF_RATES["protein"][0]
        + c_kcal * TEF_RATES["carb"][0]
        + f_kcal * TEF_RATES["fat"][0]
    )
    tef_mid = (
        p_kcal * TEF_RATES["protein"][1]
        + c_kcal * TEF_RATES["carb"][1]
        + f_kcal * TEF_RATES["fat"][1]
    )
    tef_high = (
        p_kcal * TEF_RATES["protein"][2]
        + c_kcal * TEF_RATES["carb"][2]
        + f_kcal * TEF_RATES["fat"][2]
    )
    return {
        "total_kcal": total_kcal,
        "protein_g": round(p_g, 1),
        "protein_kcal": round(p_kcal, 1),
        "protein_pct": round(protein_pct, 1),
        "protein_per_meal_3_g": round(p_g / 3.0, 1),
        "carb_g": round(c_g, 1),
        "carb_kcal": round(c_kcal, 1),
        "carb_pct": round(carb_pct, 1),
        "fat_g": round(f_g, 1),
        "fat_kcal": round(f_kcal, 1),
        "fat_pct": round(fat_pct, 1),
        "tef_low_kcal": r1(tef_low),
        "tef_mid_kcal": r1(tef_mid),
        "tef_high_kcal": r1(tef_high),
        "tef_mid_pct": r1((tef_mid / total_kcal) * 100.0),
        "who_free_sugar_10pct_g": round(total_kcal * 0.10 / KCAL_PER_G_CARB, 1),
        "who_free_sugar_5pct_g": round(total_kcal * 0.05 / KCAL_PER_G_CARB, 1),
    }


# ---------------------------------------------------------------------------
# 3. Weekly Calorie Budget & Post-Feast Scale-Jump Split (HLT-03)
# ---------------------------------------------------------------------------
def calc_weekly_budget(
    target_daily_kcal: float = 2000.0,
    daily_intakes: list[float] | None = None,
    surplus_kcal: float = 800.0,
    extra_glycogen_g: float = 250.0,
    extra_sodium_mg: float = 3000.0,
    ecf_retain_ratio: float = 0.59,
    gi_bulk_kg: float = 0.25,
    alcohol_ml: float | None = None,
    abv_pct: float = 5.0,
) -> dict[str, Any]:
    """Weekly calorie mean reversion plus overnight glycogen/sodium water-weight split."""
    res: dict[str, Any] = {}
    if daily_intakes is not None:
        if len(daily_intakes) != 7:
            raise ValueError("weekly budget requires exactly 7 daily calorie values")
        target_weekly = target_daily_kcal * 7.0
        actual_weekly = sum(daily_intakes)
        actual_avg = actual_weekly / 7.0
        weekly_diff = actual_weekly - target_weekly
        res["weekly"] = {
            "target_daily_kcal": target_daily_kcal,
            "target_weekly_kcal": target_weekly,
            "actual_weekly_kcal": round(actual_weekly, 1),
            "actual_daily_avg_kcal": round(actual_avg, 1),
            "weekly_diff_kcal": round(weekly_diff, 1),
            "daily_diff_kcal": round(actual_avg - target_daily_kcal, 1),
            "yearly_static_kg": round((weekly_diff * 52.0) / KCAL_PER_KG_ADIPOSE, 2),
        }

    max_fat_gain_kg = surplus_kcal / KCAL_PER_KG_ADIPOSE
    glycogen_water_kg = (extra_glycogen_g * 4.0) / 1000.0  # 1 g glycogen + ~3 g water
    extra_na_mmol = extra_sodium_mg / NA_MW
    isotonic_l = extra_na_mmol / ECF_NA_MMOL_PER_L
    retained_ecf_kg = isotonic_l * ecf_retain_ratio
    total_jump_kg = max_fat_gain_kg + glycogen_water_kg + retained_ecf_kg + gi_bulk_kg
    non_fat_pct = (
        ((total_jump_kg - max_fat_gain_kg) / total_jump_kg) * 100.0
        if total_jump_kg > 0
        else 0.0
    )
    res["overnight_split"] = {
        "surplus_kcal": surplus_kcal,
        "max_fat_gain_kg": round(max_fat_gain_kg, 3),
        "glycogen_plus_water_kg": round(glycogen_water_kg, 2),
        "extra_sodium_mmol": round(extra_na_mmol, 1),
        "theoretical_isotonic_l": round(isotonic_l, 2),
        "retained_ecf_kg": round(retained_ecf_kg, 2),
        "gi_bulk_kg": round(gi_bulk_kg, 2),
        "total_scale_jump_kg": round(total_jump_kg, 2),
        "non_fat_share_pct": round(non_fat_pct, 1),
    }

    if alcohol_ml is not None:
        eth_g = alcohol_ml * (abv_pct / 100.0) * ETHANOL_DENSITY_G_PER_ML
        res["alcohol"] = {
            "volume_ml": alcohol_ml,
            "abv_pct": abv_pct,
            "ethanol_g": round(eth_g, 2),
            "ethanol_kcal": round(eth_g * ETHANOL_KCAL_PER_G, 1),
        }
    return res


# ---------------------------------------------------------------------------
# 4. MASLD Milestones, Sodium-Salt & Biomarker Unit Conversions (HLT-04)
# ---------------------------------------------------------------------------
def calc_metabolic(
    weight_kg: float | None = None,
    weekly_loss_kg: float = 0.5,
    lean: bool = False,
    sodium_mg: float | None = None,
    salt_g: float | None = None,
    analyte: str | None = None,
    value: float | None = None,
    unit: str = "si",
) -> dict[str, Any]:
    """MASLD 5%/7%/10% milestones, Na<->NaCl conversion, and SI<->mg/dL conversion."""
    out: dict[str, Any] = {}
    if weight_kg is not None:
        if weight_kg <= 0 or weekly_loss_kg <= 0:
            raise ValueError("weight_kg and weekly_loss_kg must be positive")
        specs = (
            [
                (3.0, "亚洲瘦型脂肪肝起步改善阈值 (AGA 2022)"),
                (5.0, "显著减少肝脂肪变性 (steatosis)"),
            ]
            if lean
            else [
                (5.0, "显著减少肝脂肪变性 (steatosis)"),
                (7.0, "改善脂肪性肝炎 (MASH) 炎症活动"),
                (10.0, "改善早期肝纤维化 (fibrosis regression)"),
            ]
        )
        out["masld_milestones"] = [
            {
                "pct": pct,
                "loss_kg": round(weight_kg * pct / 100.0, 2),
                "target_kg": round(weight_kg * (1.0 - pct / 100.0), 2),
                "weeks": round((weight_kg * pct / 100.0) / weekly_loss_kg, 1),
                "goal": goal,
            }
            for pct, goal in specs
        ]

    if sodium_mg is not None:
        out["sodium_to_salt"] = {
            "sodium_mg": sodium_mg,
            "salt_exact_g": round((sodium_mg / 1000.0) * NA_TO_SALT_EXACT, 2),
            "salt_who_g": round((sodium_mg / 1000.0) * NA_TO_SALT_WHO, 2),
            "vs_who_limit_ratio": round(sodium_mg / 2000.0, 2),
        }
    if salt_g is not None:
        na_exact = (salt_g / NA_TO_SALT_EXACT) * 1000.0
        na_who = (salt_g / NA_TO_SALT_WHO) * 1000.0
        out["salt_to_sodium"] = {
            "salt_g": salt_g,
            "sodium_exact_mg": round(na_exact, 1),
            "sodium_who_mg": round(na_who, 1),
            "vs_who_limit_ratio": round(na_exact / 2000.0, 2),
        }

    if analyte is not None:
        if value is None:
            raise ValueError("--value is required when --analyte is specified")
        factors = {
            "glucose": ("mmol/L", "mg/dL", GLUCOSE_MMOL_TO_MGDL, True),
            "cholesterol": ("mmol/L", "mg/dL", CHOL_MMOL_TO_MGDL, True),
            "tg": ("mmol/L", "mg/dL", TG_MMOL_TO_MGDL, True),
            "uric_acid": ("umol/L", "mg/dL", UA_MGDL_TO_UMOL, False),
        }
        si_unit, us_unit, factor, si_times_factor_is_us = factors[analyte]
        if unit == "si":
            converted = value * factor if si_times_factor_is_us else value / factor
            out["conversion"] = {
                "analyte": analyte,
                "input_value": value,
                "input_unit": si_unit,
                "output_value": round(converted, 2),
                "output_unit": us_unit,
                "factor": factor,
            }
        else:
            converted = value / factor if si_times_factor_is_us else value * factor
            out["conversion"] = {
                "analyte": analyte,
                "input_value": value,
                "input_unit": us_unit,
                "output_value": round(converted, 2),
                "output_unit": si_unit,
                "factor": factor,
            }
    return out


# ---------------------------------------------------------------------------
# 5. Sleep Efficiency, CBT-I, Social Jetlag & Cross-Timezone Shift (HLT-05/06/07)
# ---------------------------------------------------------------------------
def _sleep_midpoint(onset_h: float, wake_h: float) -> tuple[float, float]:
    dur = (wake_h - onset_h) % 24.0
    mid = (onset_h + dur / 2.0) % 24.0
    return dur, mid


def _circular_hour_diff(a_h: float, b_h: float) -> float:
    d = abs((a_h - b_h) % 24.0)
    return min(d, 24.0 - d)


def calc_sleep_metrics(
    tst_min: float | None = None,
    tib_min: float | None = None,
    wake_clock: str = "07:00",
    work_sleep: str | None = None,
    work_wake: str | None = None,
    free_sleep: str | None = None,
    free_wake: str | None = None,
    work_days: int = 5,
    time_zones: int | None = None,
    direction: str = "east",
    home_wake: str = "07:00",
) -> dict[str, Any]:
    """Compute SE, CBT-I sleep restriction window, Social Jetlag, and jet lag shift."""
    out: dict[str, Any] = {}
    if tst_min is not None and tib_min is not None:
        if tib_min <= 0 or tst_min < 0:
            raise ValueError("tib_min must be positive and tst_min non-negative")
        se = (tst_min / tib_min) * 100.0
        init_tib = max(tst_min, 300.0)
        if se >= 85.0:
            next_tib = tib_min + 15.0
            titration = "+15 min (SE >= 85%)"
        elif se < 80.0:
            next_tib = max(tib_min - 15.0, 300.0)
            titration = "-15 min (SE < 80%, 不低于 300 min 安全底线)"
        else:
            next_tib = tib_min
            titration = "hold (80% <= SE < 85%)"
        wake_h = parse_clock(wake_clock)
        out["sleep_efficiency"] = {
            "tst_min": tst_min,
            "tib_min": tib_min,
            "se_pct": round(se, 1),
            "cbti_initial_tib_min": round(init_tib, 1),
            "cbti_initial_window": f"{fmt_clock(wake_h - init_tib / 60.0)}-{fmt_clock(wake_h)}",
            "weekly_titration": titration,
            "next_tib_min": round(next_tib, 1),
        }

    if all(x is not None for x in (work_sleep, work_wake, free_sleep, free_wake)):
        ws = parse_clock(work_sleep)  # type: ignore[arg-type]
        ww = parse_clock(work_wake)  # type: ignore[arg-type]
        fs = parse_clock(free_sleep)  # type: ignore[arg-type]
        fw = parse_clock(free_wake)  # type: ignore[arg-type]
        sd_w, msw = _sleep_midpoint(ws, ww)
        sd_f, msf = _sleep_midpoint(fs, fw)
        delta_ms = _circular_hour_diff(msf, msw)
        sd_week = (sd_w * work_days + sd_f * (7 - work_days)) / 7.0
        msf_sc = (msf - (sd_f - sd_week) / 2.0) % 24.0 if sd_f > sd_w else msf
        wake_shift = _circular_hour_diff(fw, ww)
        out["social_jetlag"] = {
            "sd_work_h": round(sd_w, 2),
            "sd_free_h": round(sd_f, 2),
            "sd_week_h": round(sd_week, 2),
            "msw": fmt_clock(msw),
            "msf": fmt_clock(msf),
            "msf_sc": fmt_clock(msf_sc),
            "delta_ms_h": round(delta_ms, 3),
            "delta_ms_min": round(delta_ms * 60.0, 1),
            "wake_shift_h": round(wake_shift, 2),
            "risk_flag": (
                "高风险 (>=2.0 h，相当于每周跨 2 个以上时区)"
                if delta_ms >= 2.0
                else ("警戒 (1.0-2.0 h)" if delta_ms >= 1.0 else "良好 (<1.0 h)")
            ),
        }

    if time_zones is not None:
        tz = abs(time_zones)
        hw = parse_clock(home_wake)
        home_cbtmin = (hw - 2.5) % 24.0
        if direction == "east":
            dest_cbtmin = (home_cbtmin + tz) % 24.0
            out["jetlag"] = {
                "direction": "east (向东相位提前)",
                "time_zones": tz,
                "home_cbtmin": fmt_clock(home_cbtmin),
                "dest_day1_cbtmin": fmt_clock(dest_cbtmin),
                "days_natural": round(tz / (57.0 / 60.0), 1),
                "days_conservative": round(tz / 1.0, 1),
                "days_timed_light": round(tz / 1.5, 1),
                "antidromic_delay_days": round((24.0 - tz) / 1.5, 1),
                "light_guidance": (
                    f"第 1 天避开 {fmt_clock(dest_cbtmin)} 前强光，在 {fmt_clock(dest_cbtmin)} 后接触户外强光"
                ),
            }
        else:
            dest_cbtmin = (home_cbtmin - tz) % 24.0
            out["jetlag"] = {
                "direction": "west (向西相位推迟)",
                "time_zones": tz,
                "home_cbtmin": fmt_clock(home_cbtmin),
                "dest_day1_cbtmin": fmt_clock(dest_cbtmin),
                "days_natural": round(tz / (92.0 / 60.0), 1),
                "days_conservative": round(tz / 1.5, 1),
                "days_timed_light": round(tz / 2.0, 1),
                "light_guidance": (
                    f"第 1 天在 {fmt_clock(dest_cbtmin)} 前接触强光，{fmt_clock(dest_cbtmin)} 后避光"
                ),
            }
    return out


# ---------------------------------------------------------------------------
# 6. Caffeine First-Order Kinetics & Bedtime Cutoff (HLT-06)
# ---------------------------------------------------------------------------
def caffeine_residual(
    dose_mg: float, hours_elapsed: float, half_life_h: float
) -> float:
    """First-order elimination: C(t) = C0 * 2^(-t / t_half)."""
    if hours_elapsed < 0 or half_life_h <= 0:
        raise ValueError("hours_elapsed must be >= 0 and half_life_h > 0")
    return dose_mg * math.pow(2.0, -hours_elapsed / half_life_h)


def calc_caffeine_schedule(
    doses: list[tuple[str, float]],
    bedtime: str = "23:00",
    half_life_h: float = 5.0,
    target_mg: float = 50.0,
    cutoff_dose_mg: float | None = None,
) -> dict[str, Any]:
    """Sum residual caffeine at bedtime across multiple doses and solve cutoff clock."""
    bed_h = parse_clock(bedtime)
    total_intake = sum(mg for _, mg in doses)

    def eval_hl(hl: float) -> dict[str, Any]:
        items = []
        tot = 0.0
        for clock_str, mg in doses:
            h = parse_clock(clock_str)
            dt = (bed_h - h) % 24.0
            rem = caffeine_residual(mg, dt, hl)
            items.append(
                {
                    "time": clock_str,
                    "dose_mg": mg,
                    "elapsed_h": round(dt, 2),
                    "residual_mg": round(rem, 1),
                }
            )
            tot += rem
        return {
            "half_life_h": hl,
            "breakdown": items,
            "total_residual_mg": round(tot, 1),
        }

    primary = eval_hl(half_life_h)
    sensitivity = {
        f"{int(hl)}h": eval_hl(hl)["total_residual_mg"] for hl in (4.0, 5.0, 7.0)
    }
    ref_dose = (
        cutoff_dose_mg
        if cutoff_dose_mg is not None
        else (doses[-1][1] if doses else 150.0)
    )
    hours_needed = (
        0.0 if ref_dose <= target_mg else half_life_h * math.log2(ref_dose / target_mg)
    )
    cutoff_clock = fmt_clock(bed_h - hours_needed)
    return {
        "bedtime": bedtime,
        "total_daily_intake_mg": round(total_intake, 1),
        "exceeds_400mg_cap": total_intake > 400.0,
        "primary": primary,
        "sensitivity_4_5_7h_mg": sensitivity,
        "cutoff_reference_dose_mg": ref_dose,
        "cutoff_target_mg": target_mg,
        "cutoff_lead_hours": round(hours_needed, 2),
        "latest_cutoff_clock": cutoff_clock,
    }


# ---------------------------------------------------------------------------
# 7. Tanaka HRmax, Karvonen Zones & METs Energy/Duration (HLT-08)
# ---------------------------------------------------------------------------
def calc_hr_and_mets(
    age_y: int,
    hr_rest: int = 62,
    weight_kg: float = 75.0,
    met: float = 7.5,
    target_kcal: float = 300.0,
    duration_min: float | None = None,
    include_table: bool = False,
) -> dict[str, Any]:
    """Tanaka HRmax, Karvonen %HRR Zones 1-5, ACSM zones, and METs kcal/duration."""
    if age_y <= 0 or hr_rest <= 0 or weight_kg <= 0 or met <= 1.0:
        raise ValueError("age, hr_rest, weight must be positive and met > 1.0")
    hrmax = 208.0 - 0.7 * age_y
    hrmax_fox = 220.0 - age_y
    hrr = hrmax - hr_rest

    bands = [
        ("Zone 1 (恢复/轻度)", 0.50, 0.60),
        ("Zone 2 (有氧基座)", 0.60, 0.70),
        ("Zone 3 (节奏/灰色区)", 0.70, 0.80),
        ("Zone 4 (乳酸阈)", 0.80, 0.90),
        ("Zone 5 (VO2max 峰值)", 0.90, 1.00),
    ]
    zones = [
        {
            "name": name,
            "pct_range": f"{int(lo * 100)}-{int(hi * 100)}%",
            "karvonen_bpm": [
                round(hr_rest + lo * hrr, 1),
                round(hr_rest + hi * hrr, 1),
            ],
            "hrmax_bpm": [round(lo * hrmax, 1), round(hi * hrmax, 1)],
        }
        for name, lo, hi in bands
    ]

    gross_per_min = (met * weight_kg) / 60.0
    net_per_min = ((met - 1.0) * weight_kg) / 60.0
    gross_min = target_kcal / gross_per_min
    net_min = target_kcal / net_per_min

    mets_block: dict[str, Any] = {
        "weight_kg": weight_kg,
        "met": met,
        "target_kcal": target_kcal,
        "gross_kcal_per_min": round(gross_per_min, 2),
        "net_kcal_per_min": round(net_per_min, 2),
        "gross_minutes_for_target": round(gross_min, 1),
        "net_minutes_for_target": round(net_min, 1),
        "tee_gain_after_28pct_comp_kcal": round(target_kcal * 0.72, 1),
    }
    if duration_min is not None:
        mets_block["duration_min"] = duration_min
        mets_block["duration_gross_kcal"] = round(gross_per_min * duration_min, 1)
        mets_block["duration_net_kcal"] = round(net_per_min * duration_min, 1)

    res: dict[str, Any] = {
        "age_y": age_y,
        "hr_rest_bpm": hr_rest,
        "hrmax_tanaka_bpm": round(hrmax, 1),
        "hrmax_fox_bpm": round(hrmax_fox, 1),
        "hrr_bpm": round(hrr, 1),
        "zones": zones,
        "acsm": {
            "moderate_hrr_bpm": [
                round(hr_rest + 0.40 * hrr, 1),
                round(hr_rest + 0.59 * hrr, 1),
            ],
            "vigorous_hrr_bpm": [
                round(hr_rest + 0.60 * hrr, 1),
                round(hr_rest + 0.89 * hrr, 1),
            ],
            "norwegian_4x4_hrmax_bpm": [
                round(0.85 * hrmax, 1),
                round(0.95 * hrmax, 1),
            ],
        },
        "mets": mets_block,
    }
    if include_table:
        res["compendium_table"] = [
            {
                "code": code,
                "name": name,
                "met": m,
                "category": cat,
                "gross_min": round(target_kcal / ((m * weight_kg) / 60.0), 1),
                "net_min": round(target_kcal / (((m - 1.0) * weight_kg) / 60.0), 1),
            }
            for name, code, m, cat in COMPENDIUM_ACTIVITIES
        ]
    return res


# ---------------------------------------------------------------------------
# 8. Hansraj Cervical Load & Workstation Geometry (HLT-10 / HLT-11)
# ---------------------------------------------------------------------------
def hansraj_load_kg(angle_deg: float) -> tuple[float, float]:
    """Return (load_lb, load_kg) for cervical forward flexion angle in [0, 60] deg."""
    if not (0.0 <= angle_deg <= 60.0):
        raise ValueError("neck angle must be between 0 and 60 degrees")
    knots = sorted(HANSRAJ_LOADS_LB)
    for i in range(len(knots) - 1):
        a0, a1 = knots[i], knots[i + 1]
        if a0 <= angle_deg <= a1:
            t = (angle_deg - a0) / (a1 - a0)
            lb = HANSRAJ_LOADS_LB[a0] + t * (
                HANSRAJ_LOADS_LB[a1] - HANSRAJ_LOADS_LB[a0]
            )
            return lb, lb * LB_TO_KG
    lb = HANSRAJ_LOADS_LB[60]
    return lb, lb * LB_TO_KG


def calc_ergo(
    height_cm: float | None = None,
    shoe_cm: float = 2.5,
    kb_cm: float = 2.5,
    fixed_desk_cm: float = 75.0,
    monitor_inch: float = 27.0,
    neck_angle_deg: float | None = None,
    work_hours: float = 8.0,
) -> dict[str, Any]:
    """Compute Hansraj neck load and/or stature-based workstation geometry."""
    out: dict[str, Any] = {}
    if neck_angle_deg is not None:
        base_kg = HANSRAJ_LOADS_LB[0] * LB_TO_KG
        lb, kg = hansraj_load_kg(neck_angle_deg)
        out["cervical"] = {
            "angle_deg": neck_angle_deg,
            "load_lb": round(lb, 1),
            "load_kg": round(kg, 2),
            "multiplier_vs_neutral": round(kg / base_kg, 2),
            "work_hours": work_hours,
            "cumulative_impulse_kgh": round(kg * work_hours, 1),
        }

    if height_cm is not None:
        if not (130.0 <= height_cm <= 220.0):
            raise ValueError("height_cm must be between 130 and 220 cm")
        seat_h = 0.250 * height_cm + shoe_cm
        seated_elbow = seat_h + 0.145 * height_cm
        seated_desk = seated_elbow - kb_cm
        fixed_excess = round(fixed_desk_cm - seated_desk, 1)
        if fixed_excess == 0.0:
            fixed_excess = 0.0
        standing_elbow = 0.625 * height_cm + shoe_cm
        standing_desk = standing_elbow - kb_cm
        seated_eye = seat_h + 0.445 * height_cm
        standing_eye = 0.935 * height_cm + shoe_cm
        mon_top_seated = seated_eye - 2.0
        mon_top_standing = standing_eye - 2.0
        arm_dist = 0.380 * height_cm
        view_min = max(50.0, round(arm_dist - 7.0, 1))
        view_max = min(75.0, round(arm_dist + 7.0, 1))
        panel_h = (monitor_inch * 2.54) * (9.0 / math.hypot(16.0, 9.0))
        gaze_deg = math.degrees(math.atan2(2.0 + panel_h / 2.0, arm_dist))
        out["workstation"] = {
            "height_cm": height_cm,
            "seat_h_cm": round(seat_h, 1),
            "seated_elbow_h_cm": round(seated_elbow, 1),
            "seated_desk_h_cm": round(seated_desk, 1),
            "fixed_75cm_excess_cm": round(fixed_excess, 1),
            "standing_elbow_h_cm": round(standing_elbow, 1),
            "standing_desk_h_cm": round(standing_desk, 1),
            "seated_eye_h_cm": round(seated_eye, 1),
            "monitor_top_seated_cm": round(mon_top_seated, 1),
            "monitor_top_standing_cm": round(mon_top_standing, 1),
            "monitor_above_seated_desk_cm": round(mon_top_seated - seated_desk, 1),
            "view_dist_cm": [view_min, view_max],
            "arm_dist_cm": round(arm_dist, 1),
            "gaze_angle_deg": round(gaze_deg, 1),
        }
    return out


# ---------------------------------------------------------------------------
# 9. NIOSH 3-dB Exchange Rate & WHO-ITU H.870 Sound Dose (HLT-12)
# ---------------------------------------------------------------------------
def niosh_safe_hours(level_dba: float) -> float:
    """NIOSH (1998) safe daily listening duration: T(L) = 8 * 2^((85 - L) / 3)."""
    return 8.0 * math.pow(2.0, (85.0 - level_dba) / 3.0)


def who_safe_hours_week(level_dba: float) -> float:
    """WHO-ITU H.870 (2019) adult weekly sound allowance: 40 * 2^((80 - L) / 3)."""
    return 40.0 * math.pow(2.0, (80.0 - level_dba) / 3.0)


def calc_noise(
    level_dba: float | None = None,
    segments: list[tuple[float, float]] | None = None,
) -> dict[str, Any]:
    """Compute safe listening duration and/or cumulative daily & weekly noise dose (%)."""
    out: dict[str, Any] = {}
    if level_dba is not None:
        tn = niosh_safe_hours(level_dba)
        tw = who_safe_hours_week(level_dba)
        out["single_level"] = {
            "level_dba": level_dba,
            "niosh_daily_hours": round(tn, 2),
            "niosh_daily_human": format_duration_hours(tn),
            "who_weekly_hours": round(tw, 2),
            "who_weekly_human": format_duration_hours(tw),
        }
    if segments:
        niosh_pct = 0.0
        who_pct = 0.0
        seg_rows = []
        for lvl, hrs in segments:
            if hrs < 0:
                raise ValueError("segment duration hours must be non-negative")
            dn = (hrs / niosh_safe_hours(lvl)) * 100.0
            dw = (hrs / who_safe_hours_week(lvl)) * 100.0
            niosh_pct += dn
            who_pct += dw
            seg_rows.append(
                {
                    "level_dba": lvl,
                    "hours": hrs,
                    "niosh_daily_pct": round(dn, 2),
                    "who_weekly_pct": round(dw, 2),
                }
            )
        out["dose"] = {
            "segments": seg_rows,
            "niosh_daily_dose_pct": round(niosh_pct, 1),
            "who_weekly_dose_pct": round(who_pct, 1),
            "niosh_status": "超限 (>=100%)" if niosh_pct >= 100.0 else "安全 (<100%)",
            "who_status": "超限 (>=100%)" if who_pct >= 100.0 else "安全 (<100%)",
        }
    return out


# ---------------------------------------------------------------------------
# 10. Personal HRV (RMSSD) Baseline & z-Score Triage (HLT-14)
# ---------------------------------------------------------------------------
def calc_hrv_triage(
    baseline_series: list[float] | None = None,
    mean_rmssd: float | None = None,
    sd_rmssd: float | None = None,
    today_rmssd: float | None = None,
    rhr_bpm: float | None = None,
    rhr_mean_bpm: float | None = None,
    rolling_7d_rmssd: float | None = None,
) -> dict[str, Any]:
    """Compute personal HRV baseline, SWC (+/-0.5 SD), and z-score overload triage."""
    ln_mean: float | None = None
    ln_sd: float | None = None
    n_days: int | None = None
    if baseline_series is not None:
        if len(baseline_series) < 2 or any(x <= 0 for x in baseline_series):
            raise ValueError("baseline_series needs >=2 positive RMSSD values")
        n_days = len(baseline_series)
        mean_rmssd = statistics.mean(baseline_series)
        sd_rmssd = statistics.stdev(baseline_series)
        ln_vals = [math.log(x) for x in baseline_series]
        ln_mean = statistics.mean(ln_vals)
        ln_sd = statistics.stdev(ln_vals)
    if mean_rmssd is None or sd_rmssd is None or sd_rmssd <= 0 or mean_rmssd <= 0:
        raise ValueError("provide --baseline series or positive --mean and --sd")

    swc_lo = mean_rmssd - 0.5 * sd_rmssd
    swc_hi = mean_rmssd + 0.5 * sd_rmssd
    yellow_cut = mean_rmssd - 1.0 * sd_rmssd
    red_cut = mean_rmssd - 1.5 * sd_rmssd

    res: dict[str, Any] = {
        "n_days": n_days,
        "mean_rmssd_ms": round(mean_rmssd, 2),
        "sd_rmssd_ms": round(sd_rmssd, 2),
        "cv_pct": round((sd_rmssd / mean_rmssd) * 100.0, 1),
        "ln_mean": round(ln_mean, 3) if ln_mean is not None else None,
        "ln_sd": round(ln_sd, 3) if ln_sd is not None else None,
        "swc_band_ms": [round(swc_lo, 1), round(swc_hi, 1)],
        "yellow_cut_ms": round(yellow_cut, 1),
        "red_cut_ms": round(red_cut, 1),
    }
    if today_rmssd is not None:
        z = (today_rmssd - mean_rmssd) / sd_rmssd
        pct = ((today_rmssd - mean_rmssd) / mean_rmssd) * 100.0
        delta_rhr = (
            (rhr_bpm - rhr_mean_bpm)
            if (rhr_bpm is not None and rhr_mean_bpm is not None)
            else None
        )
        if z < -1.5 or (
            rolling_7d_rmssd is not None
            and rolling_7d_rmssd < swc_lo
            and delta_rhr is not None
            and delta_rhr >= 4.0
        ):
            zone = "RED (过载/降载红灯)"
        elif z < -0.5 or (delta_rhr is not None and delta_rhr >= 3.0):
            zone = "YELLOW (警戒/缩减晚间负荷)"
        else:
            zone = "GREEN (处于个人 SWC 正常带)"
        res["triage"] = {
            "today_rmssd_ms": today_rmssd,
            "z_score": round(z, 2),
            "delta_pct": round(pct, 1),
            "delta_rhr_bpm": round(delta_rhr, 1) if delta_rhr is not None else None,
            "rolling_7d_rmssd_ms": rolling_7d_rmssd,
            "zone": zone,
        }
    return res


# ---------------------------------------------------------------------------
# 11. PHQ-9 & GAD-7 Screening with Mandatory Item-9 Crisis Override (HLT-15)
# ---------------------------------------------------------------------------
def score_phq9(items: list[int]) -> dict[str, Any]:
    """Score PHQ-9 (Kroenke et al., JGIM 2001) with Item-9 crisis flag."""
    if len(items) != 9 or any(not isinstance(x, int) or x < 0 or x > 3 for x in items):
        raise ValueError("PHQ-9 requires exactly 9 integers, each in 0..3")
    total = sum(items)
    item9 = items[8]
    if total <= 4:
        tier, zh = "minimal", "正常/无显著抑郁症状"
    elif total <= 9:
        tier, zh = "mild", "轻度抑郁症状"
    elif total <= 14:
        tier, zh = "moderate", "中度抑郁症状"
    elif total <= 19:
        tier, zh = "moderately_severe", "中重度抑郁症状"
    else:
        tier, zh = "severe", "重度抑郁症状"
    return {
        "total": total,
        "max_score": 27,
        "tier": tier,
        "severity_zh": zh,
        "screen_positive": total >= 10,
        "item9_score": item9,
        "item9_crisis_flag": item9 >= 1,
    }


def score_gad7(items: list[int]) -> dict[str, Any]:
    """Score GAD-7 (Spitzer et al., Arch Intern Med 2006)."""
    if len(items) != 7 or any(not isinstance(x, int) or x < 0 or x > 3 for x in items):
        raise ValueError("GAD-7 requires exactly 7 integers, each in 0..3")
    total = sum(items)
    if total <= 4:
        tier, zh = "minimal", "正常/无显著焦虑症状"
    elif total <= 9:
        tier, zh = "mild", "轻度焦虑症状"
    elif total <= 14:
        tier, zh = "moderate", "中度焦虑症状"
    else:
        tier, zh = "severe", "重度焦虑症状"
    return {
        "total": total,
        "max_score": 21,
        "tier": tier,
        "severity_zh": zh,
        "screen_positive": total >= 10,
    }


def calc_mental_screen(
    phq9_items: list[int] | None = None,
    gad7_items: list[int] | None = None,
    duration_weeks: float = 2.0,
    generalized_anhedonia: bool = False,
    functional_impairment: bool = False,
) -> dict[str, Any]:
    """Score PHQ-9 / GAD-7 and apply P0 Item-9 crisis hard override + triage."""
    if phq9_items is None and gad7_items is None:
        raise ValueError("provide at least one of --phq9 or --gad7")
    p = score_phq9(phq9_items) if phq9_items is not None else None
    g = score_gad7(gad7_items) if gad7_items is not None else None

    p_tot = p["total"] if p else 0
    g_tot = g["total"] if g else 0
    crisis = bool(p and p["item9_crisis_flag"])

    if crisis:
        level = "P0 危机红旗（硬覆盖）"
        action = "立即拨打全国统一心理援助热线 12356 / 急救 120 或前往医院急诊精神科，切勿独处"
    elif p_tot >= 15 or g_tot >= 15:
        level = "P1 优先医学评估（中重度/重度阳性）"
        action = "尽快挂公立三甲医院精神科/临床心理科号，排除躯体模仿病因并评估药物+循证心理联合方案"
    elif (
        (p and p["screen_positive"])
        or (g and g["screen_positive"])
        or (duration_weeks >= 2.0 and generalized_anhedonia and functional_impairment)
    ):
        level = "P2 规范专科评估（中度阳性或三标尺越线）"
        action = "预约公立三甲医院精神科/临床心理科面诊（同步查 TSH/血常规/铁蛋白/B12/维D），可配 CBT/ACT"
    elif p_tot >= 5 or g_tot >= 5:
        level = "P3 观察与结构化支持（轻度症状）"
        action = (
            "启动睡眠/运动/光照/减压微协议，可预约循证心理咨询（CBT/ACT），2 周后复测"
        )
    else:
        level = "P4 日常维护（正常范围）"
        action = "维持规律作息、运动与工作边界，项目高压期后按需复测"

    return {
        "phq9": p,
        "gad7": g,
        "duration_weeks": duration_weeks,
        "generalized_anhedonia": generalized_anhedonia,
        "functional_impairment": functional_impairment,
        "triage_level": level,
        "recommended_action": action,
        "crisis_hotline": "12356 (全国统一心理援助热线)",
        "note": "标准化量表为高召回初筛工具，不构成独立临床诊断",
    }


# ---------------------------------------------------------------------------
# 12. CKD-EPI 2021 eGFR, Advanced Lipids & FIB-4 (HLT-16)
# ---------------------------------------------------------------------------
def ckd_epi_2021_cr(scr_umol_l: float, age_y: int, sex: str) -> float:
    """2021 CKD-EPI race-free creatinine eGFRcr (mL/min/1.73m^2)."""
    if scr_umol_l <= 0 or age_y <= 0:
        raise ValueError("scr_umol_l and age_y must be positive")
    scr_mg_dl = scr_umol_l / CR_MGDL_TO_UMOL
    kappa, alpha, sex_factor = (
        (0.7, -0.241, 1.012) if sex == "female" else (0.9, -0.302, 1.0)
    )
    ratio = scr_mg_dl / kappa
    return (
        142.0
        * math.pow(min(ratio, 1.0), alpha)
        * math.pow(max(ratio, 1.0), -1.200)
        * math.pow(0.9938, age_y)
        * sex_factor
    )


def ckd_epi_2021_cr_cys(
    scr_umol_l: float, scys_mg_l: float, age_y: int, sex: str
) -> float:
    """2021 CKD-EPI race-free combined creatinine-cystatin C eGFRcr-cys."""
    if scr_umol_l <= 0 or scys_mg_l <= 0 or age_y <= 0:
        raise ValueError("scr_umol_l, scys_mg_l, and age_y must be positive")
    scr_mg_dl = scr_umol_l / CR_MGDL_TO_UMOL
    kappa, alpha, sex_factor = (
        (0.7, -0.219, 0.963) if sex == "female" else (0.9, -0.144, 1.0)
    )
    r_cr = scr_mg_dl / kappa
    r_cys = scys_mg_l / 0.8
    return (
        135.0
        * math.pow(min(r_cr, 1.0), alpha)
        * math.pow(max(r_cr, 1.0), -0.544)
        * math.pow(min(r_cys, 1.0), -0.323)
        * math.pow(max(r_cys, 1.0), -0.778)
        * math.pow(0.9961, age_y)
        * sex_factor
    )


def fib4_index(age_y: int, ast_u_l: float, alt_u_l: float, plt_10e9_l: float) -> float:
    """FIB-4 = (Age * AST) / (Platelets[10^9/L] * sqrt(ALT))."""
    if age_y <= 0 or ast_u_l <= 0 or alt_u_l <= 0 or plt_10e9_l <= 0:
        raise ValueError("age, ast, alt, and plt must be positive")
    return (age_y * ast_u_l) / (plt_10e9_l * math.sqrt(alt_u_l))


def calc_checkup(
    age_y: int | None = None,
    sex: str | None = None,
    scr_umol_l: float | None = None,
    scys_mg_l: float | None = None,
    tc_mmol: float | None = None,
    ldl_mmol: float | None = None,
    hdl_mmol: float | None = None,
    tg_mmol: float | None = None,
    ast_u_l: float | None = None,
    alt_u_l: float | None = None,
    plt_10e9_l: float | None = None,
) -> dict[str, Any]:
    """Compute CKD-EPI 2021 eGFR, advanced lipid panel, and FIB-4 hepatic fibrosis index."""
    out: dict[str, Any] = {}
    if scr_umol_l is not None:
        if age_y is None or sex is None:
            raise ValueError("--age and --sex are required for eGFR calculation")
        egfr_cr = ckd_epi_2021_cr(scr_umol_l, age_y, sex)
        egfr_block: dict[str, Any] = {
            "scr_umol_l": scr_umol_l,
            "scr_mg_dl": round(scr_umol_l / CR_MGDL_TO_UMOL, 2),
            "egfr_cr": round(egfr_cr, 1),
        }
        if scys_mg_l is not None:
            egfr_cys = ckd_epi_2021_cr_cys(scr_umol_l, scys_mg_l, age_y, sex)
            egfr_block["scys_mg_l"] = scys_mg_l
            egfr_block["egfr_cr_cys"] = round(egfr_cys, 1)
        out["egfr"] = egfr_block

    if all(x is not None for x in (tc_mmol, ldl_mmol, hdl_mmol, tg_mmol)):
        tc = tc_mmol  # type: ignore[assignment]
        ldl = ldl_mmol  # type: ignore[assignment]
        hdl = hdl_mmol  # type: ignore[assignment]
        tg = tg_mmol  # type: ignore[assignment]
        if hdl <= 0:
            raise ValueError("hdl_mmol must be positive")
        non_hdl = tc - hdl
        remnant = tc - ldl - hdl
        out["lipids"] = {
            "tc_mmol": tc,
            "ldl_mmol": ldl,
            "hdl_mmol": hdl,
            "tg_mmol": tg,
            "non_hdl_mmol": round(non_hdl, 2),
            "non_hdl_mgdl": round(non_hdl * CHOL_MMOL_TO_MGDL, 1),
            "remnant_mmol": round(remnant, 2),
            "remnant_mgdl": round(remnant * CHOL_MMOL_TO_MGDL, 1),
            "tg_hdl_ratio": round(tg / hdl, 2),
        }

    if all(x is not None for x in (age_y, ast_u_l, alt_u_l, plt_10e9_l)):
        score = fib4_index(
            age_y,  # type: ignore[arg-type]
            ast_u_l,  # type: ignore[arg-type]
            alt_u_l,  # type: ignore[arg-type]
            plt_10e9_l,  # type: ignore[arg-type]
        )
        if score < 1.3:
            risk = "低风险 (<1.3，65 岁以下可排除进展期纤维化)"
        elif score <= 2.67:
            risk = "不确定区 (1.3-2.67，建议肝弹性成像 FibroScan VCTE 复核)"
        else:
            risk = "高风险 (>2.67，建议消化/肝病专科评估)"
        out["fib4"] = {
            "age_y": age_y,
            "ast_u_l": ast_u_l,
            "alt_u_l": alt_u_l,
            "plt_10e9_l": plt_10e9_l,
            "fib4": round(score, 2),
            "risk_tier": risk,
        }
    return out


# ---------------------------------------------------------------------------
# CLI Parsing & Human-Readable Formatters
# ---------------------------------------------------------------------------
def _parse_float_csv(raw: str) -> list[float]:
    return [float(x.strip()) for x in raw.split(",") if x.strip()]


def _parse_int_csv(raw: str) -> list[int]:
    return [int(x.strip()) for x in raw.split(",") if x.strip()]


def _parse_dose_arg(raw: str) -> tuple[str, float]:
    parts = raw.rsplit(":", 1)
    if len(parts) != 2:
        raise ValueError(f"invalid --dose {raw!r}, expected HH:MM:MG")
    parse_clock(parts[0])
    mg = float(parts[1])
    if mg < 0:
        raise ValueError("caffeine dose must be non-negative")
    return parts[0], mg


def _parse_segment_arg(raw: str) -> tuple[float, float]:
    parts = raw.split(":")
    if len(parts) != 2:
        raise ValueError(f"invalid --segment {raw!r}, expected DBA:HOURS")
    return float(parts[0]), float(parts[1])


def _emit(data: dict[str, Any], lines: list[str], as_json: bool) -> None:
    if as_json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print("\n".join(lines))


def _cmd_bmr(args: argparse.Namespace) -> None:
    d = calc_bmr_profile(
        weight_kg=args.weight,
        height_cm=args.height,
        age_y=args.age,
        sex=args.sex,
        pal=args.pal,
        body_fat_pct=args.body_fat,
        waist_cm=args.waist,
        deficit_kcal=args.deficit,
        weeks=args.weeks,
    )
    lines = [
        f"[BMR/TDEE] {d['sex']} {d['age_y']}y | {d['height_cm']:.1f} cm / {d['weight_kg']:.1f} kg | BMI={d['bmi']:.2f} (中国:{d['bmi_china']} / WHO:{d['bmi_who']})",
        f"  Mifflin-St Jeor : {d['bmr_mifflin_st_jeor']:.2f} (~{rint(d['bmr_mifflin_st_jeor'])} kcal/d)",
        f"  Roza-Shizgal    : {d['bmr_roza_shizgal']:.2f} (~{rint(d['bmr_roza_shizgal'])} kcal/d)",
    ]
    if d["bmr_katch_mcardle"] is not None:
        lines.append(
            f"  Katch-McArdle   : {d['bmr_katch_mcardle']:.2f} (~{rint(d['bmr_katch_mcardle'])} kcal/d, FFM={d['ffm_kg']:.2f} kg)"
        )
    if d["whtr"] is not None:
        lines.append(
            f"  腰高比 WHtR     : {d['whtr']:.3f} ({'达标 <0.5' if d['whtr'] < 0.5 else '偏高 >=0.5'})"
        )
    lines.extend(
        [
            f"  TDEE (PAL={d['pal']:.2f}) : {d['tdee_kcal']:.1f} (~{rint(d['tdee_kcal'])} kcal/d) | 参考 PAL=1.45: {d['tdee_pal145_kcal']:.1f} (~{rint(d['tdee_pal145_kcal'])} kcal/d)",
            f"  减脂安全窗口    : {rint(d['safe_window_lo_kcal'])}-{rint(d['safe_window_hi_kcal'])} kcal/d ({d['window_note']})",
            f"  -{d['deficit_kcal']:.0f} kcal/d × {d['weeks']} 周: 静态 {d['static_loss_kg']:.2f} kg | Hall 动态 {d['hall_dynamic_loss_kg']:.2f} kg | 1 年 {d['hall_1y_loss_kg']:.2f} kg | 稳态 {d['hall_steady_state_kg']:.2f} kg",
        ]
    )
    _emit(d, lines, args.json)


def _cmd_gl(args: argparse.Namespace) -> None:
    out: dict[str, Any] = {}
    lines: list[str] = []
    if args.gi is not None and args.carb is not None:
        g = calc_gl(args.gi, args.carb)
        out["gl"] = g
        lines.append(
            f"[GI/GL] GI={g['gi']:.0f} ({g['gi_tier']}) × 可利用碳水 {g['available_carb_g']:.1f} g / 100 = GL {g['gl']:.1f} ({g['gl_tier']})"
        )
    if args.kcal is not None:
        m = calc_macros_and_tef(
            total_kcal=args.kcal,
            weight_kg=args.weight,
            protein_g_per_kg=args.protein_gkg,
            fat_pct=args.fat_pct,
            protein_pct=args.protein_pct,
            carb_pct=args.carb_pct,
        )
        out["macros_tef"] = m
        lines.extend(
            [
                f"[宏量分配 & TEF] 目标热量 {m['total_kcal']:.0f} kcal/d",
                f"  蛋白质 : {m['protein_g']:.1f} g ({m['protein_kcal']:.0f} kcal, {m['protein_pct']:.1f}%, 三餐均分 {m['protein_per_meal_3_g']:.1f} g/餐)",
                f"  碳水   : {m['carb_g']:.1f} g ({m['carb_kcal']:.0f} kcal, {m['carb_pct']:.1f}%)",
                f"  脂肪   : {m['fat_g']:.1f} g ({m['fat_kcal']:.0f} kcal, {m['fat_pct']:.1f}%)",
                f"  TEF 估 : 中值 {m['tef_mid_kcal']:.1f} kcal ({m['tef_mid_pct']:.1f}%), 区间 [{m['tef_low_kcal']:.1f}, {m['tef_high_kcal']:.1f}] kcal",
                f"  WHO 游离糖上限: <10% = {m['who_free_sugar_10pct_g']:.1f} g/d | <5% = {m['who_free_sugar_5pct_g']:.1f} g/d",
            ]
        )
    if not out:
        raise ValueError(
            "specify --gi and --carb, and/or --kcal (with --weight or percentages)"
        )
    _emit(out, lines, args.json)


def _cmd_budget(args: argparse.Namespace) -> None:
    days = _parse_float_csv(args.days) if args.days else None
    d = calc_weekly_budget(
        target_daily_kcal=args.target,
        daily_intakes=days,
        surplus_kcal=args.surplus_kcal,
        extra_glycogen_g=args.extra_glycogen_g,
        extra_sodium_mg=args.extra_sodium_mg,
        ecf_retain_ratio=args.ecf_retain_ratio,
        gi_bulk_kg=args.gi_bulk_kg,
        alcohol_ml=args.alcohol_ml,
        abv_pct=args.abv,
    )
    lines: list[str] = []
    if "weekly" in d:
        w = d["weekly"]
        lines.extend(
            [
                f"[周热量预算] 目标 {w['target_daily_kcal']:.0f} kcal/d ({w['target_weekly_kcal']:.0f} kcal/周)",
                f"  实际周总 : {w['actual_weekly_kcal']:.0f} kcal -> 日均 {w['actual_daily_avg_kcal']:.1f} kcal/d (周差 {w['weekly_diff_kcal']:+.0f} kcal, 年静态等效 {w['yearly_static_kg']:+.2f} kg)",
            ]
        )
    ov = d["overnight_split"]
    lines.extend(
        [
            f"[聚餐次日体重拆解] 净盈余 +{ov['surplus_kcal']:.0f} kcal, 糖原 +{args.extra_glycogen_g:.0f} g, 钠 +{args.extra_sodium_mg:.0f} mg",
            f"  最大真实脂肪增量 : +{ov['max_fat_gain_kg']:.3f} kg (~{rint(ov['max_fat_gain_kg'] * 1000)} g)",
            f"  糖原+1:3 结合水  : +{ov['glycogen_plus_water_kg']:.2f} kg",
            f"  高钠细胞外液滞留 : +{ov['retained_ecf_kg']:.2f} kg (理论等渗 {ov['theoretical_isotonic_l']:.2f} L, +{ov['extra_sodium_mmol']:.1f} mmol Na)",
            f"  胃肠残余物       : +{ov['gi_bulk_kg']:.2f} kg",
            f"  次日上秤总增幅   : +{ov['total_scale_jump_kg']:.2f} kg (其中 {ov['non_fat_share_pct']:.1f}% 为非脂肪水分与食糜)",
        ]
    )
    if "alcohol" in d:
        al = d["alcohol"]
        lines.append(
            f"[酒精核算] {al['volume_ml']:.0f} ml ({al['abv_pct']:.1f}% ABV) -> 纯乙醇 {al['ethanol_g']:.1f} g = {al['ethanol_kcal']:.0f} kcal"
        )
    _emit(d, lines, args.json)


def _cmd_metabolic(args: argparse.Namespace) -> None:
    d = calc_metabolic(
        weight_kg=args.weight,
        weekly_loss_kg=args.weekly_loss,
        lean=args.lean,
        sodium_mg=args.sodium_mg,
        salt_g=args.salt_g,
        analyte=args.analyte,
        value=args.value,
        unit=args.unit,
    )
    if not d:
        raise ValueError(
            "specify --weight, --sodium-mg, --salt-g, or --analyte/--value"
        )
    lines: list[str] = []
    if "masld_milestones" in d:
        lines.append(
            f"[脂肪肝减重里程碑] 起始 {args.weight:.1f} kg, 速度 {args.weekly_loss:.2f} kg/周"
        )
        for m in d["masld_milestones"]:
            lines.append(
                f"  -{m['pct']:.0f}%: 减 {m['loss_kg']:.2f} kg -> 目标 {m['target_kg']:.2f} kg ({m['weeks']:.1f} 周) | {m['goal']}"
            )
    if "sodium_to_salt" in d:
        s = d["sodium_to_salt"]
        lines.append(
            f"[钠 -> 食盐] {s['sodium_mg']:.0f} mg 钠 = {s['salt_exact_g']:.2f} g 食盐 (精确 2.542x) | WHO 2.5x = {s['salt_who_g']:.2f} g | 为 WHO 2000 mg 上限的 {s['vs_who_limit_ratio']:.2f}x"
        )
    if "salt_to_sodium" in d:
        s = d["salt_to_sodium"]
        lines.append(
            f"[食盐 -> 钠] {s['salt_g']:.2f} g 食盐 = {s['sodium_exact_mg']:.0f} mg 钠 (精确) | WHO 口径 {s['sodium_who_mg']:.0f} mg | 为 WHO 上限的 {s['vs_who_limit_ratio']:.2f}x"
        )
    if "conversion" in d:
        c = d["conversion"]
        lines.append(
            f"[单位换算] {c['analyte']}: {c['input_value']:.2f} {c['input_unit']} = {c['output_value']:.2f} {c['output_unit']} (系数 {c['factor']})"
        )
    _emit(d, lines, args.json)


def _cmd_sleep(args: argparse.Namespace) -> None:
    d = calc_sleep_metrics(
        tst_min=args.tst_min,
        tib_min=args.tib_min,
        wake_clock=args.wake,
        work_sleep=args.work_sleep,
        work_wake=args.work_wake,
        free_sleep=args.free_sleep,
        free_wake=args.free_wake,
        work_days=args.work_days,
        time_zones=args.time_zones,
        direction=args.direction,
        home_wake=args.home_wake,
    )
    if not d:
        raise ValueError(
            "specify --tst-min/--tib-min, social jetlag clocks, or --time-zones"
        )
    lines: list[str] = []
    if "sleep_efficiency" in d:
        se = d["sleep_efficiency"]
        lines.extend(
            [
                f"[睡眠效率 & CBT-I] TST={se['tst_min']:.0f} min / TIB={se['tib_min']:.0f} min -> SE={se['se_pct']:.1f}%",
                f"  CBT-I 初始卧床窗 : {se['cbti_initial_tib_min']:.0f} min ({se['cbti_initial_window']})",
                f"  周度滴定动作     : {se['weekly_titration']} -> 下一周 TIB={se['next_tib_min']:.0f} min",
            ]
        )
    if "social_jetlag" in d:
        sj = d["social_jetlag"]
        lines.extend(
            [
                f"[社会时差] 工作日 {sj['sd_work_h']:.2f} h (中点 MSW={sj['msw']}) vs 休息日 {sj['sd_free_h']:.2f} h (中点 MSF={sj['msf']}, MSFsc={sj['msf_sc']})",
                f"  Delta_MS = {sj['delta_ms_h']:.2f} h ({sj['delta_ms_min']:.0f} min) | 起床偏移 {sj['wake_shift_h']:.2f} h | {sj['risk_flag']}",
            ]
        )
    if "jetlag" in d:
        jl = d["jetlag"]
        lines.extend(
            [
                f"[跨时区相移] {jl['direction']}, 跨越 {jl['time_zones']} 时区 | 出发地 CBTmin={jl['home_cbtmin']} -> 目的地首日 CBTmin={jl['dest_day1_cbtmin']}",
                f"  适应天数估 : 自然光照 {jl['days_natural']:.1f} d | 保守 {jl['days_conservative']:.1f} d | 定时强光 {jl['days_timed_light']:.1f} d",
                f"  光照指令   : {jl['light_guidance']}",
            ]
        )
    _emit(d, lines, args.json)


def _cmd_caffeine(args: argparse.Namespace) -> None:
    doses = [_parse_dose_arg(raw) for raw in (args.dose or [])]
    if not doses and args.cutoff_dose is None:
        raise ValueError("provide at least one --dose HH:MM:MG or --cutoff-dose MG")
    d = calc_caffeine_schedule(
        doses=doses,
        bedtime=args.bedtime,
        half_life_h=args.half_life,
        target_mg=args.target_mg,
        cutoff_dose_mg=args.cutoff_dose,
    )
    lines = [
        f"[咖啡因消除曲线] 入睡 {d['bedtime']} | 日总摄入 {d['total_daily_intake_mg']:.0f} mg ({'超过 400 mg 安全上限' if d['exceeds_400mg_cap'] else '低于 400 mg 安全上限'}) | t1/2={args.half_life:.1f} h"
    ]
    for item in d["primary"]["breakdown"]:
        lines.append(
            f"  {item['time']} ({item['dose_mg']:.0f} mg, 经 {item['elapsed_h']:.1f} h) -> 睡前残余 {item['residual_mg']:.1f} mg"
        )
    s = d["sensitivity_4_5_7h_mg"]
    lines.extend(
        [
            f"  睡前总残余 : {d['primary']['total_residual_mg']:.1f} mg (三档敏感度: 4h={s['4h']:.1f} mg | 5h={s['5h']:.1f} mg | 7h={s['7h']:.1f} mg)",
            f"  截止时间   : 单剂 {d['cutoff_reference_dose_mg']:.0f} mg 降至 <{d['cutoff_target_mg']:.0f} mg 需提前 {d['cutoff_lead_hours']:.2f} h -> 最晚饮用 {d['latest_cutoff_clock']}",
        ]
    )
    _emit(d, lines, args.json)


def _cmd_hr(args: argparse.Namespace) -> None:
    d = calc_hr_and_mets(
        age_y=args.age,
        hr_rest=args.hr_rest,
        weight_kg=args.weight,
        met=args.met,
        target_kcal=args.target_kcal,
        duration_min=args.duration_min,
        include_table=args.table,
    )
    lines = [
        f"[心率区间] 年龄 {d['age_y']} 岁 | 静息心率 {d['hr_rest_bpm']} bpm | Tanaka HRmax={d['hrmax_tanaka_bpm']:.1f} bpm (Fox {d['hrmax_fox_bpm']:.1f}) | HRR={d['hrr_bpm']:.1f} bpm"
    ]
    for z in d["zones"]:
        lines.append(
            f"  {z['name']:18s} ({z['pct_range']:7s}): Karvonen {z['karvonen_bpm'][0]:5.1f}-{z['karvonen_bpm'][1]:5.1f} bpm | %HRmax {z['hrmax_bpm'][0]:5.1f}-{z['hrmax_bpm'][1]:5.1f} bpm"
        )
    m = d["mets"]
    lines.append(
        f"[METs 能耗] {m['weight_kg']:.1f} kg @ {m['met']:.1f} METs -> 消耗 {m['target_kcal']:.0f} kcal: 总耗时 {m['gross_minutes_for_target']:.1f} min | 净增量耗时 {m['net_minutes_for_target']:.1f} min (扣 28% 代偿后净 TEE 增益 {m['tee_gain_after_28pct_comp_kcal']:.1f} kcal)"
    )
    if "duration_min" in m:
        lines.append(
            f"  指定时长 {m['duration_min']:.1f} min -> 总消耗 {m['duration_gross_kcal']:.1f} kcal | 净增量 {m['duration_net_kcal']:.1f} kcal"
        )
    if "compendium_table" in d:
        lines.append("  2024 Compendium 常见运动消耗目标热量时长对照:")
        for row in d["compendium_table"]:
            lines.append(
                f"    [{row['code']}] {row['name']:28s} ({row['met']:4.1f} MET): 总 {row['gross_min']:4.1f} min | 净 {row['net_min']:4.1f} min"
            )
    _emit(d, lines, args.json)


def _cmd_ergo(args: argparse.Namespace) -> None:
    d = calc_ergo(
        height_cm=args.height,
        shoe_cm=args.shoe_cm,
        kb_cm=args.kb_cm,
        fixed_desk_cm=args.fixed_desk_cm,
        monitor_inch=args.monitor_inch,
        neck_angle_deg=args.neck_angle,
        work_hours=args.work_hours,
    )
    if not d:
        raise ValueError("specify --height and/or --neck-angle")
    lines: list[str] = []
    if "cervical" in d:
        c = d["cervical"]
        lines.append(
            f"[颈椎前倾负荷] {c['angle_deg']:.0f}° -> {c['load_lb']:.1f} lb = {c['load_kg']:.2f} kg ({c['multiplier_vs_neutral']:.2f}x 中立位) | {c['work_hours']:.1f} h 累积冲量 {c['cumulative_impulse_kgh']:.1f} kg·h"
        )
    if "workstation" in d:
        w = d["workstation"]
        lines.extend(
            [
                f"[工位几何尺寸] 身高 {w['height_cm']:.1f} cm (鞋底 {args.shoe_cm:.1f} cm, 键盘厚 {args.kb_cm:.1f} cm)",
                f"  座高            : {w['seat_h_cm']:.1f} cm | 坐姿肘高 {w['seated_elbow_h_cm']:.1f} cm",
                f"  坐姿桌高        : {w['seated_desk_h_cm']:.1f} cm (比 {args.fixed_desk_cm:g} cm 固定桌低 {w['fixed_75cm_excess_cm']:+.1f} cm)",
                f"  站姿桌高        : {w['standing_desk_h_cm']:.1f} cm (站姿肘高 {w['standing_elbow_h_cm']:.1f} cm)",
                f"  显示器顶边(坐/站): {w['monitor_top_seated_cm']:.1f} cm / {w['monitor_top_standing_cm']:.1f} cm (高出坐姿桌面 {w['monitor_above_seated_desk_cm']:.1f} cm)",
                f"  建议视距与俯角  : {w['view_dist_cm'][0]:.0f}-{w['view_dist_cm'][1]:.0f} cm (中值 {w['arm_dist_cm']:.0f} cm) | 视中心俯角 {w['gaze_angle_deg']:.1f}°",
            ]
        )
    _emit(d, lines, args.json)


def _cmd_noise(args: argparse.Namespace) -> None:
    segs = [_parse_segment_arg(s) for s in (args.segment or [])]
    if args.level is None and not segs:
        raise ValueError("specify --level DBA and/or repeatable --segment DBA:HOURS")
    d = calc_noise(level_dba=args.level, segments=segs or None)
    lines: list[str] = []
    if "single_level" in d:
        s = d["single_level"]
        lines.append(
            f"[声压安全时长] {s['level_dba']:.1f} dBA -> NIOSH 日限 {s['niosh_daily_human']} ({s['niosh_daily_hours']:.2f} h) | WHO-ITU 周限 {s['who_weekly_human']} ({s['who_weekly_hours']:.2f} h/wk)"
        )
    if "dose" in d:
        ds = d["dose"]
        lines.append("[累积声压剂量]")
        for seg in ds["segments"]:
            lines.append(
                f"  {seg['level_dba']:5.1f} dBA × {seg['hours']:4.1f} h -> NIOSH 日剂量 {seg['niosh_daily_pct']:6.1f}% | WHO 周剂量 {seg['who_weekly_pct']:6.1f}%"
            )
        lines.append(
            f"  合计: NIOSH 日剂量 {ds['niosh_daily_dose_pct']:.1f}% ({ds['niosh_status']}) | WHO 周剂量 {ds['who_weekly_dose_pct']:.1f}% ({ds['who_status']})"
        )
    _emit(d, lines, args.json)


def _cmd_hrv(args: argparse.Namespace) -> None:
    series = _parse_float_csv(args.baseline) if args.baseline else None
    d = calc_hrv_triage(
        baseline_series=series,
        mean_rmssd=args.mean,
        sd_rmssd=args.sd,
        today_rmssd=args.today,
        rhr_bpm=args.rhr,
        rhr_mean_bpm=args.rhr_mean,
        rolling_7d_rmssd=args.rolling_7d,
    )
    lines = [
        f"[HRV 个人基线] RMSSD 均值={d['mean_rmssd_ms']:.2f} ms, SD={d['sd_rmssd_ms']:.2f} ms (CV={d['cv_pct']:.1f}%)",
        f"  SWC 正常带 (+/-0.5 SD): {d['swc_band_ms'][0]:.1f}-{d['swc_band_ms'][1]:.1f} ms | 黄灯 (-1.0 SD): <{d['yellow_cut_ms']:.1f} ms | 红灯 (-1.5 SD): <{d['red_cut_ms']:.1f} ms",
    ]
    if "triage" in d:
        t = d["triage"]
        rhr_str = (
            f" | RHR 偏移 {t['delta_rhr_bpm']:+.1f} bpm"
            if t["delta_rhr_bpm"] is not None
            else ""
        )
        lines.append(
            f"  当日读数 {t['today_rmssd_ms']:.1f} ms ({t['delta_pct']:+.1f}%, z={t['z_score']:+.2f}){rhr_str} -> {t['zone']}"
        )
    _emit(d, lines, args.json)


def _cmd_screen(args: argparse.Namespace) -> None:
    p_items = _parse_int_csv(args.phq9) if args.phq9 else None
    g_items = _parse_int_csv(args.gad7) if args.gad7 else None
    d = calc_mental_screen(
        phq9_items=p_items,
        gad7_items=g_items,
        duration_weeks=args.duration_weeks,
        generalized_anhedonia=args.anhedonia,
        functional_impairment=args.impairment,
    )
    lines = ["[心理自筛与分诊]"]
    if d["phq9"]:
        p = d["phq9"]
        lines.append(
            f"  PHQ-9 : {p['total']}/27 ({p['severity_zh']}, 阳性={p['screen_positive']}, 第9题={p['item9_score']}, 危机红旗={p['item9_crisis_flag']})"
        )
    if d["gad7"]:
        g = d["gad7"]
        lines.append(
            f"  GAD-7 : {g['total']}/21 ({g['severity_zh']}, 阳性={g['screen_positive']})"
        )
    lines.extend(
        [
            f"  分诊级别 : {d['triage_level']}",
            f"  建议路径 : {d['recommended_action']}",
            f"  危机热线 : {d['crisis_hotline']} | 说明: {d['note']}",
        ]
    )
    _emit(d, lines, args.json)


def _cmd_checkup(args: argparse.Namespace) -> None:
    d = calc_checkup(
        age_y=args.age,
        sex=args.sex,
        scr_umol_l=args.scr_umol,
        scys_mg_l=args.scys,
        tc_mmol=args.tc,
        ldl_mmol=args.ldl,
        hdl_mmol=args.hdl,
        tg_mmol=args.tg,
        ast_u_l=args.ast,
        alt_u_l=args.alt,
        plt_10e9_l=args.plt,
    )
    if not d:
        raise ValueError(
            "provide --scr-umol (with --age/--sex), lipids (--tc/--ldl/--hdl/--tg), or FIB-4 (--age/--ast/--alt/--plt)"
        )
    lines: list[str] = []
    if "egfr" in d:
        e = d["egfr"]
        lines.append(
            f"[CKD-EPI 2021 eGFR] Scr={e['scr_umol_l']:.1f} umol/L ({e['scr_mg_dl']:.2f} mg/dL) -> eGFRcr = {e['egfr_cr']:.1f} mL/min/1.73m^2"
        )
        if "egfr_cr_cys" in e:
            lines.append(
                f"  联合胱抑素 C ({e['scys_mg_l']:.2f} mg/L) -> eGFRcr-cys = {e['egfr_cr_cys']:.1f} mL/min/1.73m^2"
            )
    if "lipids" in d:
        lp = d["lipids"]
        lines.append(
            f"[进阶血脂] non-HDL-C = {lp['non_hdl_mmol']:.2f} mmol/L ({lp['non_hdl_mgdl']:.1f} mg/dL) | Remnant-C = {lp['remnant_mmol']:.2f} mmol/L ({lp['remnant_mgdl']:.1f} mg/dL) | TG/HDL-C = {lp['tg_hdl_ratio']:.2f}"
        )
    if "fib4" in d:
        f = d["fib4"]
        lines.append(
            f"[FIB-4 肝纤维化初筛] Age {f['age_y']}, AST {f['ast_u_l']:.0f}, ALT {f['alt_u_l']:.0f}, PLT {f['plt_10e9_l']:.0f} -> FIB-4 = {f['fib4']:.2f} ({f['risk_tier']})"
        )
    _emit(d, lines, args.json)


def build_parser() -> argparse.ArgumentParser:
    """Build the 12-subcommand CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="arith.py",
        description="程序员的健康指南 (HLT-01..16) 命令行健康算术计算器（纯标准库）",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add_json(p: argparse.ArgumentParser) -> None:
        p.add_argument("--json", action="store_true", help="输出结构化 JSON")

    # 1. bmr
    p1 = sub.add_parser("bmr", help="BMR / TDEE / 减脂安全窗口 / Hall 动态减重")
    p1.add_argument("--weight", type=float, required=True, help="体重 (kg)")
    p1.add_argument("--height", type=float, required=True, help="身高 (cm)")
    p1.add_argument("--age", type=int, required=True, help="年龄 (岁)")
    p1.add_argument("--sex", choices=("male", "female"), required=True, help="性别")
    p1.add_argument(
        "--body-fat", type=float, help="体脂率 (%%)，提供则算 Katch-McArdle"
    )
    p1.add_argument("--waist", type=float, help="腰围 (cm)，提供则算腰高比 WHtR")
    p1.add_argument("--pal", type=float, default=1.2, help="活动系数 PAL (默认 1.2)")
    p1.add_argument(
        "--deficit", type=float, default=400.0, help="日缺口 kcal/d (默认 400)"
    )
    p1.add_argument("--weeks", type=int, default=12, help="推演周数 (默认 12)")
    add_json(p1)
    p1.set_defaults(func=_cmd_bmr)

    # 2. gl
    p2 = sub.add_parser("gl", help="血糖负荷 GL / 宏量营养素分配 / TEF / WHO 糖上限")
    p2.add_argument("--gi", type=float, help="食物升糖指数 GI (葡萄糖=100)")
    p2.add_argument("--carb", type=float, help="单份可利用碳水 (g)")
    p2.add_argument("--weight", type=float, help="体重 (kg)")
    p2.add_argument("--kcal", type=float, help="日目标热量 (kcal/d)")
    p2.add_argument(
        "--protein-gkg", type=float, default=1.4, help="蛋白 g/kg (默认 1.4)"
    )
    p2.add_argument(
        "--fat-pct", type=float, default=28.0, help="脂肪供能比 %% (默认 28)"
    )
    p2.add_argument("--protein-pct", type=float, help="显式蛋白供能比 %%")
    p2.add_argument("--carb-pct", type=float, help="显式碳水供能比 %%")
    add_json(p2)
    p2.set_defaults(func=_cmd_gl)

    # 3. budget
    p3 = sub.add_parser("budget", help="周热量均值回归与聚餐次日糖原/钠储水拆解")
    p3.add_argument(
        "--target", type=float, default=2000.0, help="日预算 kcal (默认 2000)"
    )
    p3.add_argument(
        "--days", type=str, help="7 天日摄入逗号分隔，如 1850,1850,...,2800,1900"
    )
    p3.add_argument(
        "--surplus-kcal", type=float, default=800.0, help="单次聚餐净盈余 kcal"
    )
    p3.add_argument("--extra-glycogen-g", type=float, default=250.0, help="新增糖原 g")
    p3.add_argument(
        "--extra-sodium-mg", type=float, default=3000.0, help="额外钠摄入 mg"
    )
    p3.add_argument(
        "--ecf-retain-ratio", type=float, default=0.59, help="次日细胞外液滞留比"
    )
    p3.add_argument("--gi-bulk-kg", type=float, default=0.25, help="胃肠残余物 kg")
    p3.add_argument("--alcohol-ml", type=float, help="饮酒体积 ml")
    p3.add_argument("--abv", type=float, default=5.0, help="酒精度 %% ABV")
    add_json(p3)
    p3.set_defaults(func=_cmd_budget)

    # 4. metabolic
    p4 = sub.add_parser(
        "metabolic", help="脂肪肝减重里程碑 / 钠盐换算 / 生化 SI<->mg/dL"
    )
    p4.add_argument("--weight", type=float, help="当前体重 (kg)")
    p4.add_argument("--weekly-loss", type=float, default=0.5, help="周减重速率 kg/周")
    p4.add_argument("--lean", action="store_true", help="亚洲瘦型脂肪肝模式 (3%%/5%%)")
    p4.add_argument("--sodium-mg", type=float, help="钠摄入量 (mg) -> 食盐 (g)")
    p4.add_argument("--salt-g", type=float, help="食盐摄入量 (g) -> 钠 (mg)")
    p4.add_argument(
        "--analyte",
        choices=("glucose", "cholesterol", "tg", "uric_acid"),
        help="待换算生化指标",
    )
    p4.add_argument("--value", type=float, help="指标数值")
    p4.add_argument("--unit", choices=("si", "mgdl"), default="si", help="输入单位")
    add_json(p4)
    p4.set_defaults(func=_cmd_metabolic)

    # 5. sleep
    p5 = sub.add_parser("sleep", help="睡眠效率 SE / CBT-I / 社会时差 / 跨时区相移")
    p5.add_argument("--tst-min", type=float, help="实际睡眠时长 TST (min)")
    p5.add_argument("--tib-min", type=float, help="卧床总时长 TIB (min)")
    p5.add_argument("--wake", default="07:00", help="固定起床时间 HH:MM (默认 07:00)")
    p5.add_argument("--work-sleep", help="工作日入睡 HH:MM")
    p5.add_argument("--work-wake", help="工作日醒来 HH:MM")
    p5.add_argument("--free-sleep", help="休息日入睡 HH:MM")
    p5.add_argument("--free-wake", help="休息日醒来 HH:MM")
    p5.add_argument("--work-days", type=int, default=5, help="每周工作日天数 (默认 5)")
    p5.add_argument("--time-zones", type=int, help="跨越时区数")
    p5.add_argument(
        "--direction", choices=("east", "west"), default="east", help="飞行方向"
    )
    p5.add_argument("--home-wake", default="07:00", help="出发地习惯起床 HH:MM")
    add_json(p5)
    p5.set_defaults(func=_cmd_sleep)

    # 6. caffeine
    p6 = sub.add_parser("caffeine", help="咖啡因一级消除曲线与睡前截止时间反算")
    p6.add_argument("--dose", action="append", help="剂次 HH:MM:MG，可重复指定")
    p6.add_argument("--bedtime", default="23:00", help="入睡时间 HH:MM (默认 23:00)")
    p6.add_argument(
        "--half-life", type=float, default=5.0, help="血浆半衰期 h (默认 5.0)"
    )
    p6.add_argument(
        "--target-mg", type=float, default=50.0, help="睡前残余阈值 mg (默认 50)"
    )
    p6.add_argument("--cutoff-dose", type=float, help="反算截止时间用单剂 mg")
    add_json(p6)
    p6.set_defaults(func=_cmd_caffeine)

    # 7. hr
    p7 = sub.add_parser("hr", help="Tanaka HRmax / Karvonen Zone 1-5 / METs 能耗")
    p7.add_argument("--age", type=int, required=True, help="年龄 (岁)")
    p7.add_argument("--hr-rest", type=int, default=62, help="静息心率 bpm (默认 62)")
    p7.add_argument("--weight", type=float, default=75.0, help="体重 kg (默认 75)")
    p7.add_argument("--met", type=float, default=7.5, help="运动 METs (默认 7.5 慢跑)")
    p7.add_argument(
        "--target-kcal", type=float, default=300.0, help="目标消耗 kcal (默认 300)"
    )
    p7.add_argument("--duration-min", type=float, help="指定运动时长 min 计算消耗")
    p7.add_argument("--table", action="store_true", help="附加 8 项常见运动时长对照表")
    add_json(p7)
    p7.set_defaults(func=_cmd_hr)

    # 8. ergo
    p8 = sub.add_parser("ergo", help="颈椎前倾负荷 (Hansraj) 与按身高推算工位几何尺寸")
    p8.add_argument("--height", type=float, help="身高 cm (如 160-190)")
    p8.add_argument("--shoe-cm", type=float, default=2.5, help="鞋底厚 cm (默认 2.5)")
    p8.add_argument("--kb-cm", type=float, default=2.5, help="键盘厚 cm (默认 2.5)")
    p8.add_argument("--fixed-desk-cm", type=float, default=75.0, help="固定办公桌高 cm")
    p8.add_argument(
        "--monitor-inch", type=float, default=27.0, help="主屏对角线英寸 (默认 27)"
    )
    p8.add_argument("--neck-angle", type=float, help="颈椎前倾角 (0-60 度)")
    p8.add_argument(
        "--work-hours", type=float, default=8.0, help="日工作时长 h (默认 8)"
    )
    add_json(p8)
    p8.set_defaults(func=_cmd_ergo)

    # 9. noise
    p9 = sub.add_parser("noise", help="NIOSH 3 dB 交换率安全聆听时长与日/周声压剂量")
    p9.add_argument("--level", type=float, help="单声压级 dBA 查询安全时长")
    p9.add_argument("--segment", action="append", help="分段暴露 DBA:HOURS，可重复指定")
    add_json(p9)
    p9.set_defaults(func=_cmd_noise)

    # 10. hrv
    p10 = sub.add_parser(
        "hrv", help="个人 HRV (RMSSD) 滚动基线、SWC 与红灯 z-score 分诊"
    )
    p10.add_argument("--baseline", type=str, help="个人 RMSSD 历史序列 (逗号分隔 ms)")
    p10.add_argument("--mean", type=float, help="个人 RMSSD 基线均值 ms")
    p10.add_argument("--sd", type=float, help="个人 RMSSD 基线标准差 ms")
    p10.add_argument("--today", type=float, help="当日 RMSSD 读数 ms")
    p10.add_argument("--rhr", type=float, help="当日静息心率 bpm")
    p10.add_argument("--rhr-mean", type=float, help="个人静息心率基线均值 bpm")
    p10.add_argument("--rolling-7d", type=float, help="近 7 天 RMSSD 滑动均值 ms")
    add_json(p10)
    p10.set_defaults(func=_cmd_hrv)

    # 11. screen
    p11 = sub.add_parser("screen", help="PHQ-9 / GAD-7 自动分档与第 9 题 P0 危机硬覆盖")
    p11.add_argument(
        "--phq9", type=str, help="PHQ-9 逐题得分 (9 个 0-3 整数，逗号分隔)"
    )
    p11.add_argument(
        "--gad7", type=str, help="GAD-7 逐题得分 (7 个 0-3 整数，逗号分隔)"
    )
    p11.add_argument("--duration-weeks", type=float, default=2.0, help="持续周数")
    p11.add_argument("--anhedonia", action="store_true", help="是否跨场景泛化快感缺失")
    p11.add_argument("--impairment", action="store_true", help="是否伴日常功能显著受损")
    add_json(p11)
    p11.set_defaults(func=_cmd_screen)

    # 12. checkup
    p12 = sub.add_parser(
        "checkup", help="CKD-EPI 2021 eGFR / non-HDL-C / 残粒胆固醇 / FIB-4"
    )
    p12.add_argument("--age", type=int, help="年龄 (岁)")
    p12.add_argument("--sex", choices=("male", "female"), help="性别")
    p12.add_argument("--scr-umol", type=float, help="血清肌酐 Scr (umol/L)")
    p12.add_argument("--scys", type=float, help="血清胱抑素 C (mg/L)")
    p12.add_argument("--tc", type=float, help="总胆固醇 TC (mmol/L)")
    p12.add_argument("--ldl", type=float, help="低密度脂蛋白 LDL-C (mmol/L)")
    p12.add_argument("--hdl", type=float, help="高密度脂蛋白 HDL-C (mmol/L)")
    p12.add_argument("--tg", type=float, help="甘油三酯 TG (mmol/L)")
    p12.add_argument("--ast", type=float, help="天冬氨酸氨基转移酶 AST (U/L)")
    p12.add_argument("--alt", type=float, help="丙氨酸氨基转移酶 ALT (U/L)")
    p12.add_argument("--plt", type=float, help="血小板计数 PLT (10^9/L)")
    add_json(p12)
    p12.set_defaults(func=_cmd_checkup)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for CLI execution."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.func(args)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
