# Trading Bots & Monitoring Systems

A Python-based collection of cryptocurrency market scanners, Telegram bots, and paper-trading tools. The repository contains multiple scanner versions so their signals and paper-trading results can be inspected separately.

> **Risk notice:** This is experimental software, not investment advice or a promise of trading performance. Cryptocurrency markets are volatile. Start with paper trading, inspect the code, and independently verify every setting before connecting any exchange account. Never commit API keys, bot tokens, chat IDs, account data, or trading logs.

## What's included

### Scanner bots
- **V3 scanner** (`telegram_bot_v3.py` and associated scanner scripts): market scanning, Telegram notifications, and paper-trading integration.
- **V4 scanner** (`telegram_bot_v4.py`): a separate scanner version with different RSI thresholds and filtering.
- **Paper-trading Telegram bot** (`paper_trading_bot.py`): tools for viewing and comparing recorded V3/V4 paper-trading results.

### Monitoring and utilities
- `paper_trading_monitor_v3.py` — monitors V3 scanner signals.
- `paper_trading.py` — paper-trading tracking library.
- Shell scripts — start, stop, inspect, and compare selected services. Check each script before running it; script names and availability may change as the project evolves.

## Requirements

The current setup notes list Python 3 and these packages:
- `python-telegram-bot`
- `requests`
- `ccxt`

Install the listed packages in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install python-telegram-bot requests ccxt
```

Required versions and any additional dependencies should be confirmed against the individual scripts before use. No dependency lockfile or tested Python-version matrix is currently documented.

## Configuration

The existing bot setup uses these environment variables:
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`
- `PAPER_BOT_TOKEN`
- `PAPER_CHAT_ID`

Set credentials in your local shell or a private environment file excluded from version control. Do not paste secrets into issues, pull requests, screenshots, or logs. Revoke and rotate any credential that has been exposed.

Example for a temporary shell session (replace placeholders locally):

```bash
export TELEGRAM_BOT_TOKEN="your-token"
export TELEGRAM_CHAT_ID="your-chat-id"
export PAPER_BOT_TOKEN="your-paper-bot-token"
export PAPER_CHAT_ID="your-paper-chat-id"
```

## Running

The repository's existing setup notes use:

```bash
./start_paper_bot.sh
```

Before starting a service:
1. Read the script and confirm which processes it launches.
2. Confirm the environment variables are set.
3. Prefer paper-trading mode while evaluating changes.
4. Avoid starting the same service manually and through a wrapper script at the same time; duplicate processes can cause confusing behaviour and unnecessary API requests.

Use relevant stop/status scripts only after checking their contents and intended process names.

## Data and logs

The project has used JSON files for paper-trading and scanner data, with logs stored under `logs/`. These files may contain operational or account-related information. Review them before sharing, and do not commit private trading records or credentials.

## Development and verification

This repository's documentation describes prior maintenance and improvements, but a repeatable automated test suite and CI status are not yet documented. Treat historical test notes as historical; run and record current checks before relying on a change.

When contributing:
- Keep changes focused and explain the reason for each change.
- Never include secrets, personal data, or private trading records.
- Include reproduction steps for bug reports.
- Describe whether a change was tested with paper trading, mocked data, or live external services.
- Do not describe a strategy as profitable without reproducible, clearly scoped evidence that includes fees, slippage, and the test period.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution process.

## Project status

This is a personal project under development when its maintainer is currently working on it. Historical maintenance notes do not imply that every component is currently maintained, production-ready, or continuously monitored. Check the commit history and open issues for the latest verifiable status.

## License

No license is currently declared in this repository. Until the maintainer chooses and adds a license, do not assume that the code is available for reuse, redistribution, or modification under an open-source license.
