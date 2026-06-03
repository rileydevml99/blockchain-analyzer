# 📊 Blockchain Analyzer

Real-time blockchain analytics platform — whale tracking, DeFi TVL monitoring, smart money flow detection, and on-chain metrics.

## Features

- **Whale Tracker**: Monitor large transfers (> $100K) across ETH, BSC, Arbitrum
- **DeFi Monitor**: Real-time TVL changes, yield farming opportunities
- **Smart Money**: Track known profitable wallets and their movements
- **Token Scanner**: New token deployment detection with risk scoring
- **Mempool Watcher**: Pending transaction analysis and MEV detection
- **Alerts**: Telegram/Discord notifications for significant events

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  RPC Nodes   │────▶│  Indexers    │────▶│  Analyzers  │
│  (ETH/BSC)   │     │  (Real-time) │     │             │
└─────────────┘     └──────────────┘     └──────┬──────┘
                                                 │
┌─────────────┐     ┌──────────────┐            │
│  Alerts      │◀────│  Dashboard   │◀───────────┘
│  (TG/Discord)│     │  (FastAPI)   │
└─────────────┘     └──────────────┘
```

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Add your RPC endpoints and API keys
python main.py
```

## Modules

```bash
# Whale tracker
python -m monitors.whale_tracker --chain eth --min-amount 100000

# DeFi TVL monitor
python -m monitors.defi_tvl --protocols aave,compound,lido

# Token scanner
python -m analyzers.token_scanner --chain eth --min-liquidity 50000

# Mempool watcher
python -m monitors.mempool --chain eth --filter swaps
```

## API

```bash
# Get recent whale transfers
curl http://localhost:8080/api/whales?chain=eth&min_amount=100000

# Get DeFi TVL summary
curl http://localhost:8080/api/defi/tvl

# Get top movers
curl http://localhost:8080/api/tokens/trending
```

## License

MIT
