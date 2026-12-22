#!/usr/bin/env python3
"""Real-data probe: does chronological ordering carry signal-dynamics structure?

Uses the archived Ridgecrest 2019 HHZ records (CLC and RIO) from the
sibling TIMDR-Earthquake-Core repository. The permutation control preserves
the amplitude multiset but destroys sample order. This is a general
signal-dynamics test, NOT a test of information memory or boundary geometry.
Run from the GIA-TIMDR repository root with the three formalism sibling
repositories available.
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

FS = 100.0
EVENT_IDX = 6004


def load_signal(path: Path) -> np.ndarray:
    with path.open(newline="") as stream:
        return np.asarray([float(row[1]) for row in csv.reader(stream)], dtype=float)


def lcg_shuffle(values: np.ndarray, seed: int = 20261222) -> np.ndarray:
    result = values.copy()
    state = seed & 0xFFFFFFFF
    for i in range(len(result) - 1, 0, -1):
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        j = state % (i + 1)
        result[i], result[j] = result[j], result[i]
    return result


def lag1(values: np.ndarray) -> float:
    centered = values - values.mean()
    return float(np.dot(centered[1:], centered[:-1]) / np.dot(centered, centered))


def summarize(signal: np.ndarray, start: int, stop: int) -> dict:
    segment = signal[start:stop]
    t = np.arange(start, stop, dtype=float) / FS
    cp = Chronoprocess(T=t, signal=segment)
    rate = cp.x_rate()
    observed_lag1 = lag1(segment)
    observed_rate_rms = float(np.sqrt(np.mean(rate ** 2)))

    null_lag1 = []
    null_rate_rms = []
    for k in range(1, 201):
        shuffled = lcg_shuffle(segment, seed=20261222 + k * 7919)
        shuffled_cp = Chronoprocess(T=t, signal=shuffled)
        shuffled_rate = shuffled_cp.x_rate()
        null_lag1.append(lag1(shuffled))
        null_rate_rms.append(float(np.sqrt(np.mean(shuffled_rate ** 2))))

    null_lag1 = np.asarray(null_lag1)
    null_rate_rms = np.asarray(null_rate_rms)
    return {
        "samples": int(segment.size),
        "signal_lag1": observed_lag1,
        "permutation_lag1_median": float(np.median(null_lag1)),
        "permutation_lag1_95pct": np.quantile(null_lag1, [0.025, 0.975]).tolist(),
        "permutation_p_lag1_upper": float(
            (1 + np.count_nonzero(null_lag1 >= observed_lag1)) / 201
        ),
        "signal_rate_rms_per_second": observed_rate_rms,
        "permutation_rate_rms_median": float(np.median(null_rate_rms)),
        "permutation_rate_rms_95pct": np.quantile(null_rate_rms, [0.025, 0.975]).tolist(),
        "permutation_p_rate_lower": float(
            (1 + np.count_nonzero(null_rate_rms <= observed_rate_rms)) / 201
        ),
        "rate_rms_permutation_to_ordered_ratio": float(
            np.median(null_rate_rms) /
            max(observed_rate_rms, np.finfo(float).tiny)
        ),
    }


def main() -> None:
    report = {
        "status": "real_data_order_probe",
        "dataset": "Ridgecrest 2019 HHZ, CLC and RIO",
        "source_repository": "jbackk-lang/TIMDR-Earthquake-Core",
        "sample_rate_hz": FS,
        "event_index": EVENT_IDX,
        "control": "200 deterministic permutations per window; amplitude multiset preserved",
        "windows": {
            "pre_event": [0, EVENT_IDX],
            "early_coda": [EVENT_IDX, 12004],
            "late_coda": [24000, 30000],
        },
        "stations": {},
    }
    for station in ("CLC", "RIO"):
        signal = load_signal(DATA_ROOT / f"{station}_HHZ.csv")
        if signal.size != 36001:
            raise ValueError(f"{station}: expected 36001 samples, got {signal.size}")
        report["stations"][station] = {
            "pre_event": summarize(signal, 0, EVENT_IDX),
            "early_coda": summarize(signal, EVENT_IDX, 12004),
            "late_coda": summarize(signal, 24000, 30000),
        }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
