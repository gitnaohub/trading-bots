# Contributing

Thank you for considering a contribution.

## Before opening an issue or pull request

- Search existing issues and pull requests to avoid duplicates.
- Keep reports focused on one problem or proposal.
- Never include API keys, Telegram tokens, chat IDs, account identifiers, private trading data, or unredacted logs.

## Bug reports

Include the affected script, commit or version, Python version, operating system, reproduction steps, expected and actual behaviour, and relevant redacted error output. State whether the issue occurs with mocked data, paper trading, or a live external service.

## Pull requests

- Explain the problem and keep the diff focused.
- Update documentation when setup or behaviour changes.
- Add tests for changed behaviour where practical.
- Run `python -m pytest -q` and report the result accurately.
- Do not claim full integration coverage when only unit tests were run.
- Never include secrets, private datasets, generated logs, or personal information.

## Trading and exchange safety

Prefer paper trading for development. Do not enable live orders as part of a change without clearly documenting the behaviour and risks. Do not claim profitability from a small or incomplete sample. Any performance claim must state the period, sample size, fees, slippage assumptions, and whether results are simulated or live.

## Maintainer review

A pull request may be discussed, revised, or declined. Opening a contribution does not guarantee acceptance or a response time.
