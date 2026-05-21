"""Central composition module for the project-map sun picture.

EXPECTED[hotspot]: this file is touched several times so project map can color it.
"""

from metric_probe_picture.canvas import Canvas, render_canvas
from metric_probe_picture.complexity_maze import choose_ray_path
from metric_probe_picture.dead_code import used_shell
from metric_probe_picture.duplicate_stamp_a import stamp_a
from metric_probe_picture.duplicate_stamp_b import stamp_b
from metric_probe_picture.lint_mistakes import swallow_everything
from metric_probe_picture.maintainability_maze import compress_weather_symbol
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
    center = SunCenter(label="O", brightness=1)

    draw_ray_north(canvas, palette)
    draw_ray_east(canvas, palette)
    draw_ray_south(canvas, palette)
    draw_ray_west(canvas, palette)
    draw_orbit_left(canvas)
    draw_orbit_right(canvas)
    center.paint(canvas)
    return render_canvas(canvas)


def describe_probe() -> str:
    """Touch intentional probe modules so the map and import list are busy."""
    parts = [
        choose_ray_path("north", 3, 4, False),
        used_shell(),
        str(len(stamp_a()) + len(stamp_b())),
        str(swallow_everything("0")),
        compress_weather_symbol(91, 73, 51, 31, 9),
        str(parse_brightness("visible type probe")),
    ]
    return " | ".join(parts)


def map_caption() -> str:
    return "sun graph: center, rays, orbits, probes"