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


def cross_correlation_at_lag(left: np.ndarray, right: np.ndarray, lag: int) -> float:
    left_start = max(0, -lag)
    right_start = max(0, lag)
    count = min(left.size - left_start, right.size - right_start)
    a = left[left_start:left_start + count]
    b = right[right_start:right_start + count]
    a = a - a.mean()
    b = b - b.mean()
    denominator = float(np.sqrt(np.dot(a, a) * np.dot(b, b)))
    return float(np.dot(a, b) / denominator) if denominator else float("nan")


def cross_station_probe(times_a: np.ndarray, signal_a: np.ndarray,
                        times_b: np.ndarray, signal_b: np.ndarray) -> dict:
    if signal_a.size != signal_b.size or not np.allclose(times_a, times_b, rtol=0.0, atol=1e-9):
        raise ValueError("CLC and RIO records must have aligned timestamps for this comparison")
    result = {}
    max_lag = int(round(15.0 / float(np.median(np.diff(times_a)))))
    for name, (start, stop) in WINDOWS.items():
        a = linear_detrend(signal_a[start:stop])
        b = linear_detrend(signal_b[start:stop])
        values = [
            (cross_correlation_at_lag(a, b, lag), lag)
            for lag in range(-max_lag, max_lag + 1)
        ]
        best = max(values, key=lambda item: item[0])
        best_abs = max(values, key=lambda item: abs(item[0]))
        result[name] = {
            "detrended_zero_lag_correlation": cross_correlation_at_lag(a, b, 0),
            "maximum_positive_correlation_within_15s": {
                "correlation": float(best[0]), "lag_samples": int(best[1]),
                "lag_seconds": float(best[1] * np.median(np.diff(times_a))),
            },
            "maximum_absolute_correlation_within_15s": {
                "correlation": float(best_abs[0]), "lag_samples": int(best_abs[1]),
                "lag_seconds": float(best_abs[1] * np.median(np.diff(times_a))),
            },
            "lag_convention": "corr(CLC[i], RIO[i + lag]); positive lag pairs CLC with later RIO samples",
        }
    return result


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
    loaded = {}
    for station in ("CLC", "RIO"):
        times, signal = load_record(DATA_ROOT / f"{station}_HHZ.csv")
        loaded[station] = (times, signal)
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
    report["cross_station_CLC_RIO"] = cross_station_probe(
        loaded["CLC"][0], loaded["CLC"][1],
        loaded["RIO"][0], loaded["RIO"][1],
    )
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
