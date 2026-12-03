"""YAS-37: the code follows the module layout of the code scaffold (one package per layer)."""

import importlib

import pytest

LAYER_PACKAGES = [
    "api",
    "ingestion",
    "retrieval",
    "generation",
    "domain",
    "ports",
    "adapters",
    "observability",
]


@pytest.mark.parametrize("name", LAYER_PACKAGES)
def test_each_layer_is_a_documented_package(name: str) -> None:
    module = importlib.import_module(f"vraaghetsam.{name}")

    assert hasattr(module, "__path__"), f"vraaghetsam.{name} must be a package, not a module"
    assert module.__doc__ and module.__doc__.strip(), (
        f"vraaghetsam.{name} needs a docstring that says which layer it holds"
    )
