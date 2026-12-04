"""Starter acceptance test: the repository carries its factory profile."""

from pathlib import Path


def test_the_factory_profile_exists():
    root = Path(__file__).resolve().parents[2]
    assert (root / ".factory" / "factory.yaml").is_file()
