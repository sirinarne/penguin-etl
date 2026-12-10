import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from etl import extract, load, run_pipeline, transform

PROJECT_DIR = Path(__file__).resolve().parents[1]
SAMPLE = PROJECT_DIR / "data" / "penguins_sample.csv"
EXPECTED = PROJECT_DIR / "expected" / "penguin_mass_summary.csv"


class TestPenguinETL(unittest.TestCase):
    def test_extract_reads_all_rows_and_preserves_fields(self):
        records = extract(SAMPLE)

        self.assertEqual(len(records), 8)
        self.assertEqual(records[0], {
            "species": "Adelie",
            "island": "Torgersen",
            "body_mass_g": "3750",
        })
        self.assertEqual(records[3]["body_mass_g"], "NA")

    def test_transform_converts_masses_and_calculates_group_average(self):
        records = [
            {"species": "Gentoo", "island": "Biscoe", "body_mass_g": "4500"},
            {"species": "Gentoo", "island": "Biscoe", "body_mass_g": "5700"},
        ]

        summary = transform(records)

        self.assertEqual(len(summary), 1)
        self.assertEqual(summary[0]["species"], "Gentoo")
        self.assertEqual(summary[0]["island"], "Biscoe")
        self.assertEqual(summary[0]["penguin_count"], 2)
        self.assertAlmostEqual(summary[0]["average_mass_kg"], 5.1)

    def test_transform_skips_missing_and_invalid_masses(self):
        records = [
            {"species": "Adelie", "island": "Torgersen", "body_mass_g": mass}
            for mass in ("3750", "NA", "", "-100", "inf")
        ]

        summary = transform(records)

        self.assertEqual(len(summary), 1)
        self.assertEqual(summary[0]["penguin_count"], 1)
        self.assertAlmostEqual(summary[0]["average_mass_kg"], 3.75)

    def test_load_writes_expected_fields_and_formats_average(self):
        summary = [{
            "species": "Adelie",
            "island": "Torgersen",
            "penguin_count": 3,
            "average_mass_kg": 3.6,
        }]

        with TemporaryDirectory() as directory:
            output_path = Path(directory) / "summary.csv"
            load(summary, output_path)

            with output_path.open(newline="", encoding="utf-8") as output_file:
                rows = list(csv.DictReader(output_file))

        self.assertEqual(rows, [{
            "species": "Adelie",
            "island": "Torgersen",
            "penguin_count": "3",
            "average_mass_kg": "3.600",
        }])

    def test_complete_pipeline_matches_expected_csv(self):
        with TemporaryDirectory() as directory:
            output_path = Path(directory) / "summary.csv"
            run_pipeline(SAMPLE, output_path)

            actual = output_path.read_text(encoding="utf-8")

        self.assertEqual(actual, EXPECTED.read_text(encoding="utf-8"))
