import pytest

from day1 import main, solve_1, solve_2

EXAMPLE = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

# --- main --------------------------------------------------------------------

def test_main_reads_file(tmp_path, capsys):
    puzzle_input = tmp_path / "input_t.txt"
    puzzle_input.write_text("\n".join(map(str, EXAMPLE)) + "\n", encoding="utf-8")
    main(puzzle_input)
    assert "Part 1 Answer: 186276" in capsys.readouterr().out