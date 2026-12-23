"""Functions for loading and parsing IDEAspec data files."""

import json
import os
from pathlib import Path
from typing import Any

import pandas as pd


def _raise_error(error: OSError) -> None:
    """Raise directory errors that ``os.walk`` would otherwise ignore."""
    raise error


def _read_records(path: Path) -> list[dict[str, Any]]:
    """Read a JSON file containing one object or a list of objects."""
    try:
        # utf-8-sig reads UTF-8 with or without a byte order mark.
        content = json.loads(path.read_text(encoding="utf-8-sig"))
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        error.add_note(f"While reading {path}")
        raise

    records = content if isinstance(content, list) else [content]
    if not all(isinstance(record, dict) for record in records):
        raise ValueError(f"{path} must contain a JSON object or a list of JSON objects")
    return records


def load_JSON_to_df(folder: str | os.PathLike[str]) -> pd.DataFrame:
    """Load JSON files under a directory into a sorted DataFrame.

    Searches ``folder`` and its subdirectories for ``.json`` files, ignoring
    the case of the extension. Files must be UTF-8 encoded. Each file should
    contain a JSON object, which becomes one row, or a list of JSON objects,
    which become one row each.

    Three columns identify the source of each row, replacing any fields with the
    same names in the file:

    - ``filename``: the filename without its ``.json`` extension.
    - ``sample_name``: the part of the filename before the first ``.``.
    - ``filepath``: the path relative to ``folder``, with ``/`` separators.

    Rows are sorted by ``filename``, ``start_time``, and ``filepath``, and
    numbered from zero. Rows without a ``start_time`` come last within each
    filename.

    Args:
        folder: Directory to search recursively for JSON files.

    Returns:
        A normalized DataFrame containing the combined JSON objects.

    Raises:
        FileNotFoundError: If ``folder`` does not exist or no JSON files are
            found.
        OSError: If a file cannot be opened or a directory cannot be read.
        json.JSONDecodeError: If a JSON file contains invalid JSON.
        UnicodeDecodeError: If a JSON file is not UTF-8 encoded.
        ValueError: If a JSON file contains anything other than an object or a
            list of objects, or if the files contain no objects.
    """
    paths = [
        Path(root, file)
        for root, _, files in os.walk(folder, onerror=_raise_error)
        for file in files
        if file.lower().endswith(".json")
    ]
    if not paths:
        raise FileNotFoundError(f"no JSON files found in {os.fspath(folder)}")

    data: list[dict[str, Any]] = []
    for path in paths:
        for record in _read_records(path):
            record["filename"] = path.stem
            record["sample_name"] = path.name.split(".")[0]
            record["filepath"] = path.relative_to(folder).as_posix()
            data.append(record)
    if not data:
        raise ValueError(f"JSON files in {os.fspath(folder)} contain no objects")

    df = pd.json_normalize(data)
    sort_columns = [
        column for column in ("filename", "start_time", "filepath") if column in df
    ]
    return df.sort_values(by=sort_columns, ignore_index=True)
