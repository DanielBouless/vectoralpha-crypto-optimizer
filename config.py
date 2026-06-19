from dataclasses import dataclass, field

@dataclass
class OptimizerConfig:
    williams_periods: list[int] = field(default_factory=lambda: list(range(5, 51, 5)))
    dmi_periods: list[int] = field(default_factory=lambda: list(range(5, 51, 5)))
    adx_smoothing: list[int] = field(default_factory=lambda: [5, 10, 14, 20, 30])
    adx_thresholds: list[int] = field(default_factory=lambda: [15, 20, 25, 30, 35])
    initial_capital: float = 10_000
    fee_rate: float = 0.001
    stop_loss: float | None = None
    take_profit: float | None = None
    trailing_stop: float | None = None
    position_size: float = 1.0
    max_trades: int | None = None
    min_trades: int = 8

DEFAULT_PAIRS = ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD", "DOGE/USD"]
TIMEFRAME_SECONDS = {"15m": 900, "30m": 1800, "1h": 3600, "4h": 14400, "1d": 86400}

