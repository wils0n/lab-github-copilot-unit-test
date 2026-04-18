# Project tests

This repository contains a small calculator module and unit tests written with pytest.

Quick setup and run instructions (macOS / zsh):

1. Create and activate a virtual environment (optional but recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install test dependencies:

```bash
pip install -r requirements.txt
```

3. Run the tests:

```bash
pytest -q
```

Files of interest:
- `Calculadora.py` — implementation used by the tests in `tests/test_calculadora.py`.
- `tests/test_calculadora.py` — pytest test suite for calculator functions.
- `pytest.ini` — ensures `pythonpath = .` so tests can import local modules.

If you want me to run the tests here, I can attempt to install the requirements and execute them; otherwise, follow the steps above in your development environment.