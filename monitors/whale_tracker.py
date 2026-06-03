"""Whale tracker — monitor large on-chain transfers."""
import asyncio
import aiohttp
import os
import time

class WhaleTracker:
    def __init__(self):
        self.transfers = []
        self.min_amount = int(os.getenv("WHALE_MIN_AMOUNT", "100000"))
        self.etherscan_key = os.getenv("ETHERSCAN_API_KEY", "")
    
    async def start(self):
        """Continuously monitor for whale transfers."""
        print(f"🐋 Whale tracker started (min: ${self.min_amount:,})")
        while True:
            try:
                await self._scan_eth()
                await asyncio.sleep(30)
            except Exception as e:
                print(f"❌ Whale tracker error: {e}")
                await asyncio.sleep(60)
    
    async def _scan_eth(self):
        """Scan Ethereum for large transfers via Etherscan API."""
        if not self.etherscan_key:
            return
        
        url = "https://api.etherscan.io/api"
        params = {
            "module": "account",
            "action": "txlist",
            "address": "0x0000000000000000000000000000000000000000",
            "startblock": 0,
            "endblock": 99999999,
            "sort": "desc",
            "apikey": self.etherscan_key,
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as resp:
                data = await resp.json()
                if data.get("status") == "1":
                    for tx in data.get("result", [])[:50]:
                        value_eth = int(tx.get("value", "0")) / 1e18
                        if value_eth * 3000 >= self.min_amount:  # Assuming ~$3000/ETH
                            self.transfers.append({
                                "hash": tx["hash"],
                                "from": tx["from"],
                                "to": tx["to"],
                                "value_eth": round(value_eth, 4),
                                "value_usd": round(value_eth * 3000),
                                "timestamp": int(tx["timeStamp"]),
                                "chain": "ethereum",
                            })
    
    def get_recent(self, chain: str = "eth", min_amount: int = 100000, limit: int = 50) -> list:
        filtered = [
            t for t in self.transfers
            if t["chain"] == chain and t["value_usd"] >= min_amount
        ]
        return filtered[:limit]
