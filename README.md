# Python app — GitHub Actions static analysis

A small Python application with static type checking using **mypy**.

## Run locally
```bash
python -m pip install mypy
python -m mypy --strict app.py
python app.py
```

## GitHub Actions
The workflow is stored in `.github/workflows/static-analysis.yml`. It is started manually from **Actions → Static analysis → Run workflow**.

## Demonstrating a failed and successful run
1. Push the project to a GitHub repository.
2. To demonstrate failure, temporarily introduce a type error in `app.py`, for example change the return statement in `calculate_average` to `return "wrong"`. Commit and push this change.
3. Open **Actions → Static analysis → Run workflow** and start the workflow. The mypy step should fail because the returned string does not match the declared `float` return type. Save a screenshot of the failed run.
4. Restore the correct return statement `return sum(numbers) / len(numbers)`. Commit and push the fix.
5. Run the workflow manually again. It should finish successfully. Save a screenshot of the successful run.

Do not submit fabricated screenshots. Capture both results from your own GitHub Actions page.
