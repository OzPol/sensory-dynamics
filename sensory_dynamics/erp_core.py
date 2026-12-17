"""Produce a descriptive Fz waveform for ERP CORE's auditory task."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


STEM = "sub-001_task-MMN"
EVENT_IDS = {"frequent": 80, "rare": 70}
CHANNEL = "Fz"
PEAK_WINDOW_MS = (100, 250)


def analyze(input_directory: Path, output: Path) -> dict:
    import mne
    import numpy as np

    raw = mne.io.read_raw_eeglab(input_directory / f"{STEM}_eeg.set", verbose="ERROR")
    sample_rate = raw.info["sfreq"]
    with (input_directory / f"{STEM}_events.tsv").open(newline="", encoding="utf-8") as file:
        rows = csv.DictReader(file, delimiter="\t")
        events = [
            (round(float(row["onset"]) * sample_rate) + raw.first_samp, 0, int(row["value"]))
            for row in rows
            if row["trial_type"] == "stimulus" and int(row["value"]) in EVENT_IDS.values()
        ]
    counts = Counter(event[2] for event in events)
    raw.pick("eeg").load_data(verbose="ERROR")
    raw.set_eeg_reference("average", verbose="ERROR")
    raw.pick([CHANNEL]).filter(0.1, 30, verbose="ERROR")
    epochs = mne.Epochs(
        raw,
        np.asarray(events),
        event_id=EVENT_IDS,
        tmin=-0.2,
        tmax=0.5,
        baseline=(None, -1 / sample_rate),
        reject={"eeg": 150e-6},
        preload=True,
        verbose="ERROR",
    )
    frequent = epochs["frequent"].average().data[0] * 1e6
    rare = epochs["rare"].average().data[0] * 1e6
    difference = rare - frequent
    times_ms = epochs.times * 1000
    window = np.flatnonzero((times_ms >= PEAK_WINDOW_MS[0]) & (times_ms <= PEAK_WINDOW_MS[1]))
    peak = window[np.argmin(difference[window])]

    summary = {
        "dataset": "ERP CORE",
        "dataset_id": "nm000132",
        "dataset_version": "1.1.1",
        "dataset_doi": "10.82901/nemar.nm000132",
        "subject": "sub-001",
        "channel": CHANNEL,
        "sample_rate_hz": sample_rate,
        "contrast": "rare_minus_frequent",
        "event_ids": EVENT_IDS,
        "input_trials": {name: counts[code] for name, code in EVENT_IDS.items()},
        "retained_trials": {name: len(epochs[name]) for name in EVENT_IDS},
        "filter_hz": [0.1, 30],
        "reference": "average of recorded EEG channels",
        "reject_uv_peak_to_peak": 150,
        "peak_window_ms": PEAK_WINDOW_MS,
        "detected_peak_latency_ms": round(float(times_ms[peak]), 3),
        "detected_peak_uv": round(float(difference[peak]), 3),
        "mne_version": mne.__version__,
        "numpy_version": np.__version__,
    }

    output.mkdir(parents=True, exist_ok=True)
    with (output / "waveforms.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("time_s", "reference_uv", "perturbation_uv", "difference_uv"))
        for row in zip(epochs.times, frequent, rare, difference):
            writer.writerow([f"{value:.6f}" for value in row])
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/erp-core"))
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.input, args.output), indent=2))


if __name__ == "__main__":
    main()
