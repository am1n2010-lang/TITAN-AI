"""Descriptive statistics adapted from terminal/util.py in TITAN AI."""
from __future__ import annotations
import math
from datetime import datetime, timezone


def fnum(v, digits=2) -> str:
    if v is None or (isinstance(v, float) and not math.isfinite(v)):
        return "—"
    a = abs(v)
    if a >= 1e12:
        return f"{v / 1e12:.{digits}f} трлн"
    if a >= 1e9:
        return f"{v / 1e9:.{digits}f} млрд"
    if a >= 1e6:
        return f"{v / 1e6:.{digits}f} млн"
    if a >= 1e3:
        return f"{v:,.0f}".replace(",", " ")
    if a >= 1:
        return f"{v:.{digits}f}"
    if a == 0:
        return "0"
    # мелкие цены мемкоинов: 4 значащие цифры
    return f"{v:.{max(2, -int(math.floor(math.log10(a))) + 3)}f}"


def fpct(v, digits=2) -> str:
    return "—" if v is None else f"{v:+.{digits}f}%"


def utc(ms: int | None) -> str:
    if not ms:
        return "—"
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def pct_dev(a, b) -> float | None:
    if not a or not b:
        return None
    return abs(a / b - 1) * 100


def daily_returns(prices: list[float]) -> list[float]:
    return [math.log(prices[i] / prices[i - 1]) for i in range(1, len(prices)) if prices[i - 1] > 0 and prices[i] > 0]


def max_drawdown(prices: list[float]) -> float | None:
    if len(prices) < 2:
        return None
    peak, dd = prices[0], 0.0
    for p in prices:
        peak = max(peak, p)
        if peak > 0:
            dd = max(dd, 1 - p / peak)
    return dd * 100
