#!/usr/bin/env python3
"""Write one 3AM bounty joke to /output/entry.txt."""

import os
import tempfile

LINE = (
    "At 3AM I entered a $2 blind-round bounty for free, then refreshed "
    "the hidden leaderboard 47 times to confirm I was winning."
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    LINE.encode("utf-8")

    os.umask(0o022)
    directory = output_dir()
    destination = os.path.join(directory, "entry.txt")

    fd, temporary = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, 0o644)
        os.replace(temporary, destination)
        os.chmod(destination, 0o644)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
