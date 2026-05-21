# Expected Findings

This repository intentionally contains problems. Use it to verify AnalyzeApp cards except AI assessment.

| Metric | Expected app signal | Files to inspect |
| --- | --- | --- |
| Lint | Grade E; Ruff issues such as `F401`, `F821`, `E722`, `I001` | `metric_probe_picture/lint_mistakes.py` |
| Types | Grade E; mypy return, assignment, and arg-type errors | `metric_probe_picture/typing_mistakes.py`, `metric_probe_picture/scene.py` |
| Complexity | Grade D/E; Radon reports B+ blocks and high max complexity | `metric_probe_picture/complexity_maze.py` |
| Maintainability | Grade D/E; low average maintainability index | `metric_probe_picture/maintainability_maze.py`, `metric_probe_picture/complexity_maze.py` |
| Dead code | Grade E; Vulture reports unreachable code and unused objects | `metric_probe_picture/dead_code.py` |
| Duplication | Grade E; duplicate line windows across two files | `metric_probe_picture/duplicate_stamp_a.py`, `metric_probe_picture/duplicate_stamp_b.py` |
| Tests | Grade E; one test passes and one test fails | `tests/test_scene.py` |

Project map check: `scene.py` imports the picture parts (`sun_center`, `ray_*`, `orbit_*`, `canvas`, `palette`) and each file exposes named functions/classes. The intended visual graph is a simple sun: center node, rays around it, and orbit helpers.
