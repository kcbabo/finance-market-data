"""Report template generator - generate structured research report templates."""

from core.server import mcp


@mcp.tool()
def report_template_gen(
    report_type: str,
    commodity_class: str | None = None,
    urgency: str = "ROUTINE",
) -> dict:
    """Generate structured research report templates for different report types.

    Args:
        report_type: One of: RISK_ASSESSMENT, MARKET_BRIEF, TRADE_RECOMMENDATION, PORTFOLIO_REVIEW, INCIDENT_ANALYSIS
        commodity_class: Commodity class to scope the template (optional)
        urgency: IMMEDIATE, PRIORITY, ROUTINE (default: ROUTINE)

    Returns:
        Dictionary containing report template with sections, classification, and retention policy
    """
    templates = {
        "RISK_ASSESSMENT": [
            {"name": "Market overview", "required_fields": ["commodity_class", "time_range", "summary"], "guidance": "High-level market conditions and key drivers"},
            {"name": "Position exposure", "required_fields": ["positions", "hedge_ratios", "pnl"], "guidance": "Current holdings and hedging status"},
            {"name": "Risk assessment", "required_fields": ["risk_factors", "severity", "likelihood"], "guidance": "Identified risks ranked by severity"},
            {"name": "Recommended actions", "required_fields": ["actions", "priority", "deadline"], "guidance": "Prioritized action items with owners"},
        ],
        "MARKET_BRIEF": [
            {"name": "Executive summary", "required_fields": ["summary", "key_drivers"], "guidance": "One-paragraph market overview"},
            {"name": "Price action", "required_fields": ["spot_prices", "futures_curves", "volume"], "guidance": "Recent price movements and volume analysis"},
            {"name": "Supply/demand factors", "required_fields": ["supply_events", "demand_signals"], "guidance": "Key supply and demand developments"},
            {"name": "Outlook", "required_fields": ["forecast", "confidence", "risks"], "guidance": "Near-term price outlook with confidence level"},
        ],
        "TRADE_RECOMMENDATION": [
            {"name": "Recommendation", "required_fields": ["action", "commodity", "size", "rationale"], "guidance": "Clear buy/sell/hold recommendation with sizing"},
            {"name": "Market context", "required_fields": ["current_price", "trend", "catalysts"], "guidance": "Why now — key catalysts and timing"},
            {"name": "Risk/reward", "required_fields": ["target_price", "stop_loss", "risk_reward_ratio"], "guidance": "Defined risk parameters and expected return"},
            {"name": "Execution plan", "required_fields": ["instrument", "venue", "timeline"], "guidance": "How to execute the trade"},
        ],
        "PORTFOLIO_REVIEW": [
            {"name": "Portfolio summary", "required_fields": ["aum", "allocation", "pnl"], "guidance": "Current portfolio state and performance"},
            {"name": "Position review", "required_fields": ["positions", "winners", "losers"], "guidance": "Position-level performance analysis"},
            {"name": "Risk metrics", "required_fields": ["var", "concentration", "hedge_ratios"], "guidance": "Portfolio risk measures and limit utilization"},
            {"name": "Rebalancing recommendations", "required_fields": ["adjustments", "rationale"], "guidance": "Suggested portfolio changes"},
        ],
        "INCIDENT_ANALYSIS": [
            {"name": "Incident summary", "required_fields": ["event", "date", "affected_commodities"], "guidance": "What happened and when"},
            {"name": "Market impact", "required_fields": ["price_impact", "volume_impact", "duration"], "guidance": "Quantified market impact"},
            {"name": "Historical precedent", "required_fields": ["comparable_events", "outcomes"], "guidance": "Similar past events and how they resolved"},
            {"name": "Action items", "required_fields": ["immediate_actions", "monitoring_plan"], "guidance": "Response actions and ongoing monitoring"},
        ],
    }

    sections = templates.get(report_type, templates["MARKET_BRIEF"])

    return {
        "template": {
            "report_type": report_type,
            "sections": sections,
            "classification_default": "CONFIDENTIAL — INTERNAL USE ONLY",
            "retention_policy": "7 years per CFTC Rule 1.31",
        },
    }
