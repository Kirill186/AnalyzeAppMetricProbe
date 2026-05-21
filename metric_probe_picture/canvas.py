"""Canvas primitives for the metric-probe picture."""

from dataclasses import dataclass, field


@dataclass
class Canvas:
    width: int
    height: int
    fill: str = "."
    pixels: list[list[str]] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.pixels:
            self.pixels = [[self.fill for _ in range(self.width)] for _ in range(self.height)]

    def put(self, x: int, y: int, marker: str) -> None:
        if 0 <= y < self.height and 0 <= x < self.width:
            self.pixels[y][x] = marker


def render_canvas(canvas: Canvas) -> list[str]:
    return ["".join(row) for row in canvas.pixels]
