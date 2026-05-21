"""Right orbit for the map picture."""

from metric_probe_picture.canvas import Canvas


def draw_orbit_right(canvas: Canvas) -> None:
    for y in range(2, 5):
        canvas.put(5, y, ":")
