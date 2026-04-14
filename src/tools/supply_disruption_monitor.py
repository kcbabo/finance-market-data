"""Supply disruption monitor - track active supply chain disruptions affecting commodity markets."""

from core.server import mcp


@mcp.tool()
def supply_disruption_monitor(
    commodity: str | None = None,
    region: str = "ALL",
    severity: str = "ALL",
    active_only: bool = True,
) -> dict:
    """Track active and recent supply chain disruptions, port closures, weather events, and trade policy changes affecting commodity markets.

    Args:
        commodity: Filter by specific commodity. If omitted, returns all active disruptions.
        region: Filter by geographic region: NORTH_AMERICA, SOUTH_AMERICA, EUROPE, BLACK_SEA, ASIA_PACIFIC, AFRICA, ALL (default: ALL)
        severity: Filter by severity: CRITICAL, HIGH, MEDIUM, LOW, ALL (default: ALL)
        active_only: Only return currently active disruptions (default: true)

    Returns:
        Dictionary containing disruptions and total active count
    """
    all_disruptions = [
        {
            "id": "DIS-2026-0847",
            "commodity": "Wheat",
            "region": "BLACK_SEA",
            "severity": "CRITICAL",
            "status": "ACTIVE",
            "description": "Black Sea grain corridor vessel inspections suspended indefinitely",
            "started": "2026-03-30",
            "estimated_resolution": None,
            "affected_volume_mt_per_month": 4200000,
            "price_impact_estimate_pct": 6.4,
        },
        {
            "id": "DIS-2026-0831",
            "commodity": "Soybeans",
            "region": "SOUTH_AMERICA",
            "severity": "HIGH",
            "status": "ACTIVE",
            "description": "Prolonged drought in Mato Grosso reduces Brazil soybean output forecast by 8%",
            "started": "2026-03-23",
            "estimated_resolution": "2026-05-07",
            "affected_volume_mt_per_month": 2800000,
            "price_impact_estimate_pct": 3.8,
        },
        {
            "id": "DIS-2026-0852",
            "commodity": "Coffee",
            "region": "SOUTH_AMERICA",
            "severity": "MEDIUM",
            "status": "ACTIVE",
            "description": "Frost advisory for Minas Gerais arabica growing region",
            "started": "2026-04-10",
            "estimated_resolution": "2026-04-17",
            "affected_volume_mt_per_month": 180000,
            "price_impact_estimate_pct": 5.2,
        },
    ]

    disruptions = all_disruptions
    if commodity:
        disruptions = [d for d in disruptions if d["commodity"].lower() == commodity.lower()]
    if region != "ALL":
        disruptions = [d for d in disruptions if d["region"] == region]
    if severity != "ALL":
        disruptions = [d for d in disruptions if d["severity"] == severity]

    return {
        "disruptions": disruptions,
        "total_active": len(disruptions),
    }
