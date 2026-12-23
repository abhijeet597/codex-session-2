# Repository Guidelines

## Project Layout

- `app.py` contains the Streamlit sales dashboard.
- `summarise.py` provides the CSV statistics CLI.
- `build_db.py` creates the local SQLite database `support.db`.
- `orders.py` contains SQLite order lookup logic.
- `sales.csv` and `before_refactor_output.txt` are data and regression fixtures.
- `tests/test_summarise.py` and `tests/test_orders.py` contain pytest tests.

## Commands

```powershell
python -m pytest
python summarise.py sales.csv
python build_db.py
streamlit run app.py
```

## Conventions

Use four-space indentation and PEP 8-compatible Python. Use `snake_case` for functions, variables, and modules; use uppercase names for constants. Keep SQL parameterized and use UTF-8 for file I/O. Docstrings are optional.

## How to Verify

Run `python -m pytest` after changes. For database changes, run `python build_db.py` first and verify order lookups with the tests. For dashboard changes, run `streamlit run app.py` and check the region filter, charts, and CSV download in the browser.
