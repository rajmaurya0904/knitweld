"""Tests for package init: metadata and version string accessibility."""

import knitweld


def test_version_is_set() -> None:
    assert knitweld.__version__ == "0.1.0"


def test_package_name_is_knitweld() -> None:
    assert knitweld.__name__ == "knitweld"


def test_package_docstring_exists() -> None:
    assert knitweld.__doc__ is not None and len(knitweld.__doc__) > 0


def test_version_type_is_str() -> None:
    assert isinstance(knitweld.__version__, str)


def test_all_is_a_list_of_strings() -> None:
    assert isinstance(knitweld.__all__, list)
    assert all(isinstance(name, str) for name in knitweld.__all__)