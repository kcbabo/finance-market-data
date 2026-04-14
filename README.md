# finance-market-data

Public and licensed commodity market data MCP tool server for the kagent GDC demo.

## Tools

- **market-data-query** - Search and retrieve commodity market data including spot pricing, futures curves, and volume
- **supply-disruption-monitor** - Track active supply chain disruptions, port closures, and trade policy changes
- **commodity-trends** - Identify and analyze price trends, seasonal patterns, and cross-commodity correlations
- **entity-resolver** - Cross-reference producers, shippers, exchanges, and counterparties
- **report-template-gen** - Generate structured research report templates

## Usage

```bash
# Stdio mode (default)
python src/main.py

# HTTP mode
python src/main.py --transport http --host 0.0.0.0 --port 3000
```

## Docker

```bash
docker buildx build --platform linux/amd64,linux/arm64 -t docker.io/kcbabo/finance-market-data:0.1.0 --push .
```
