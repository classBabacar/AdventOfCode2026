from pathlib import Path

input_lines = (
    Path(__file__)
    .parent.joinpath("input.txt")
    .read_text(encoding="utf-8")
    .strip()
    .split("\n")
)
