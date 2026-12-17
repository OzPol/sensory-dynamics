"""Recover an injected response from synthetic event-marked EEG."""

import argparse
import csv
import json
import math
import random
import statistics
import tomllib
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class DemoConfig:
    seed: int
    sample_rate_hz: int
    trials_per_condition: int
    pre_event_s: float
    post_event_s: float
    response_latency_s: float
    response_width_s: float
    response_amplitude_uv: float
    noise_sd_uv: float

    def __post_init__(self) -> None:
        if self.sample_rate_hz <= 0 or self.trials_per_condition <= 0:
            raise ValueError("Sample rate and trials per condition must be positive.")
        if self.pre_samples < 1 or self.post_samples < 1:
            raise ValueError("Both epoch windows must contain at least one sample.")
        last_sample_s = (self.post_samples - 1) / self.sample_rate_hz
        if not 0 <= self.response_latency_s <= last_sample_s:
            raise ValueError("The response latency must be inside the post-event window.")
        if self.response_width_s <= 0 or self.noise_sd_uv < 0:
            raise ValueError("Response width must be positive and noise must be nonnegative.")

    @property
    def pre_samples(self) -> int:
        return round(self.pre_event_s * self.sample_rate_hz)

    @property
    def post_samples(self) -> int:
        return round(self.post_event_s * self.sample_rate_hz)


def baseline_epoch(
    signal: list[float], event_sample: int, pre_samples: int, post_samples: int
) -> list[float]:
    start = event_sample - pre_samples
    stop = event_sample + post_samples
    if pre_samples < 1 or post_samples < 1 or start < 0 or stop > len(signal):
        raise ValueError("A complete epoch and pre-event baseline are required.")
    baseline = statistics.fmean(signal[start:event_sample])
    return [sample - baseline for sample in signal[start:stop]]


def simulate(config: DemoConfig) -> tuple[list[float], list[tuple[int, str]]]:
    rng = random.Random(config.seed)
    labels = ["reference", "perturbation"] * config.trials_per_condition
    rng.shuffle(labels)
    recording = []
    events = []

    for label in labels:
        events.append((len(recording) + config.pre_samples, label))
        offset_uv = rng.gauss(0, 2)
        for index in range(-config.pre_samples, config.post_samples):
            time_s = index / config.sample_rate_hz
            sample = offset_uv + rng.gauss(0, config.noise_sd_uv)
            if label == "perturbation" and index >= 0:
                distance = (time_s - config.response_latency_s) / config.response_width_s
                sample += config.response_amplitude_uv * math.exp(-0.5 * distance**2)
            recording.append(sample)

    return recording, events


def run_demo(config: DemoConfig, output: Path) -> dict:
    signal, events = simulate(config)
    epochs = {"reference": [], "perturbation": []}
    for event_sample, label in events:
        epochs[label].append(
            baseline_epoch(signal, event_sample, config.pre_samples, config.post_samples)
        )

    reference = [statistics.fmean(samples) for samples in zip(*epochs["reference"])]
    perturbation = [statistics.fmean(samples) for samples in zip(*epochs["perturbation"])]
    difference = [right - left for left, right in zip(reference, perturbation)]
    times = [
        index / config.sample_rate_hz
        for index in range(-config.pre_samples, config.post_samples)
    ]
    peak = max(range(config.pre_samples, len(times)), key=lambda index: abs(difference[index]))
    summary = {
        "dataset": "synthetic",
        "contrast": "perturbation_minus_reference",
        "config": asdict(config),
        "detected_peak_latency_ms": round(1000 * times[peak], 3),
        "detected_peak_uv": round(difference[peak], 3),
    }

    output.mkdir(parents=True, exist_ok=True)
    with (output / "waveforms.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("time_s", "reference_uv", "perturbation_uv", "difference_uv"))
        for row in zip(times, reference, perturbation, difference):
            writer.writerow([f"{value:.6f}" for value in row])
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    with args.config.open("rb") as file:
        config = DemoConfig(**tomllib.load(file)["demo"])
    print(json.dumps(run_demo(config, args.output), indent=2))


if __name__ == "__main__":
    main()
