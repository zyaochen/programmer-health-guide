"""Unit tests for tools/arith.py asserting zero drift from HLT-01..16 calculations.

Run with: python3 -m unittest discover -s tools
"""

from __future__ import annotations

import io
import json
import unittest
from contextlib import redirect_stdout

import arith

ENGINEER_A_RMSSD_30D = [
    48.0,
    52.0,
    50.0,
    44.0,
    56.0,
    51.0,
    49.0,
    43.0,
    57.0,
    50.0,
    53.0,
    47.0,
    42.0,
    58.0,
    50.0,
    54.0,
    46.0,
    45.0,
    55.0,
    50.0,
    60.0,
    40.0,
    52.0,
    48.0,
    59.0,
    41.0,
    51.0,
    49.0,
    56.0,
    44.0,
]


def run_cli_json(argv: list[str]) -> dict:
    """Invoke arith.main with --json and parse stdout JSON."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = arith.main([*argv, "--json"])
    if rc != 0:
        raise AssertionError(f"CLI exited with {rc} for {argv}")
    return json.loads(buf.getvalue())


class ArithChapterParityTests(unittest.TestCase):
    """Assert exact numerical alignment with HLT-01..16 book calculations."""

    def test_01_bmr_male_and_female_profiles(self) -> None:
        male = arith.calc_bmr_profile(
            weight_kg=78.0,
            height_cm=175.0,
            age_y=30,
            sex="male",
            pal=1.2,
            body_fat_pct=26.0,
            waist_cm=91.0,
            deficit_kcal=400.0,
            weeks=12,
        )
        self.assertEqual(male["bmi"], 25.47)
        self.assertEqual(male["ffm_kg"], 57.72)
        self.assertEqual(male["bmr_mifflin_st_jeor"], 1728.75)
        self.assertEqual(male["bmr_roza_shizgal"], 1802.84)
        self.assertEqual(male["bmr_katch_mcardle"], 1616.75)
        self.assertEqual(male["tdee_kcal"], 2074.5)
        self.assertEqual(male["tdee_pal145_kcal"], 2506.7)
        self.assertEqual(male["static_loss_kg"], 4.36)
        self.assertEqual(male["hall_dynamic_loss_kg"], 2.47)
        self.assertEqual(male["hall_steady_state_kg"], 16.74)
        self.assertEqual(male["whtr"], 0.52)

        female = arith.calc_bmr_profile(
            weight_kg=58.0,
            height_cm=163.0,
            age_y=28,
            sex="female",
            pal=1.2,
            body_fat_pct=28.0,
            waist_cm=74.0,
            deficit_kcal=350.0,
            weeks=12,
        )
        self.assertEqual(female["bmi"], 21.83)
        self.assertEqual(female["bmr_mifflin_st_jeor"], 1297.75)
        self.assertEqual(female["bmr_roza_shizgal"], 1367.65)
        self.assertEqual(female["bmr_katch_mcardle"], 1272.02)
        self.assertEqual(female["tdee_kcal"], 1557.3)
        self.assertEqual(female["tdee_pal145_kcal"], 1881.7)
        self.assertIn("低于 BMR", female["window_note"])

    def test_02_gl_macros_and_tef(self) -> None:
        wm_small = arith.calc_gl(76.0, 10.2)
        wm_half = arith.calc_gl(76.0, 68.0)
        rice = arith.calc_gl(73.0, 39.0)
        self.assertAlmostEqual(wm_small["gl"], 7.75, places=2)
        self.assertEqual(wm_small["gl_tier"], "低 GL")
        self.assertAlmostEqual(wm_half["gl"], 51.68, places=2)
        self.assertEqual(wm_half["gl_tier"], "高 GL")
        self.assertAlmostEqual(rice["gl"], 28.47, places=2)

        cut = arith.calc_macros_and_tef(
            total_kcal=1800.0, weight_kg=75.0, protein_g_per_kg=1.4, fat_pct=28.0
        )
        self.assertEqual(cut["protein_g"], 105.0)
        self.assertEqual(cut["protein_kcal"], 420.0)
        self.assertEqual(cut["fat_kcal"], 504.0)
        self.assertEqual(cut["fat_g"], 56.0)
        self.assertEqual(cut["carb_kcal"], 876.0)
        self.assertEqual(cut["carb_g"], 219.0)
        self.assertEqual(cut["who_free_sugar_10pct_g"], 45.0)
        self.assertEqual(cut["who_free_sugar_5pct_g"], 22.5)

        hp = arith.calc_macros_and_tef(
            total_kcal=1800.0, protein_pct=25.0, carb_pct=45.0, fat_pct=30.0
        )
        hc = arith.calc_macros_and_tef(
            total_kcal=1800.0, protein_pct=12.0, carb_pct=60.0, fat_pct=28.0
        )
        self.assertAlmostEqual(hp["tef_mid_kcal"], 181.4, places=1)
        self.assertAlmostEqual(hc["tef_mid_kcal"], 142.6, places=1)
        self.assertAlmostEqual(hp["tef_mid_kcal"] - hc["tef_mid_kcal"], 38.8, places=1)

    def test_03_weekly_budget_and_overnight_weight_split(self) -> None:
        managed = arith.calc_weekly_budget(
            target_daily_kcal=2000.0,
            daily_intakes=[1850, 1850, 1850, 1850, 1850, 2800, 1900],
            surplus_kcal=800.0,
            extra_glycogen_g=250.0,
            extra_sodium_mg=3000.0,
            alcohol_ml=100.0,
            abv_pct=52.0,
        )
        self.assertEqual(managed["weekly"]["actual_weekly_kcal"], 13950.0)
        self.assertEqual(managed["weekly"]["actual_daily_avg_kcal"], 1992.9)
        self.assertEqual(managed["weekly"]["weekly_diff_kcal"], -50.0)

        ov = managed["overnight_split"]
        self.assertEqual(ov["max_fat_gain_kg"], 0.104)
        self.assertEqual(ov["glycogen_plus_water_kg"], 1.0)
        self.assertEqual(ov["extra_sodium_mmol"], 130.5)
        self.assertEqual(ov["theoretical_isotonic_l"], 0.93)
        self.assertEqual(ov["retained_ecf_kg"], 0.55)
        self.assertEqual(ov["total_scale_jump_kg"], 1.9)
        self.assertEqual(ov["non_fat_share_pct"], 94.5)

        self.assertEqual(managed["alcohol"]["ethanol_g"], 41.03)
        self.assertEqual(managed["alcohol"]["ethanol_kcal"], 287.2)

    def test_04_metabolic_milestones_sodium_and_units(self) -> None:
        d = arith.calc_metabolic(
            weight_kg=80.0,
            weekly_loss_kg=0.5,
            sodium_mg=4200.0,
            analyte="uric_acid",
            value=420.0,
            unit="si",
        )
        ms = d["masld_milestones"]
        self.assertEqual(
            [(m["pct"], m["loss_kg"], m["weeks"]) for m in ms],
            [
                (5.0, 4.0, 8.0),
                (7.0, 5.6, 11.2),
                (10.0, 8.0, 16.0),
            ],
        )
        self.assertEqual(d["sodium_to_salt"]["salt_exact_g"], 10.68)
        self.assertEqual(d["sodium_to_salt"]["salt_who_g"], 10.5)
        self.assertEqual(d["sodium_to_salt"]["vs_who_limit_ratio"], 2.1)
        self.assertEqual(d["conversion"]["output_value"], 7.06)

        glu = arith.calc_metabolic(analyte="glucose", value=6.1, unit="si")
        self.assertAlmostEqual(glu["conversion"]["output_value"], 109.92, places=2)
        tg = arith.calc_metabolic(analyte="tg", value=150.0, unit="mgdl")
        self.assertAlmostEqual(tg["conversion"]["output_value"], 1.69, places=2)

    def test_05_06_07_sleep_efficiency_sjl_and_jetlag(self) -> None:
        d = arith.calc_sleep_metrics(
            tst_min=360.0,
            tib_min=510.0,
            wake_clock="07:00",
            work_sleep="00:30",
            work_wake="07:30",
            free_sleep="03:00",
            free_wake="11:30",
            time_zones=8,
            direction="east",
            home_wake="07:00",
        )
        se = d["sleep_efficiency"]
        self.assertEqual(se["se_pct"], 70.6)
        self.assertEqual(se["cbti_initial_tib_min"], 360.0)
        self.assertEqual(se["cbti_initial_window"], "01:00-07:00")

        sj = d["social_jetlag"]
        self.assertEqual(sj["msw"], "04:00")
        self.assertEqual(sj["msf"], "07:15")
        self.assertEqual(sj["msf_sc"], "06:43")
        self.assertEqual(sj["delta_ms_h"], 3.25)
        self.assertEqual(sj["delta_ms_min"], 195.0)

        jl = d["jetlag"]
        self.assertEqual(jl["home_cbtmin"], "04:30")
        self.assertEqual(jl["dest_day1_cbtmin"], "12:30")
        self.assertEqual(jl["days_natural"], 8.4)
        self.assertEqual(jl["days_timed_light"], 5.3)

    def test_06_caffeine_kinetics_and_cutoff(self) -> None:
        d = arith.calc_caffeine_schedule(
            doses=[("09:30", 150.0), ("15:00", 150.0)],
            bedtime="23:00",
            half_life_h=5.0,
            target_mg=50.0,
        )
        self.assertEqual(d["total_daily_intake_mg"], 300.0)
        self.assertFalse(d["exceeds_400mg_cap"])
        self.assertEqual(d["primary"]["total_residual_mg"], 72.6)
        self.assertEqual(
            d["sensitivity_4_5_7h_mg"], {"4h": 52.0, "5h": 72.6, "7h": 107.3}
        )
        self.assertAlmostEqual(d["cutoff_lead_hours"], 7.92, places=2)
        self.assertEqual(d["latest_cutoff_clock"], "15:05")

    def test_08_hr_tanaka_karvonen_and_mets(self) -> None:
        d = arith.calc_hr_and_mets(
            age_y=30,
            hr_rest=62,
            weight_kg=75.0,
            met=7.5,
            target_kcal=300.0,
            duration_min=32.0,
            include_table=True,
        )
        self.assertEqual(d["hrmax_tanaka_bpm"], 187.0)
        self.assertEqual(d["hrmax_fox_bpm"], 190.0)
        self.assertEqual(d["hrr_bpm"], 125.0)
        # Zone 2 (60-70% HRR): 62 + 0.6*125 = 137.0; 62 + 0.7*125 = 149.5
        self.assertEqual(d["zones"][1]["karvonen_bpm"], [137.0, 149.5])
        self.assertEqual(d["mets"]["gross_minutes_for_target"], 32.0)
        self.assertEqual(d["mets"]["net_minutes_for_target"], 36.9)
        self.assertEqual(d["mets"]["duration_gross_kcal"], 300.0)
        self.assertEqual(d["mets"]["duration_net_kcal"], 260.0)
        self.assertEqual(d["mets"]["tee_gain_after_28pct_comp_kcal"], 216.0)
        self.assertEqual(len(d["compendium_table"]), 8)

    def test_10_11_ergo_neck_load_and_workstation(self) -> None:
        d = arith.calc_ergo(height_cm=175.0, neck_angle_deg=45.0, work_hours=8.0)
        c = d["cervical"]
        self.assertEqual(c["load_lb"], 49.0)
        self.assertEqual(c["load_kg"], 22.23)
        self.assertEqual(c["multiplier_vs_neutral"], 4.45)

        w = d["workstation"]
        self.assertEqual(w["seat_h_cm"], 46.2)
        self.assertEqual(w["seated_elbow_h_cm"], 71.6)
        self.assertEqual(w["seated_desk_h_cm"], 69.1)
        self.assertEqual(w["fixed_75cm_excess_cm"], 5.9)
        self.assertEqual(w["standing_desk_h_cm"], 109.4)
        self.assertEqual(w["monitor_top_seated_cm"], 122.1)
        self.assertEqual(w["view_dist_cm"], [59.5, 73.5])
        self.assertEqual(w["gaze_angle_deg"], 15.8)

    def test_12_noise_niosh_and_who(self) -> None:
        d = arith.calc_noise(
            level_dba=94.0,
            segments=[(88.0, 1.0), (85.0, 3.0), (82.0, 1.0)],
        )
        self.assertEqual(d["single_level"]["niosh_daily_hours"], 1.0)
        self.assertEqual(d["single_level"]["niosh_daily_human"], "1 h")
        self.assertEqual(d["dose"]["niosh_daily_dose_pct"], 68.8)

        who_wk = arith.calc_noise(segments=[(88.0, 5.0), (85.0, 15.0), (82.0, 9.0)])
        self.assertEqual(who_wk["dose"]["who_weekly_dose_pct"], 234.1)

        anc_day = arith.calc_noise(segments=[(74.0, 1.0), (70.0, 3.0), (70.0, 1.0)])
        self.assertEqual(anc_day["dose"]["niosh_daily_dose_pct"], 2.5)
        anc_wk = arith.calc_noise(segments=[(74.0, 5.0), (70.0, 24.0)])
        self.assertEqual(anc_wk["dose"]["who_weekly_dose_pct"], 9.1)

    def test_14_hrv_personal_baseline_and_triage(self) -> None:
        red = arith.calc_hrv_triage(
            baseline_series=ENGINEER_A_RMSSD_30D,
            today_rmssd=39.0,
            rhr_bpm=64.0,
            rhr_mean_bpm=58.0,
            rolling_7d_rmssd=42.5,
        )
        self.assertEqual(red["mean_rmssd_ms"], 50.0)
        self.assertEqual(red["sd_rmssd_ms"], 5.42)
        self.assertEqual(red["swc_band_ms"], [47.3, 52.7])
        self.assertEqual(red["yellow_cut_ms"], 44.6)
        self.assertEqual(red["red_cut_ms"], 41.9)
        self.assertEqual(red["triage"]["z_score"], -2.03)
        self.assertTrue(red["triage"]["zone"].startswith("RED"))

        green = arith.calc_hrv_triage(
            mean_rmssd=36.0,
            sd_rmssd=4.0,
            today_rmssd=39.0,
            rhr_bpm=61.0,
            rhr_mean_bpm=62.0,
        )
        self.assertEqual(green["triage"]["z_score"], 0.75)
        self.assertTrue(green["triage"]["zone"].startswith("GREEN"))

    def test_15_screen_phq9_gad7_and_item9_hard_override(self) -> None:
        case_b = arith.calc_mental_screen(
            phq9_items=[2, 2, 2, 2, 1, 2, 2, 0, 0],
            gad7_items=[1, 1, 1, 2, 1, 1, 0],
            duration_weeks=3.5,
            generalized_anhedonia=True,
            functional_impairment=True,
        )
        self.assertEqual(case_b["phq9"]["total"], 13)
        self.assertTrue(case_b["phq9"]["screen_positive"])
        self.assertEqual(case_b["gad7"]["total"], 7)
        self.assertIn("P2", case_b["triage_level"])

        # Mandatory P0 crisis hard override even when total PHQ-9 is low (7)
        crisis = arith.calc_mental_screen(
            phq9_items=[1, 1, 1, 1, 0, 1, 1, 0, 1],
            gad7_items=[1, 1, 1, 1, 0, 0, 0],
        )
        self.assertEqual(crisis["phq9"]["total"], 7)
        self.assertTrue(crisis["phq9"]["item9_crisis_flag"])
        self.assertIn("P0", crisis["triage_level"])
        self.assertIn("12356", crisis["recommended_action"])

    def test_16_checkup_ckd_epi_lipids_and_fib4(self) -> None:
        d = arith.calc_checkup(
            age_y=35,
            sex="male",
            scr_umol_l=115.0,
            scys_mg_l=0.78,
            tc_mmol=5.4,
            ldl_mmol=3.1,
            hdl_mmol=1.1,
            tg_mmol=2.4,
            ast_u_l=28.0,
            alt_u_l=48.0,
            plt_10e9_l=230.0,
        )
        self.assertEqual(d["egfr"]["egfr_cr"], 73.4)
        self.assertEqual(d["egfr"]["egfr_cr_cys"], 97.2)
        ckd = arith.calc_checkup(age_y=35, sex="male", scr_umol_l=115.0, scys_mg_l=1.35)
        self.assertEqual(ckd["egfr"]["egfr_cr_cys"], 64.1)
        self.assertEqual(d["lipids"]["non_hdl_mmol"], 4.3)
        self.assertEqual(d["lipids"]["remnant_mmol"], 1.2)
        self.assertEqual(d["lipids"]["tg_hdl_ratio"], 2.18)
        self.assertAlmostEqual(arith.fib4_index(33, 28.0, 48.0, 230.0), 0.58, places=2)
        self.assertAlmostEqual(arith.fib4_index(52, 46.0, 50.0, 165.0), 2.05, places=2)

    def test_cli_all_12_subcommands_json_roundtrip(self) -> None:
        self.assertEqual(
            run_cli_json(
                [
                    "bmr",
                    "--weight",
                    "78",
                    "--height",
                    "175",
                    "--age",
                    "30",
                    "--sex",
                    "male",
                ]
            )["bmr_mifflin_st_jeor"],
            1728.75,
        )
        self.assertEqual(
            run_cli_json(["gl", "--gi", "76", "--carb", "10.2"])["gl"]["gl_tier"],
            "低 GL",
        )
        self.assertEqual(
            run_cli_json(
                [
                    "budget",
                    "--target",
                    "2000",
                    "--days",
                    "1850,1850,1850,1850,1850,2800,1900",
                ]
            )["weekly"]["actual_weekly_kcal"],
            13950.0,
        )
        self.assertEqual(
            run_cli_json(["metabolic", "--sodium-mg", "4200"])["sodium_to_salt"][
                "salt_exact_g"
            ],
            10.68,
        )
        self.assertEqual(
            run_cli_json(["sleep", "--tst-min", "360", "--tib-min", "510"])[
                "sleep_efficiency"
            ]["se_pct"],
            70.6,
        )
        self.assertEqual(
            run_cli_json(
                [
                    "caffeine",
                    "--dose",
                    "09:30:150",
                    "--dose",
                    "15:00:150",
                    "--bedtime",
                    "23:00",
                ]
            )["primary"]["total_residual_mg"],
            72.6,
        )
        self.assertEqual(
            run_cli_json(["hr", "--age", "30", "--hr-rest", "62"])["hrmax_tanaka_bpm"],
            187.0,
        )
        self.assertEqual(
            run_cli_json(["ergo", "--height", "175", "--neck-angle", "30"])["cervical"][
                "load_lb"
            ],
            40.0,
        )
        self.assertEqual(
            run_cli_json(["noise", "--level", "88"])["single_level"][
                "niosh_daily_hours"
            ],
            4.0,
        )
        self.assertTrue(
            run_cli_json(["hrv", "--mean", "50", "--sd", "5.42", "--today", "39"])[
                "triage"
            ]["zone"].startswith("RED")
        )
        self.assertIn(
            "P0",
            run_cli_json(["screen", "--phq9", "0,0,0,0,0,0,0,0,1"])["triage_level"],
        )
        self.assertEqual(
            run_cli_json(
                ["checkup", "--age", "35", "--sex", "male", "--scr-umol", "88"]
            )["egfr"]["egfr_cr"],
            101.2,
        )


if __name__ == "__main__":
    unittest.main()
