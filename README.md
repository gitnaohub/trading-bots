# Trading Bots & Monitoring Systems

A Python-based collection of cryptocurrency market scanners, Telegram bots, and paper-trading tools. The repository contains multiple scanner versions so their signals and paper-trading results can be inspected separately.

> **Risk notice:** This is experimental software, not investment advice or a promise of trading performance. Cryptocurrency markets are volatile. Start with paper trading, inspect the code, and independently verify every setting before connecting any exchange account. Never commit API keys, bot tokens, chat IDs, account data, or trading logs.

## What's included

- **V3 scanner and Telegram bot** — market scanning, notifications, and paper-trading integration.
- **V4 scanner and Telegram bot** — a separate scanner version with different filters.
- **Paper-trading tools** — simulated trade tracking and monitoring.
- **Shell utilities** — scripts for starting, stopping, inspecting, and comparing selected services. Read each script before running it.

## Requirements and setup

Use Python 3 in a virtual environment. Runtime dependencies vary by script; inspect the relevant script before installing or running it. The current repository does not yet provide a pinned runtime dependency file or a verified Python compatibility matrix.

For the isolated unit tests:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip pytest
python -m pytest -q
```

The tests cover selected pure helper functions and paper-trading state transitions. They do **not** validate live exchange connectivity, Telegram delivery, every scanner, or profitability.

## Configuration and safety

The bots use Telegram-related environment variables, including `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `PAPER_BOT_TOKEN`, and `PAPER_CHAT_ID`. Set credentials locally; never commit them or share them in issues, pull requests, screenshots, or logs. Revoke and rotate any credential that has been exposed.

Prefer paper trading while evaluating changes. This software can make incorrect calculations or produce misleading signals. Independently review all code and settings before connecting any live account. No performance or profitability is guaranteed.

## Automated checks

GitHub Actions runs the isolated pytest suite on pull requests to `main`, pushes to the documented development branch, and manual dispatches. A green CI run means only that these tests passed in the configured environment; it is not a full integration or trading-safety certification.

The older shell scripts `test_all.sh` and `test_improvements.sh` are historical smoke-check scripts. They refer to legacy paths and backup files and should not be treated as the current automated test suite.

## Versioning and releases

The project follows Semantic Versioning (`MAJOR.MINOR.PATCH`). The first intended public release is `0.1.0`, after maintainer review and merge to `main`. **No release or version tag has been published yet.** See [CHANGELOG.md](CHANGELOG.md) for the release notes and status.

## Adoption and project status

The public repository currently has a small early-stage footprint. A dated snapshot of stars, forks, watchers, issues, and release status is recorded in [ADOPTION.md](ADOPTION.md). These metrics do not establish active users or downstream adoption; no independent deployments or user evidence are currently documented.

This is a personal project under development. Historical maintenance notes do not imply that every component is currently maintained, production-ready, or continuously monitored. Check the commit history, issues, CI runs, and releases for current status.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for bug reports, pull requests, and safety expectations.

## License

This project is licensed under the [MIT License](LICENSE).
