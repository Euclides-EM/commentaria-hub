#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any
from urllib import error, request

BASE_URL = "https://euclides.huma-num.fr/commentaria/api/v1"
DATASET_NAME_SUFFIX = "_Book_X_Transcriptions"
KEEP_DATASET_NAME = "Amsterdam_1662_Book_X_Transcriptions"
AUTH_TOKEN_ENV_VAR = "GITHUB_TOKEN"
REQUEST_TIMEOUT_SECONDS = 60


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Delete production Book X transcription datasets, keeping only "
            f"{KEEP_DATASET_NAME}."
        )
    )
    parser.add_argument(
        "datasets_json",
        type=Path,
        help="Path to a JSON file containing the production datasets array.",
    )
    parser.add_argument(
        "--base-url",
        default=BASE_URL,
        help=f"API base URL. Default: {BASE_URL}",
    )
    parser.add_argument(
        "--token-env",
        default=AUTH_TOKEN_ENV_VAR,
        help=f"Environment variable containing the bearer token. Default: {AUTH_TOKEN_ENV_VAR}",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually send DELETE requests. Without this flag the script only prints a dry run.",
    )
    return parser.parse_args()


def load_datasets(path: Path) -> list[dict[str, Any]]:
    try:
        with path.open(encoding="utf-8") as handle:
            datasets = json.load(handle)
    except FileNotFoundError:
        fail(f"Dataset JSON file not found: {path}")
    except json.JSONDecodeError as exc:
        fail(f"Invalid JSON in {path}: {exc}")

    if not isinstance(datasets, list):
        fail(f"Expected {path} to contain a JSON array.")

    normalized: list[dict[str, Any]] = []
    for index, dataset in enumerate(datasets):
        if not isinstance(dataset, dict):
            fail(f"Expected dataset at index {index} to be a JSON object.")
        normalized.append(dataset)
    return normalized


def datasets_to_delete(datasets: list[dict[str, Any]]) -> list[dict[str, Any]]:
    selected = []
    for dataset in datasets:
        name = str(dataset.get("name", ""))
        if not name.endswith(DATASET_NAME_SUFFIX):
            continue
        if name == KEEP_DATASET_NAME:
            continue
        dataset_id = str(dataset.get("id", ""))
        if not dataset_id:
            fail(f"Matched dataset {name!r} has no id.")
        selected.append(dataset)
    return sorted(selected, key=lambda dataset: str(dataset.get("name", "")))


def delete_dataset(base_url: str, auth_token: str, dataset_id: str, dataset_name: str) -> None:
    url = f"{base_url.rstrip('/')}/datasets/{dataset_id}"
    req = request.Request(
        url=url,
        method="DELETE",
        headers={
            "Accept": "application/json",
            "Authorization": f"Bearer {auth_token}",
            "Origin": "https://euclides.huma-num.fr",
            "Referer": f"https://euclides.huma-num.fr/hub/index.html?datasetId={dataset_id}",
        },
    )
    try:
        with request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            response.read()
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace").strip()
        raise RuntimeError(
            f"DELETE {dataset_id} ({dataset_name}) failed: {exc.code} {exc.reason} {details}"
        ) from exc
    except error.URLError as exc:
        raise RuntimeError(f"DELETE {dataset_id} ({dataset_name}) failed: {exc.reason}") from exc


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    args = parse_args()
    datasets = load_datasets(args.datasets_json)
    delete_candidates = datasets_to_delete(datasets)

    print(f"Found {len(delete_candidates)} dataset(s) to delete.")
    for dataset in delete_candidates:
        print(f"{dataset['id']} {dataset['name']}")

    if not args.execute:
        print("\nDry run only. Re-run with --execute to send DELETE requests.")
        return 0

    auth_token = os.environ.get(args.token_env, "").strip()
    if not auth_token:
        fail(f"{args.token_env} is not set.")

    print()
    for dataset in delete_candidates:
        dataset_id = str(dataset["id"])
        dataset_name = str(dataset["name"])
        print(f"Deleting {dataset_id} {dataset_name} ...", flush=True)
        delete_dataset(args.base_url, auth_token, dataset_id, dataset_name)

    print(f"Deleted {len(delete_candidates)} dataset(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
