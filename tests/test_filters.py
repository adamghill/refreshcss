import importlib
import sys

import pytest

import refreshcss.filters
from refreshcss.filters import RefreshCSSFilter

CSS = ".title { color: red; } .not-in-the-templates { color: blue; }"


def _run_dj_cinch(method: str) -> str:
    backends = pytest.importorskip("dj_cinch.backends.filters")
    backend = backends.FiltersBackend({"FILTERS": ["refreshcss.filters.RefreshCSSFilter"]})

    return backend.compress(CSS, method=method, resource_kind="css")


def _run_django_compressor(method: str) -> str:
    css = pytest.importorskip("compressor.css")

    return css.CssCompressor("css").filter(CSS, [RefreshCSSFilter], method)


@pytest.fixture(params=[_run_dj_cinch, _run_django_compressor], ids=["dj-cinch", "django-compressor"])
def run(request):
    return request.param


def test_output(run):
    actual = run("output")

    assert ".title" in actual
    assert ".not-in-the-templates" not in actual


def test_input_is_not_changed(run):
    assert run("input") == CSS


def test_does_not_need_either_package(monkeypatch):
    with monkeypatch.context() as patch:
        for name in ["compressor", "compressor.filters", "dj_cinch", "dj_cinch.filters"]:
            # `None` makes Python raise an `ImportError`
            patch.setitem(sys.modules, name, None)

        filters = importlib.reload(refreshcss.filters)

    assert ".title" in filters.RefreshCSSFilter(CSS).output()
