"""Boundary checks for normalized long-form joint observations."""

from collections.abc import Collection, Iterable
from math import isfinite
from typing import Literal, TypedDict


class JointSample(TypedDict):
    episode_id: str
    timestamp_s: float
    joint_id: str
    position_rad: float | None
    velocity_rad_s: float | None
    target_rad: float | None
    torque_nm: float | None
    validity: Literal["VALID", "INVALID", "MISSING"]


def validate_samples(samples: Iterable[JointSample], joint_ids: Collection[str]) -> None:
    """Check a normalized batch within one dataset and segment."""
    allowed_joints = set(joint_ids)
    if not allowed_joints or "" in allowed_joints:
        raise ValueError("An identified joint set is required")
    seen: set[tuple[str, float, str]] = set()
    for sample in samples:
        episode = sample["episode_id"]
        timestamp = sample["timestamp_s"]
        joint = sample["joint_id"]
        if not episode or not isfinite(timestamp) or timestamp < 0:
            raise ValueError("An episode ID and finite nonnegative timestamp are required")
        if joint not in allowed_joints:
            raise ValueError(f"Unknown joint: {joint}")
        key = (episode, timestamp, joint)
        if key in seen:
            raise ValueError(f"Duplicate sample: {key}")
        seen.add(key)

        channels = (
            sample["position_rad"], sample["velocity_rad_s"],
            sample["target_rad"], sample["torque_nm"],
        )
        validity = sample["validity"]
        if validity not in {"VALID", "INVALID", "MISSING"}:
            raise ValueError(f"Unknown sample validity: {validity}")
        if any(value is not None and not isfinite(value) for value in channels):
            raise ValueError(f"Non-finite channel: {key}")
        if validity == "MISSING" and any(value is not None for value in channels):
            raise ValueError(f"Missing sample must contain null channels: {key}")
    if not seen:
        raise ValueError("The sample batch is empty")
