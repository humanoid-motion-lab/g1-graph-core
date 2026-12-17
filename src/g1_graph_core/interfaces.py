"""API boundary for an eventual backend with an approved, pinned profile."""

from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Literal, Protocol

from .input import JointSample

Relation = Literal["pearson", "spearman", "lagged"]


class GraphEngine(Protocol):
    def estimate_relations(
        self,
        samples: Iterable[JointSample],
        profile: Mapping[str, object],
        method: Relation,
    ) -> Sequence[Mapping[str, object]]:
        """Return relation records with sign, lag, and valid episode counts."""

    def physical_graph(
        self, urdf: Path, profile: Mapping[str, object]
    ) -> Mapping[str, object]:
        """Return a graph for the pinned URDF and joint IDs."""

    def statistical_graph(
        self,
        relations: Sequence[Mapping[str, object]],
        profile: Mapping[str, object],
        kind: Literal["NORMAL", "FAILURE", "LAGGED", "DYNAMIC"],
    ) -> Mapping[str, object]:
        """Return the requested statistical graph for the pinned profile."""

    def compute_metrics(
        self, graph: Mapping[str, object], profile: Mapping[str, object]
    ) -> Mapping[str, object]:
        """Return centrality, communities, and applicable coverage."""

    def export_graph(
        self, graph: Mapping[str, object], output: Path
    ) -> Mapping[str, Path]:
        """Write graph JSON, GEXF, Nodes/Edges CSV and return their paths."""
