from metric_probe_picture.scene import build_scene


def test_scene_has_center() -> None:
    picture = build_scene()
    assert picture[3][3] == "O"


def test_scene_intentional_failure_for_analyzeapp() -> None:
    picture = build_scene()
    assert picture[0][0] == "#"
