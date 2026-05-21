"""South ray for the map picture."""

from metric_probe_picture.canvas import Canvas
from metric_probe_picture.palette import Palette


def draw_ray_south(canvas: Canvas, palette: Palette) -> None:
    marker = palette.ray_marker()
    for y in range(canvas.height // 2 + 1, canvas.height):
        canvas.put(canvas.width // 2, y, marker)
