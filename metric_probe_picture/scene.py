"""Central composition module for the project-map sun picture."""

from metric_probe_picture.canvas import Canvas, render_canvas
from metric_probe_picture.orbit_left import draw_orbit_left
from metric_probe_picture.orbit_right import draw_orbit_right
from metric_probe_picture.palette import Palette
from metric_probe_picture.ray_east import draw_ray_east
from metric_probe_picture.ray_north import draw_ray_north
from metric_probe_picture.ray_south import draw_ray_south
from metric_probe_picture.ray_west import draw_ray_west
from metric_probe_picture.sun_center import SunCenter
from metric_probe_picture.typing_mistakes import parse_brightness


def build_scene() -> list[str]:
    """Build a tiny ASCII picture from separate modules."""
    palette = Palette(primary="yellow", accent="gold")
    canvas = Canvas(width=7, height=7, fill=".")
    center = SunCenter(label="O", brightness=parse_brightness("too bright"))

    draw_ray_north(canvas, palette)
    draw_ray_east(canvas, palette)
    draw_ray_south(canvas, palette)
    draw_ray_west(canvas, palette)
    draw_orbit_left(canvas)
    draw_orbit_right(canvas)
    center.paint(canvas)
    return render_canvas(canvas)
