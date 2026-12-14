# TITAN AI — Data Lab (preview)

An offline educational preview adapted from selected utility functions and the five-field task handoff pattern in the TITAN AI project. It demonstrates how data validation, descriptive statistics and evidence records can be separated into reviewable stages.

## Run

Requires Python 3.10 or newer. No third-party dependencies, accounts, keys or network connection are needed.

```sh
python -m titan_lab
python -m unittest discover -s tests -v
```

The demonstration uses fictional observations, not live market prices. It reports descriptive statistics and records the source and validation result.

## Scope and limitations

- `titan_lab/statistics.py`: selected descriptive utilities from `terminal/util.py`.
- `titan_lab/handoff.py`: simplified, read-only adaptation of `bot/handoff.py`.
- `titan_lab/__main__.py`: newly written offline demonstration with three deterministic processing stages.
- `tests/`: unit tests for the preview.

This is **not** the full TITAN AI application. It does not include the original 30-agent runtime, original interface, external feeds, model providers, trading signals, trading automation, wallets, brokerage access, or user data. The demonstration stages are ordinary Python functions, not autonomous AI agents. No performance or adoption claims are made.

## License

See `LICENSE`.
