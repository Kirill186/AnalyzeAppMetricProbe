"""North ray for the map picture."""

from metric_probe_picture.canvas import Canvas
from metric_probe_picture.palette import Palette


def draw_ray_north(canvas: Canvas, palette: Palette) -> None:
    marker = palette.ray_marker()
    for y in range(0, canvas.height // 2):
        canvas.put(canvas.width // 2, y, marker)
