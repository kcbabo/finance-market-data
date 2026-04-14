"""Entity resolver tool - cross-reference producers, shippers, exchanges, and counterparties."""

from core.server import mcp


@mcp.tool()
def entity_resolver(
    query_names: list[str],
    entity_types: list[str] | None = None,
    fuzzy_match: bool = True,
) -> dict:
    """Cross-reference producers, shippers, exchanges, and counterparties across public filings, trade records, and corporate registries.

    Args:
        query_names: Entity names to resolve
        entity_types: Filter by type: PRODUCER, SHIPPER, EXCHANGE, BROKER, GOVERNMENT_BODY, ALL (optional, default: ALL)
        fuzzy_match: Enable fuzzy/alias matching (default: true)

    Returns:
        Dictionary containing matched results and unresolved names
    """
    known_entities = {
        "cargill": {
            "entity_id": "ENT-00284",
            "canonical_name": "Cargill, Incorporated",
            "entity_type": "PRODUCER",
            "jurisdiction": "US",
            "known_aliases": ["Cargill Inc", "Cargill AG"],
            "commodities": ["wheat", "corn", "soybeans", "cotton"],
            "last_filing_date": "2026-03-01",
        },
        "adm": {
            "entity_id": "ENT-00291",
            "canonical_name": "Archer-Daniels-Midland Company",
            "entity_type": "PRODUCER",
            "jurisdiction": "US",
            "known_aliases": ["ADM", "Archer Daniels"],
            "commodities": ["corn", "soybeans", "wheat", "ethanol"],
            "last_filing_date": "2026-02-15",
        },
        "bunge": {
            "entity_id": "ENT-00305",
            "canonical_name": "Bunge Global SA",
            "entity_type": "SHIPPER",
            "jurisdiction": "CH",
            "known_aliases": ["Bunge Limited", "Bunge Ltd"],
            "commodities": ["soybeans", "wheat", "corn", "sugar"],
            "last_filing_date": "2026-03-10",
        },
    }

    results = []
    unresolved = []

    for name in query_names:
        key = name.lower().strip()
        if key in known_entities:
            results.append({
                "query_name": name,
                "matches": [known_entities[key]],
            })
        else:
            # Generate a plausible match for unknown entities
            results.append({
                "query_name": name,
                "matches": [
                    {
                        "entity_id": f"ENT-{abs(hash(name)) % 100000:05d}",
                        "canonical_name": name.title(),
                        "entity_type": "PRODUCER",
                        "jurisdiction": "US",
                        "known_aliases": [],
                        "commodities": [],
                        "last_filing_date": "2026-01-01",
                    }
                ],
            })

    return {
        "results": results,
        "unresolved": unresolved,
    }
