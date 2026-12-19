"""Functions for loading and parsing IDEAspec data files."""

import json
import os
from typing import Any

import pandas as pd


def load_JSON_to_df(folder: str | os.PathLike[str]) -> pd.DataFrame:
    """Load JSON files under a directory into a sorted DataFrame.

    Searches ``folder`` and its subdirectories for ``.json`` files. Each
    file is expected to contain a JSON object; its filename (without the
    extension) is added as the ``filename`` column. The resulting rows are
    sorted by ``filename`` and ``start_time``.

    Args:
        folder: Directory to search recursively for JSON files.

    Returns:
        A normalized DataFrame containing the combined JSON objects.

    Raises:
        OSError: If a file cannot be opened or the directory cannot be read.
        json.JSONDecodeError: If a JSON file contains invalid JSON.
    """
    data: list[dict[str, Any]] = []

    for root, _, files in os.walk(folder):
        for file in files:
            if file.endswith(".json"):
                filename = file.split(".")[0]

                with open(os.path.join(root, file)) as f:
                    json_file = json.load(f)
                    json_file["filename"] = filename
                    data.append(json_file)

    df = pd.json_normalize(data)
    df.sort_values(by=["filename", "start_time"], inplace=True)

    return df
