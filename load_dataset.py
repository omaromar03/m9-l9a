"""POST recipes_partial.ttl into the Fuseki `recipes` dataset."""

import os
import sys

import requests

FUSEKI_DATA_URL = "http://localhost:3030/recipes/data"
FUSEKI_UPDATE_URL = "http://localhost:3030/recipes/update"
TTL_FILE = "recipes_partial.ttl"
FUSEKI_USER = os.getenv("FUSEKI_USER", "admin")
FUSEKI_PASSWORD = os.getenv("FUSEKI_PASSWORD", "admin")


def clear_dataset():
    response = requests.post(
        FUSEKI_UPDATE_URL,
        data="CLEAR ALL",
        headers={"Content-Type": "application/sparql-update"},
        auth=(FUSEKI_USER, FUSEKI_PASSWORD),
        timeout=30,
    )
    response.raise_for_status()


def main():
    clear_dataset()

    with open(TTL_FILE, "rb") as f:
        data = f.read()

    response = requests.post(
        FUSEKI_DATA_URL,
        data=data,
        headers={"Content-Type": "text/turtle"},
        auth=(FUSEKI_USER, FUSEKI_PASSWORD),
        timeout=30,
    )

    response.raise_for_status()
    print(f"Loaded OK — HTTP {response.status_code}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"load_dataset failed: {exc}", file=sys.stderr)
        sys.exit(1)
