"""Configuration management for SimBench.

This module centralizes how the library discovers process design kit (PDK)
information from the environment. The :class:`Config` class can be constructed
from environment variables and validated to ensure downstream modules get
consistent values.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar, Mapping, Optional


@dataclass(slots=True)
class Config:
    """Normalized configuration for SimBench.

    Attributes:
        pdk_root: Base directory where PDKs are installed.
        pdk: The selected PDK name (e.g., "sky130").
        corner: The selected process corner identifier (e.g., "tt").
    """

    pdk_root: Path
    pdk: str
    corner: str

    #: Allowed corners used for validation.
    available_corners: ClassVar[set[str]] = {"tt", "ff", "ss", "fs", "sf"}

    @classmethod
    def from_env(
        cls,
        env: Optional[Mapping[str, str]] = None,
        *,
        pdk_root: Optional[Path | str] = None,
        pdk: Optional[str] = None,
        corner: Optional[str] = None,
    ) -> "Config":
        """Build a configuration from environment variables and overrides.

        Args:
            env: Mapping to read from; defaults to ``os.environ``.
            pdk_root: Optional explicit PDK root directory.
            pdk: Optional explicit PDK name.
            corner: Optional explicit process corner name.

        Returns:
            Validated :class:`Config` instance.
        """

        env_mapping = env or os.environ
        root_value = Path(pdk_root or env_mapping.get("PDK_ROOT") or Path.home() / "pdk")
        pdk_value = pdk or env_mapping.get("PDK") or "sky130"
        corner_value = corner or env_mapping.get("PDK_CORNER") or env_mapping.get("CORNER") or "tt"

        config = cls(
            pdk_root=root_value.expanduser(),
            pdk=pdk_value.strip(),
            corner=corner_value.strip().lower(),
        )
        config.validate()
        return config

    def validate(self) -> None:
        """Validate field values and raise :class:`ValueError` on problems."""

        if not self.pdk:
            raise ValueError("PDK name cannot be empty. Set the PDK environment variable or pass a value explicitly.")

        if not self.corner:
            raise ValueError("Corner selection cannot be empty.")

        if self.corner not in self.available_corners:
            allowed = ", ".join(sorted(self.available_corners))
            raise ValueError(f"Corner '{self.corner}' is not supported. Allowed corners: {allowed}.")

        if not isinstance(self.pdk_root, Path):
            raise ValueError("pdk_root must be a pathlib.Path instance.")

        normalized_root = self.pdk_root.expanduser()
        if not str(normalized_root):
            raise ValueError("PDK_ROOT cannot be empty.")

        # Do not force the path to exist to keep the config flexible during setup,
        # but provide a helpful hint when it is missing.
        if not normalized_root.exists():
            raise ValueError(
                f"PDK root '{normalized_root}' does not exist. Set PDK_ROOT to a valid directory or create it before running SimBench."
            )

        # Update the path to the normalized value after validation.
        self.pdk_root = normalized_root

    @property
    def pdk_path(self) -> Path:
        """Full path to the selected PDK inside ``pdk_root``."""

        return self.pdk_root / self.pdk

    def as_dict(self) -> dict[str, str]:
        """Return a dictionary representation useful for logging or templating."""

        return {
            "pdk_root": str(self.pdk_root),
            "pdk": self.pdk,
            "corner": self.corner,
            "pdk_path": str(self.pdk_path),
        }
