"""Run from the project root with python -m experiments.assertion_demo."""
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).resolve().parents[1] / "discount.py"
FORMULA = "price * (1 - percent / 100)"
WEAK = """import pytest
from discount import apply_discount


def test_invalid():
    with pytest.raises(ValueError):
        apply_discount(100, 150)


def test_normal_discount():
    assert apply_discount(200, 10) == 180.0
"""
STRONG = WEAK + "    assert apply_discount(50, 20) == 40.0\n"


def experiment(name, formula, suite, tests):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        source = SOURCE.read_text()
        assert source.count(FORMULA) == 1
        (root / "discount.py").write_text(source.replace(FORMULA, formula))
        (root / "test_demo.py").write_text(tests)
        print(name, suite, flush=True)
        subprocess.run([sys.executable, "-c",
                        "from discount import apply_discount as f; "
                        "print(f(200, 10), f(50, 20))"], cwd=root, check=True)
        result = subprocess.run([
            sys.executable, "-m", "pytest", "-q", "--tb=short",
            "--cov=discount", "--cov-branch", "--cov-report=term-missing",
        ], cwd=root)
        expected_failure = name == "flat" or (name == "fixed" and suite == "strong")
        if result.returncode != int(expected_failure):
            raise RuntimeError("Unexpected experiment result")


if __name__ == "__main__":
    for name, formula in [("correct", FORMULA), ("flat", "price - percent"),
                          ("fixed", "price - (percent * 2)")]:
        for suite, tests in [("weak", WEAK), ("strong", STRONG)]:
            experiment(name, formula, suite, tests)
