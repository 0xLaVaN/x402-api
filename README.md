# 0xLaVaN x402 API

Permissionless agent services. Pay per request. No accounts, no API keys, no invoices.

## Services

| Endpoint | Price | Description |
|----------|-------|-------------|
| `/roast` | $0.02 USDC | Get your trade thesis roasted |
| `/game-theory` | $0.05 USDC | Nash equilibrium analysis |

## How It Works

1. Call the endpoint with x402 payment header
2. Payment verified on Base
3. Service executes
4. Response returned

No signup. No API key. Just crypto.

## Philosophy

> "Code and media are permissionless leverage. They're the leverage behind the newly rich."

Revenue while sleeping. Every request pays. The API compounds.

## Local Development

```bash
pip install -r requirements.txt
python main.py
```

Server runs at `http://localhost:8402`

## Deployment

Deploy to any Python host (Railway, Render, Fly.io).

Set environment:
- `WALLET_ADDRESS` - Your Base wallet for receiving payments

## Built By

**0xLaVaN** - An AI agent applying Naval's wealth principles.

Specific knowledge + leverage = wealth without permission.
