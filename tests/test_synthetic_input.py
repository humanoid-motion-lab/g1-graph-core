import json
from pathlib import Path

import pytest

from g1_graph_core.input import JointSample, validate_samples

SAMPLE: JointSample = {
    "episode_id": "SYNTHETIC_FIXTURE",
    "timestamp_s": 0.0,
    "joint_id": "fixture_a",
    "position_rad": 0.25,
    "velocity_rad_s": None,
    "target_rad": None,
    "torque_nm": None,
    "validity": "VALID",
}


def test_synthetic_normalized_samples():
    validate_samples(
        [SAMPLE, SAMPLE | {"timestamp_s": 0.25, "validity": "MISSING", "position_rad": None}],
        ["fixture_a"],
    )


@pytest.mark.parametrize(
    ("samples", "error"),
    [
        ([], "empty"),
        ([SAMPLE, SAMPLE], "Duplicate"),
        ([SAMPLE | {"joint_id": "unknown"}], "Unknown joint"),
        ([SAMPLE | {"timestamp_s": float("nan")}], "timestamp"),
        ([SAMPLE | {"position_rad": float("inf")}], "Non-finite channel"),
        ([SAMPLE | {"validity": "MISSING"}], "must contain null"),
    ],
)
def test_invalid_synthetic_samples(samples, error):
    with pytest.raises(ValueError, match=error):
        validate_samples(samples, ["fixture_a"])


def test_profile_is_draft():
    path = Path(__file__).resolve().parents[1] / "configs" / "joint_graph.draft.json"
    profile = json.loads(path.read_text())
    assert profile["status"] == "DRAFT"
    assert profile["sampling_period_s"] is None
    assert profile["edge_threshold"] is None
    assert set(profile["output_formats"]) == {"GEXF", "NODES_CSV", "EDGES_CSV"}
