"""Tests for the main module."""

from project_name.main import build_greeting


def test_build_greeting_trims_name() -> None:
    """Greeting should trim surrounding spaces."""
    assert build_greeting("  Ada  ") == "Hello, Ada!"
