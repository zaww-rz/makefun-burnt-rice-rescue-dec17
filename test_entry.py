from pathlib import Path

from main import ENTRY


def test_character_limit():
    assert 1 <= len(ENTRY) <= 280


def test_exactly_three_ordered_steps():
    positions = [ENTRY.index(f"{n})") for n in (1, 2, 3)]
    assert positions == sorted(positions)
    for n in (1, 2, 3):
        assert ENTRY.count(f"{n})") == 1
    assert "4)" not in ENTRY


def test_single_line_and_file_newline(tmp_path):
    assert "\n" not in ENTRY
    target = tmp_path / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    content = target.read_text(encoding="utf-8")
    assert content == ENTRY + "\n"
    assert content.count("\n") == 1
