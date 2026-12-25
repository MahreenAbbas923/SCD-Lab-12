# Discount calculator

A small Python function and AI-generated pytest suite for studying coverage and mutation testing.

## Contract and features

`discount.apply_discount(price, percent)` accepts numeric prices and percentages.
It returns the price after a percentage reduction, rounded to two decimal places
with Python's round. Both 0 and 100 are valid. Outside this interval it raises
`ValueError('percent out of range')`. Negative prices are unspecified.
The test for (-100, 10) records the observed -90.0 pending a business decision.

## Prerequisites and installation

Use Git and Python 3.12 (tested on 3.12.9). From a terminal run

```sh
git clone https://github.com/MahreenAbbas923/SCD-Lab-12.git
cd SCD-Lab-12
```

On Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

On Linux

```sh
python3.12 -m venv .venv
source .venv/bin/activate
```

Then install the pinned test tools and try the calculator

```sh
python -m pip install -r requirements.txt
python -c "from discount import apply_discount; print(apply_discount(200, 10))"
```

The example prints 180.0. The function itself has no external dependencies.

## Project structure

- `discount.py` implements the function.
- `tests/test_discount.py` covers arithmetic, limits, precision and errors.
- `experiments/assertion_demo.py` runs isolated fault experiments.
- `pyproject.toml` sets pytest discovery and limits mutation to discount.py.
- `requirements.txt` pins the test environment.

## Automated tests and coverage

Run from the repository root

```sh
python -m pytest -v
python -m pytest --cov=discount --cov-branch --cov-report=term-missing --cov-report=html --cov-report=json
```

Open htmlcov/index.html or read totals in coverage.json. The decision has two exits.
A valid input and 150% cover both, even though neither makes percent < 0 true.
A negative percentage exercises that outcome and skips the upper comparison.

## Mutation testing

```sh
mutmut run
mutmut results --all true
mutmut show discount.x_apply_discount__mutmut_5
```

For a baseline in a separate directory, use
`git worktree add --detach ../discount-baseline 4ffe1c7`, then
`cd ../discount-baseline` and
`git restore --source=c4edcc0 -- tests/test_discount.py`.
Keep the same virtual environment active and repeat the commands there.
This combines the five original tests with the mutation configuration.

## Assertion improvement

```sh
python -m experiments.assertion_demo
```

Six temporary pytest runs compare the correct formula, flat subtraction and
subtraction of twice the percentage. Three intentional failures are expected.
The driver checks exit codes. Each child measures its own coverage.
The fixed multiplier passes at (200, 10) but returns 10 instead of 40 at
(50, 20). Both suites cover every line and decision outcome.

## Measured results

| Suite | Passed | Lines | Branches | Killed | Survived | Score |
|---|---:|---:|---:|---:|---:|---:|
| Initial | 5/5 | 4/4 | 2/2 | 14 | 4 | 77.78% |
| Improved | 16/16 | 4/4 | 2/2 | 18 | 0 | 100% |

The initial survivors moved the upper limit to 101 or changed the exception
message. Checking 100.01 and the exact message closes these gaps.
Score is killed divided by killed plus surviving mutants.

## Troubleshooting

If PowerShell blocks activation, use .venv\Scripts\python.exe and
.venv\Scripts\mutmut.exe directly. If results appear stale, move the generated
mutants directory aside before rerunning. Run pytest from the project root
so Python resolves the local discount module.
