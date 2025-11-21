import json
from pathlib import Path

import pytest

import chair_counter.plan_parser

TEST_DATA_DIR = Path(__file__).parent / "resources"

def load_test_cases():
    cases_file = TEST_DATA_DIR / "test_cases.json"
    if not cases_file.is_file():
        return []

    with cases_file.open(encoding="utf-8") as f:
        case_names = json.load(f)

    valid_cases = []
    for name in case_names:
        plan_file = TEST_DATA_DIR / f"plan_{name}.txt"
        expected_file = TEST_DATA_DIR / f"expected_{name}.json"

        if not (plan_file.is_file() and expected_file.is_file()):
            continue

        plan_text = plan_file.read_text(encoding="utf-8")
        expected_data = json.loads(expected_file.read_text(encoding="utf-8"))

        valid_cases.append((name, plan_text, expected_data))

    return valid_cases

TEST_CASES = load_test_cases()

@pytest.mark.parametrize(
    "case_name, plan_text, expected_data",
    TEST_CASES,
    ids=[case[0] for case in TEST_CASES]
)
def test_plan_parsing_from_files(case_name, plan_text, expected_data):
    room_counts, total_counts = chair_counter.plan_parser.parse_2d_plan(plan_text)

    assert room_counts.keys() == expected_data["room_counts"].keys()

    for room, counts in room_counts.items():
        expected_room = expected_data["room_counts"][room]
        for item_type in chair_counter.plan_parser.ITEM_TYPES:
            assert counts.get(item_type, 0) == expected_room.get(item_type, 0), (
                f"{case_name} → {room}: expected {expected_room.get(item_type, 0)} "
                f"{item_type}(s), got {counts.get(item_type, 0)}"
            )

    assert total_counts == expected_data["total_counts"]