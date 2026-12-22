#!/usr/bin/env python3
"""Real-data Chronoprocess probe: temporal order at signal, rate and acceleration levels.

Uses Ridgecrest 2019 HHZ records (CLC and RIO) from the sibling
TIMDR-Earthquake-Core repository. Controls include global sample
permutations and block permutations that preserve short contiguous
segments while changing their order. This is an exploratory one-event,
two-station study, not a test of information memory or boundary geometry.
Run from the GIA-TIMDR repository root with TIMDR-Time-Formalism and
TIMDR-Earthquake-Core available as sibling repositories.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SIBLING_ROOT = ROOT.parent
TIME_REPO = SIBLING_ROOT / "TIMDR-Time-Formalism"
DATA_ROOT = (
    SIBLING_ROOT / "TIMDR-Earthquake-Core" / "data" /
    "ridgecrest_2019" / "real_waveform_CLC_RIO"
)
sys.path.insert(0, str(TIME_REPO))
from timdr_time import Chronoprocess  # noqa: E402

EVENT_IDX = 6004
WINDOWS = {
    "pre_event": (0, EVENT_IDX),
    "early_coda": (EVENT_IDX, 12004),
    "late_coda": (24000, 30000),
}
BLOCK_LENGTHS = (5, 10, 25, 50, 100, 200)
N_CONTROLS = 199


def load_record(path: Path) -> tuple[np.ndarray, np.ndarray]:
    rows = []
    with path.open(newline="") as stream:
        for row in csv.reader(stream):
            if len(row) < 2:
                continue
            try:
                rows.append((float(row[0]), float(row[1])))
            except ValueError:
                continue
    values = np.asarray(rows, dtype=float)
    if values.ndim != 2 or values.shape[1] != 2 or values.shape[0] < 2:
        raise ValueError(f"{path}: expected at least two numeric time/value rows")
    return values[:, 0], values[:, 1]


def lag1(values: np.ndarray) -> float:
    centered = values - values.mean()
    denominator = float(np.dot(centered, centered))
    if denominator == 0.0:
        return float("nan")
    return float(np.dot(centered[1:], centered[:-1]) / denominator)


def rms(values: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(values))))


def linear_detrend(values: np.ndarray) -> np.ndarray:
    index = np.arange(values.size, dtype=float)
    slope, intercept = np.polyfit(index, values, 1)
    return values - (slope * index + intercept)


def block_shuffle(values: np.ndarray, block_length: int, seed: int) -> np.ndarray:
    blocks = [
        values[start:start + block_length].copy()
        for start in range(0, values.size, block_length)
    ]
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(blocks))
    return np.concatenate([blocks[i] for i in order])


def metrics(times: np.ndarray, values: np.ndarray) -> dict:
    cp = Chronoprocess(T=times, signal=values)
    rate = cp.x_rate()
    acceleration = cp.x_acceleration()
    return {
        "signal_lag1": lag1(values),
        "signal_lag1_linear_detrended": lag1(linear_detrend(values)),
        "rate_lag1": lag1(rate),
        "acceleration_lag1": lag1(acceleration),
        "rate_rms": rms(rate),
        "acceleration_rms": rms(acceleration),
    }


def quantile_summary(samples: list[float]) -> dict:
    array = np.asarray(samples, dtype=float)
    return {
        "median": float(np.nanmedian(array)),
        "q025": float(np.nanquantile(array, 0.025)),
        "q975": float(np.nanquantile(array, 0.975)),
    }


def summarize_window(times: np.ndarray, values: np.ndarray, seed_base: int) -> dict:
    observed = metrics(times, values)
    global_controls = {key: [] for key in observed}
    for k in range(N_CONTROLS):
        rng = np.random.default_rng(seed_base + k)
        shuffled = values[rng.permutation(values.size)]
        result = metrics(times, shuffled)
        for key, value in result.items():
            global_controls[key].append(value)

    block_controls = {}
    for block_length in BLOCK_LENGTHS:
        by_metric = {key: [] for key in observed}
        for k in range(N_CONTROLS):
            shuffled = block_shuffle(values, block_length, seed_base + 100_000 * block_length + k)
            result = metrics(times, shuffled)
            for key, value in result.items():
                by_metric[key].append(value)
        block_controls[str(block_length)] = {
            key: quantile_summary(samples) for key, samples in by_metric.items()
        }

    return {
        "samples": int(values.size),
        "observed": observed,
        "global_permutation_controls": {
            key: quantile_summary(samples) for key, samples in global_controls.items()
        },
        "block_permutation_controls": block_controls,
        "control_warning": (
            "Block permutation preserves within-block sequences but creates joins "
            "between blocks; it is a sensitivity control, not an exact null model."
        ),
    }


def main() -> None:
    report = {
        "status": "exploratory_real_data_order_probe",
        "dataset": "Ridgecrest 2019 HHZ, CLC and RIO",
        "source_repository": "jbackk-lang/TIMDR-Earthquake-Core",
        "event_index": EVENT_IDX,
        "controls_per_condition": N_CONTROLS,
        "block_lengths_samples": list(BLOCK_LENGTHS),
        "windows": {name: list(bounds) for name, bounds in WINDOWS.items()},
        "stations": {},
    }
    for station in ("CLC", "RIO"):
        times, signal = load_record(DATA_ROOT / f"{station}_HHZ.csv")
        if signal.size != 36001:
            raise ValueError(f"{station}: expected 36001 samples, got {signal.size}")
        intervals = np.diff(times)
        if not np.all(np.isfinite(intervals)) or np.any(intervals <= 0):
            raise ValueError(f"{station}: timestamps must be finite and strictly increasing")
        station_report = {
            "samples": int(signal.size),
            "time_start": float(times[0]),
            "time_end": float(times[-1]),
            "interval_min": float(intervals.min()),
            "interval_max": float(intervals.max()),
            "windows": {},
        }
        for index, (name, (start, stop)) in enumerate(WINDOWS.items()):
            station_report["windows"][name] = summarize_window(
                times[start:stop], signal[start:stop],
                seed_base=20261222 + (0 if station == "CLC" else 10_000_000) + index * 1_000_000,
            )
        report["stations"][station] = station_report
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
