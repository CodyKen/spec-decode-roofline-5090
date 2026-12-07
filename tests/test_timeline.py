import pytest

from demo.plot_timeline import (
    compute_arrival_rate,
    compute_median_tpot,
    compute_spec_metrics,
    build_time_axis,
    align_metric,
)


def test_arrival_rate():
    """Check request arrival rates in fixed windows."""
    requests = [
        {"arrival_s": 1.0},
        {"arrival_s": 2.0},
        {"arrival_s": 6.0},
    ]

    result = compute_arrival_rate(requests, 5)

    assert result == {0: 0.4, 1: 0.2}


def test_median_tpot():
    """Check that missing TPOT values are skipped."""
    requests = [
        {"arrival_s": 1.0, "tpot_ms": 10.0},
        {"arrival_s": 2.0, "tpot_ms": 20.0},
        {"arrival_s": 3.0, "tpot_ms": None},
        {"arrival_s": 4.0, "ok": False},
    ]

    result = compute_median_tpot(requests, 5)

    assert result == {0: 15.0}


def test_missing_spec_counters():
    """Check timelines without speculative decoding."""
    timeline = [
        {"t": 0.0},
        {"t": 1.0},
    ]

    actual_k, al = compute_spec_metrics(timeline, 5)

    assert actual_k == {}
    assert al == {}


def test_time_axis():
    """Check the shared time axis."""
    assert build_time_axis(15, 5) == [0, 5, 10]


def test_align_metric():
    """Check alignment with missing windows."""
    metric = {0: 2.0, 2: 4.0}

    result = align_metric(metric, 3, 0.0)

    assert result == [2.0, 0.0, 4.0]


def test_invalid_bin_size():
    """Check rejection of invalid window sizes."""
    with pytest.raises(ValueError):
        build_time_axis(180, 0)