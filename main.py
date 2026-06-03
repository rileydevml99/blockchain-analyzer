#!/usr/bin/env python3
"""
Blockchain Analyzer — Real-time on-chain analytics.
Whale tracking, DeFi monitoring, smart money detection.
"""
import asyncio
import os
from dotenv import load_dotenv
from fastapi import FastAPI
import uvicorn

from monitors.whale_tracker import WhaleTracker
from monitors.defi_tvl import DeFiMonitor
from analyzers.token_scanner import TokenScanner

load_dotenv()

app = FastAPI(title="Blockchain Analyzer", version="1.0.0")
whale_tracker = WhaleTracker()
defi_monitor = DeFiMonitor()
token_scanner = TokenScanner()

@app.get("/api/whales")
async def get_whale_transfers(chain: str = "eth", min_amount: int = 100000):
    return {"transfers": whale_tracker.get_recent(chain, min_amount)}

@app.get("/api/defi/tvl")
async def get_defi_tvl():
    return {"tvl": defi_monitor.get_summary()}

@app.get("/api/tokens/trending")
async def get_trending_tokens():
    return {"tokens": token_scanner.get_trending()}

@app.get("/health")
async def health():
    return {"status": "running", "chains": ["eth", "bsc", "arb"]}

async def run_monitors():
    """Background monitoring loop."""
    print("🔍 Starting blockchain monitors...")
    
    tasks = [
        whale_tracker.start(),
        defi_monitor.start(),
        token_scanner.start(),
    ]
    
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    import threading
    
    # Run monitors in background
    loop = asyncio.new_event_loop()
    threading.Thread(target=loop.run_until_complete, args=(run_monitors(),), daemon=True).start()
    
    # Run API server
    port = int(os.getenv("PORT", "8080"))
    print(f"📊 Blockchain Analyzer running on port {port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
