"""West ray for the map picture."""

from metric_probe_picture.canvas import Canvas
from metric_probe_picture.palette import Palette


def draw_ray_west(canvas: Canvas, palette: Palette) -> None:
    marker = palette.ray_marker()
    for x in range(0, canvas.width // 2):
        canvas.put(x, canvas.height // 2, marker)
