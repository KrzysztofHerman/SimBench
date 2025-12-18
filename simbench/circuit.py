"""Circuit modeling primitives."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class Component:
    """Simple representation of a circuit component for benchmarking."""

    name: str
    pins: List[str] = field(default_factory=list)


@dataclass
class Circuit:
    """Minimal circuit container used by simulators and comparison tools."""

    name: str
    components: List[Component] = field(default_factory=list)

    def add_component(self, component: Component) -> None:
        """Attach a new component to the circuit."""

        self.components.append(component)

    def summary(self) -> str:
        """Return a human-friendly summary of the circuit contents."""

        count = len(self.components)
        return f"Circuit {self.name} with {count} components"
