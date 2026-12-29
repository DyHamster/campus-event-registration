"""Generate and shrink draft inputs using Hypothesis."""

import argparse
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from hypothesis import given, settings
from hypothesis import strategies as st

from campus_events.event_input import parse_draft, read_draft
from campus_events.event_models import EventDraft, EventError

SCALARS = st.one_of(st.none(), st.booleans(), st.integers(), st.text(max_size=20))
JSON_VALUES = st.recursive(
    SCALARS,
    lambda values: st.one_of(
        st.lists(values, max_size=4),
        st.dictionaries(st.text(max_size=12), values, max_size=4),
    ),
    max_leaves=12,
)
FUZZ_SETTINGS = settings(max_examples=600, derandomize=True, database=None, deadline=None)


def check_mapping(key, value):
    try:
        parsed = parse_draft({"name": "摄影课", "kind": "讲座", key: value})
    except EventError:
        return "EventError"
    if not isinstance(parsed, EventDraft):
        raise AssertionError(f"Unexpected return type: {type(parsed)}")
    return "EventDraft"


class EventInputFuzzTest(unittest.TestCase):
    @FUZZ_SETTINGS
    @given(key=st.one_of(st.text(max_size=12), st.integers()), value=JSON_VALUES)
    def test_python_mapping(self, key, value):
        check_mapping(key, value)

    @FUZZ_SETTINGS
    @given(source=JSON_VALUES)
    def test_json_file(self, source):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "activity.json"
            path.write_text(json.dumps(source), encoding="utf-8")
            try:
                parsed = read_draft(path)
            except EventError:
                return
            self.assertIsInstance(parsed, EventDraft)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    options = parser.parse_args()
    if options.replay:
        case = json.loads(options.replay.read_text(encoding="utf-8"))
        print(check_mapping(case["key"], case["value"]))
    else:
        unittest.main(argv=["fuzz_event_input", "-v"])
