import csv
import tempfile
import tomllib
import unittest
from pathlib import Path

from sensory_dynamics.demo import DemoConfig, baseline_epoch, run_demo


class DemoTests(unittest.TestCase):
    def setUp(self) -> None:
        config_path = Path(__file__).resolve().parents[1] / "configs" / "synthetic.toml"
        with config_path.open("rb") as file:
            self.config = DemoConfig(**tomllib.load(file)["demo"])

    def test_baseline_uses_only_samples_before_event(self) -> None:
        self.assertEqual(baseline_epoch([10, 12, 15, 19], 2, 2, 2), [-1, 1, 4, 8])

    def test_epoch_rejects_incomplete_windows(self) -> None:
        with self.assertRaisesRegex(ValueError, "complete epoch"):
            baseline_epoch([0, 0, 0], 1, 2, 2)
        with self.assertRaisesRegex(ValueError, "complete epoch"):
            baseline_epoch([0, 0, 0], 2, 1, 2)

    def test_demo_recovers_the_injected_response(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            summary = run_demo(self.config, output)
            with (output / "waveforms.csv").open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            self.assertTrue((output / "summary.json").is_file())

        self.assertEqual(summary["dataset"], "synthetic")
        self.assertAlmostEqual(
            summary["detected_peak_latency_ms"], 1000 * self.config.response_latency_s, delta=40
        )
        self.assertLess(summary["detected_peak_uv"], -1.0)
        self.assertEqual(len(rows), self.config.pre_samples + self.config.post_samples)
        self.assertEqual(float(rows[self.config.pre_samples]["time_s"]), 0)

    def test_demo_outputs_are_repeatable(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "first"
            second = Path(directory) / "second"
            run_demo(self.config, first)
            run_demo(self.config, second)
            for filename in ("summary.json", "waveforms.csv"):
                self.assertEqual((first / filename).read_bytes(), (second / filename).read_bytes())
