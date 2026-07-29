"""Minimal notebook (.ipynb) construction helpers — no nbformat dependency required.

Used by new_task.py to scaffold notebooks, and importable by anyone (human or LLM-written
script) adding tasks programmatically instead of by hand in Jupyter Lab.
"""
import json
import uuid

NB_METADATA = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.11"},
}


def _cell_id() -> str:
    return uuid.uuid4().hex[:8]


def md(text: str) -> dict:
    return {"cell_type": "markdown", "id": _cell_id(), "metadata": {}, "source": _lines(text)}


def code(text: str = "") -> dict:
    return {
        "cell_type": "code",
        "id": _cell_id(),
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": _lines(text),
    }


def _lines(text: str) -> list:
    if not text:
        return []
    lines = text.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        pass
    return lines


def notebook(cells: list) -> dict:
    return {
        "cells": cells,
        "metadata": NB_METADATA,
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_notebook(path: str, cells: list) -> None:
    with open(path, "w") as f:
        json.dump(notebook(cells), f, indent=1)
        f.write("\n")
