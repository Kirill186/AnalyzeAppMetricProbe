"""The center of the project-map sun."""

from metric_probe_picture.canvas import Canvas


class SunCenter:
    def __init__(self, label: str, brightness: int) -> None:
        self.label = label
        self.brightness = brightness

    def paint(self, canvas: Canvas) -> None:
        marker = self.label if self.brightness > 0 else "o"
        canvas.put(canvas.width // 2, canvas.height // 2, marker)
