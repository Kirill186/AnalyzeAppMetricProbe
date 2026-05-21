"""East ray for the map picture."""

from metric_probe_picture.canvas import Canvas
from metric_probe_picture.palette import Palette


def draw_ray_east(canvas: Canvas, palette: Palette) -> None:
    marker = palette.ray_marker()
    for x in range(canvas.width // 2 + 1, canvas.width):
        canvas.put(x, canvas.height // 2, marker)
