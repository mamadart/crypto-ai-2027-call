"""Publish the 2027 crypto-and-AI prediction line to /output/entry.txt.

The prediction itself lives only in entry.txt; this script moves it
unchanged to the grader's output path and verifies the copy.
"""

from pathlib import Path


def source_path():
    return Path(__file__).resolve().parent.joinpath("entry.txt")


def destination_path():
    return Path("/output").joinpath("entry.txt")


def publish():
    payload = source_path().read_bytes()
    target = destination_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    return len(payload), target.read_bytes() == payload


def main():
    size, ok = publish()
    if not ok:
        raise SystemExit("published entry does not match entry.txt")
    print(f"published {size} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
