from paper_trading import PaperTrade, PaperTradingTracker


def signal(direction="LONG"):
    return {
        "symbol": "BTC/USDT:USDT",
        "direction": direction,
        "entry_price": 100.0,
        "risk_params": {
            "stop_loss": 99.0 if direction == "LONG" else 101.0,
            "target": 102.0 if direction == "LONG" else 98.0,
            "max_hold_minutes": 30,
        },
        "score": 80,
    }


def test_paper_trade_serialization_round_trip():
    original = PaperTrade(signal())
    restored = PaperTrade.from_dict(original.to_dict())
    assert restored.symbol == original.symbol
    assert restored.direction == original.direction
    assert restored.entry_price == original.entry_price
    assert restored.status == "OPEN"


def test_long_trade_closes_at_target_and_records_profit(tmp_path):
    tracker = PaperTradingTracker(str(tmp_path / "paper" / "state.json"))
    tracker.add_signal(signal("LONG"))

    closed = tracker.update_trades({"BTC/USDT:USDT": 102.0})

    assert len(closed) == 1
    assert closed[0].status == "WIN"
    assert closed[0].exit_price == 102.0
    assert closed[0].pnl_pct == 2.0
    assert tracker.open_trades == []
    assert tracker.get_stats()["wins"] == 1


def test_short_trade_closes_at_stop_and_records_loss(tmp_path):
    tracker = PaperTradingTracker(str(tmp_path / "state.json"))
    tracker.add_signal(signal("SHORT"))

    closed = tracker.update_trades({"BTC/USDT:USDT": 101.0})

    assert len(closed) == 1
    assert closed[0].status == "LOSS"
    assert closed[0].exit_price == 101.0
    assert closed[0].pnl_pct < 0
    assert tracker.get_stats()["losses"] == 1


def test_tracker_persists_open_trades(tmp_path):
    path = str(tmp_path / "state.json")
    tracker = PaperTradingTracker(path)
    tracker.add_signal(signal())

    restored = PaperTradingTracker(path)
    assert len(restored.open_trades) == 1
    assert restored.open_trades[0].symbol == "BTC/USDT:USDT"
