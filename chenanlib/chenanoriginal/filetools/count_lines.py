from pathlib import Path


def count_lines(path: str | Path, encoding: str = "utf-8") -> int:
    """Count lines, including blank lines, without reading the whole file at once."""
    with Path(path).open(encoding=encoding) as file:
        return sum(1 for _ in file)
