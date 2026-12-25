"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import knitweld


def test_version_is_set() -> None:
    assert knitweld.__version__
