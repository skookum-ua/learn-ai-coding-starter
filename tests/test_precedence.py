import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3 * 4", "14"),
        ("3 * 4 + 2", "14"),
        ("2 * 3 + 4 * 5", "26"),
        ("10 - 2 * 3", "4"),
        ("(2 + 3) * 4", "20"),
        ("12 / 3 * 2", "8"),
        ("2 + 12 / 3", "6"),
    ],
)
def test_multiplication_binds_tighter_than_addition(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"
