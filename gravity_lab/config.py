"""Experiment configuration objects."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from .constants import DEFAULT_ALPHA, DEFAULT_C_VALUES


@dataclass(frozen=True)
class LabConfig:
    """Shared configuration for the default simulation suite."""

    m1: float = 1.0
    m2: float = 1.0
    r: float = 0.1
    noise_std: float = 1e-10
    trials: int = 10_000
    alpha: float = DEFAULT_ALPHA
    repeats: int = 100
    coupling_values: tuple[float, ...] = field(default_factory=lambda: tuple(DEFAULT_C_VALUES))
    seed: int = 20260506

    def to_dict(self) -> dict[str, float | int | tuple[float, ...]]:
        """Return a serializable dictionary representation."""
        return asdict(self)
