"""Palette helpers for the fake picture."""

from dataclasses import dataclass


@dataclass
class Palette:
    primary: str
    accent: str

    def ray_marker(self) -> str:
        return "*" if self.primary else "+"

    def orbit_marker(self) -> str:
        return ":" if self.accent else ","
