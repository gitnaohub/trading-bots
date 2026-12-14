import json

from check_helpers import parse_check_argument, format_trading_guidance


def test_parse_symbol_adds_usdt_settlement_suffix():
    assert parse_check_argument("btc", "unused.json") == ("BTC/USDT:USDT", None)


def test_parse_existing_usdt_symbol_is_not_duplicated():
    assert parse_check_argument("BTC/USDT:USDT", "unused.json") == ("BTC/USDT:USDT", None)


def test_parse_scan_result_number(tmp_path):
    result_file = tmp_path / "scan.json"
    result_file.write_text(json.dumps({
        "qualified": [{"symbol": "ETH/USDT:USDT"}],
        "near_misses": [{"symbol": "SOL/USDT:USDT"}],
    }))
    assert parse_check_argument("2", str(result_file)) == ("SOL/USDT:USDT", None)


def test_parse_number_without_scan_results_returns_help(tmp_path):
    symbol, error = parse_check_argument("1", str(tmp_path / "missing.json"))
    assert symbol is None
    assert "No scan results" in error


def test_trading_guidance_reports_mixed_timeframes():
    text = format_trading_guidance(
        "Bullish", "Bearish", 100.0, 95.0, 105.0, 93.0, 108.0
    )
    assert "Mixed signals" in text
