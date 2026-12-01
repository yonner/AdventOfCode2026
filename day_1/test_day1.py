import pytest

from day1 import main, solve_1, solve_2, getTopThreeNumbersAndMultiply, by_count

EXAMPLE = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

def test_should_return_162000_when_getting_top_3_items_from_dictionary_and_multiply():
    counts = [(90, 3), (60, 2), (30, 1), (10, 4)]
    answer = getTopThreeNumbersAndMultiply(counts)
    assert answer == 162000


def test_should_return_count_value_from_tuple_when_by_count():
    count = (40, 6)
    assert by_count(count) == 6

# --- main --------------------------------------------------------------------

def test_main_reads_file(tmp_path, capsys):
    puzzle_input = tmp_path / "input_t.txt"
    puzzle_input.write_text("\n".join(map(str, EXAMPLE)) + "\n", encoding="utf-8")
    main(puzzle_input)
    out = capsys.readouterr().out
    assert "Part 1 Answer: 186276" in out
    assert "Part 2 Answer: 193050" in out