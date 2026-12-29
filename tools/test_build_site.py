"""Unit tests for tools/build_site.py and workbench/calc.js formula parity."""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import arith
import build_site


class BuildSiteTest(unittest.TestCase):
    def test_extract_dining_data_matches_book17(self):
        data = build_site.extract_dining_data()
        self.assertEqual(data["totalCategories"], 13)
        self.assertEqual(data["totalItems"], 122)
        lights = {item["light"] for item in data["items"]}
        self.assertEqual(lights, {"green", "yellow", "red"})
        for cat in data["categories"]:
            self.assertGreater(cat["count"], 0)
            self.assertTrue(cat["tip"])

    def test_dining_json_on_disk_is_fresh(self):
        self.assertTrue(build_site.write_dining_json(check_only=True))

    def test_legacy_redirects_created_for_all_chapters(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            n = build_site._write_legacy_redirects(site)
            self.assertEqual(n, 18)
            first = site / "01-metabolism-and-energy-budget" / "index.html"
            self.assertTrue(first.is_file())
            self.assertIn(
                "../notes/01-metabolism-and-energy-budget/", first.read_text()
            )

    def test_workbench_calc_js_parity_with_arith_py(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed in this environment")

        script = """
        const C = require('./workbench/calc.js');
        const out = {
          checkup: C.calcCheckup({
            sex: 'male', age: 35, scr: 88, scys: 0.82,
            tc: 5.4, ldl: 3.1, hdl: 1.1, tg: 2.4,
            ast: 36, alt: 54, plt: 210
          }),
          caffeine: C.calcCaffeine(
            [{ time: '09:30', mg: 150 }, { time: '15:00', mg: 150 }],
            '23:00', 5, 50
          ),
          diet: C.calcDietBudget({
            sex: 'male', age: 30, height: 175, weight: 78,
            bodyFat: 26, pal: 1.45, deficit: 400, weeks: 12,
            proteinPerKg: 1.4, feastSurplus: 800,
            extraGlycogen: 250, extraSodium: 3000
          }),
          ergo: C.calcErgo(175, 30, 75),
          noise: C.calcNoise(88, 2, 1),
          cardio: C.calcCardio(30, 62, 75, 300),
          hrv: C.calcHrv(55, 8, 41, 60, 64),
          screen: C.calcMentalScreen([1, 1, 1, 1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0])
        };
        process.stdout.write(JSON.stringify(out));
        """
        raw = subprocess.check_output(
            [node, "-e", script], cwd=build_site.ROOT, text=True
        )
        js = json.loads(raw)

        py_ck = arith.calc_checkup(
            age_y=35,
            sex="male",
            scr_umol_l=88,
            scys_mg_l=0.82,
            tc_mmol=5.4,
            ldl_mmol=3.1,
            hdl_mmol=1.1,
            tg_mmol=2.4,
            ast_u_l=36,
            alt_u_l=54,
            plt_10e9_l=210,
        )
        self.assertAlmostEqual(
            js["checkup"]["egfr"]["egfrCr"], py_ck["egfr"]["egfr_cr"], places=1
        )
        self.assertAlmostEqual(
            js["checkup"]["egfr"]["egfrCys"], py_ck["egfr"]["egfr_cr_cys"], places=1
        )
        self.assertAlmostEqual(
            js["checkup"]["lipids"]["nonHdl"],
            py_ck["lipids"]["non_hdl_mmol"],
            places=2,
        )
        self.assertAlmostEqual(
            js["checkup"]["fib4"]["fib4"], py_ck["fib4"]["fib4"], places=2
        )

        py_caf = arith.calc_caffeine_schedule(
            [("09:30", 150.0), ("15:00", 150.0)], bedtime="23:00", half_life_h=5.0
        )
        self.assertAlmostEqual(
            js["caffeine"]["bedtimeResidualMg"],
            py_caf["primary"]["total_residual_mg"],
            places=1,
        )
        self.assertEqual(js["caffeine"]["latestCutoff"], py_caf["latest_cutoff_clock"])

        py_bmr = arith.calc_bmr_profile(
            weight_kg=78,
            height_cm=175,
            age_y=30,
            sex="male",
            pal=1.45,
            body_fat_pct=26,
            deficit_kcal=400,
            weeks=12,
        )
        self.assertAlmostEqual(js["diet"]["tdee"], py_bmr["tdee_kcal"], places=1)
        self.assertAlmostEqual(
            js["diet"]["hallLossKg"], py_bmr["hall_dynamic_loss_kg"], places=2
        )

        py_ergo = arith.calc_ergo(height_cm=175, neck_angle_deg=30)
        self.assertAlmostEqual(
            js["ergo"]["seatH"], py_ergo["workstation"]["seat_h_cm"], delta=0.11
        )
        self.assertAlmostEqual(
            js["ergo"]["seatedDesk"],
            py_ergo["workstation"]["seated_desk_h_cm"],
            delta=0.11,
        )
        self.assertAlmostEqual(
            js["ergo"]["neck"]["loadKg"], py_ergo["cervical"]["load_kg"], places=2
        )

        py_noise = arith.calc_noise(level_dba=88, segments=[(88.0, 2.0)])
        self.assertAlmostEqual(
            js["noise"]["nioshDailyPct"],
            py_noise["dose"]["niosh_daily_dose_pct"],
            places=1,
        )

        py_hr = arith.calc_hr_and_mets(
            age_y=30, hr_rest=62, weight_kg=75, target_kcal=300, include_table=True
        )
        self.assertAlmostEqual(
            js["cardio"]["hrmaxTanaka"], py_hr["hrmax_tanaka_bpm"], places=1
        )
        self.assertAlmostEqual(
            js["cardio"]["zones"][1]["bpm"][0],
            py_hr["zones"][1]["karvonen_bpm"][0],
            places=1,
        )

        py_hrv = arith.calc_hrv_triage(mean_rmssd=55, sd_rmssd=8, today_rmssd=41)
        self.assertAlmostEqual(
            js["hrv"]["zScore"], py_hrv["triage"]["z_score"], places=2
        )
        self.assertTrue(js["screen"]["crisis"])
        self.assertEqual(js["screen"]["status"], "alert")


if __name__ == "__main__":
    unittest.main()
