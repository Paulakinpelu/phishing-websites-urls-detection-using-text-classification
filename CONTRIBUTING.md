# Contributing

## Production-ready standards

- Keep GitHub as the single source of truth; save Colab changes back with **File → Save a copy in GitHub**.
- Do not commit secrets, credentials or personal data.
- Keep notebooks reproducible: restart and run all cells before release.
- Update README/docs and APA 7th reference when outputs or word counts change.

## Local checks

```bash
pip install ruff pytest
ruff check tests
ruff format --check tests
pytest -q
```

## Pull requests

Use a branch, describe the change, and merge only when all GitHub Actions checks pass.
