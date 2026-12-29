"""Apply three experimental changes to an expendable baseline copy."""

import sys
from pathlib import Path


def main(root: Path) -> None:
    edits = (
        ("event_input.py", "        value.encode(\"utf-8\")",
         "        undefined_text.encode(\"utf-8\")"),
        ("event_input.py", "    return value\n\n\ndef _time",
         "    return value + 1\n\n\ndef _time"),
        ("rosters.py", "            return self.capacity - self.confirmed\n        return 0",
         "            return self.capacity - self.confirmed\n        return 1"),
    )
    for name, before, after in edits:
        path = root / "campus_events" / name
        source = path.read_text(encoding="utf-8")
        if source.count(before) != 1:
            raise SystemExit(f"Cannot find unique baseline text in {path}")
        path.write_text(source.replace(before, after), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
