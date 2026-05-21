"""Left orbit for the map picture."""

from metric_probe_picture.canvas import Canvas


def draw_orbit_left(canvas: Canvas) -> None:
    for y in range(2, 5):
        canvas.put(1, y, ":")
