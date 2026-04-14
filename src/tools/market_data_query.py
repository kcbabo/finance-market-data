"""Market data query tool - search and retrieve commodity market data."""

from core.server import mcp


@mcp.tool()
def market_data_query(
    commodity_class: str,
    commodity: str | None = None,
    time_range_days: int = 30,
    signal_type: str = "ALL",
) -> dict:
    """Search and retrieve commodity market data including spot pricing, futures curves, volume, and corporate actions.

    Args:
        commodity_class: Commodity category to query. One of: agricultural, metals, energy, softs, all
        commodity: Specific commodity name (e.g. "wheat", "corn", "soybeans"). If omitted, returns all commodities in the class.
        time_range_days: Lookback window in days (default: 30)
        signal_type: Filter by signal type: PRICE_MOVE, VOLUME_SPIKE, FUTURES_CURVE_SHIFT, CORPORATE_ACTION, ALL (default: ALL)

    Returns:
        Dictionary containing market signals, total count, and query timestamp
    """
    all_signals = [
        {
            "date": "2026-03-30",
            "commodity": "Wheat",
            "signal_type": "PRICE_MOVE",
            "description": "Black Sea export corridor suspended — vessel inspections halted",
            "impact": "BULLISH",
            "magnitude": "HIGH",
            "spot_price_usd": 7.82,
            "price_change_pct": 6.4,
            "futures_front_month_usd": 8.15,
            "volume_vs_avg": 2.1,
        },
        {
            "date": "2026-04-03",
            "commodity": "Soybeans",
            "signal_type": "PRICE_MOVE",
            "description": "Brazil revised Q2 harvest forecast down 8% due to drought conditions in Mato Grosso",
            "impact": "BULLISH",
            "magnitude": "MEDIUM",
            "spot_price_usd": 14.20,
            "price_change_pct": 3.8,
            "futures_front_month_usd": 14.65,
            "volume_vs_avg": 1.6,
        },
        {
            "date": "2026-04-07",
            "commodity": "Corn",
            "signal_type": "PRICE_MOVE",
            "description": "USDA quarterly report showed stockpiles 12% above consensus estimate",
            "impact": "BEARISH",
            "magnitude": "HIGH",
            "spot_price_usd": 4.45,
            "price_change_pct": -4.1,
            "futures_front_month_usd": 4.38,
            "volume_vs_avg": 2.4,
        },
        {
            "date": "2026-04-10",
            "commodity": "Coffee (Arabica)",
            "signal_type": "PRICE_MOVE",
            "description": "Frost warning issued for Minas Gerais region through next week",
            "impact": "BULLISH",
            "magnitude": "MEDIUM",
            "spot_price_usd": 2.48,
            "price_change_pct": 5.2,
            "futures_front_month_usd": 2.61,
            "volume_vs_avg": 1.8,
        },
    ]

    if commodity:
        signals = [s for s in all_signals if s["commodity"].lower() == commodity.lower()]
    else:
        signals = all_signals

    return {
        "signals": signals,
        "total_signals": len(signals),
        "query_timestamp": "2026-04-13T14:30:00Z",
    }
