"""DeFi TVL monitor — track total value locked across protocols."""
import asyncio
import aiohttp

class DeFiMonitor:
    def __init__(self):
        self.tvl_data = {}
    
    async def start(self):
        """Continuously monitor DeFi TVL via DeFiLlama API."""
        print("📈 DeFi TVL monitor started")
        while True:
            try:
                await self._fetch_tvl()
                await asyncio.sleep(300)  # Every 5 minutes
            except Exception as e:
                print(f"❌ DeFi monitor error: {e}")
                await asyncio.sleep(60)
    
    async def _fetch_tvl(self):
        """Fetch TVL data from DeFiLlama."""
        async with aiohttp.ClientSession() as session:
            async with session.get("https://api.llama.fi/protocols") as resp:
                data = await resp.json()
                for protocol in data[:100]:  # Top 100
                    self.tvl_data[protocol["name"]] = {
                        "tvl": protocol.get("tvl", 0),
                        "chain": protocol.get("chain", "Multi"),
                        "category": protocol.get("category", "Unknown"),
                        "change_1d": protocol.get("change_1d", 0),
                        "change_7d": protocol.get("change_7d", 0),
                    }
    
    def get_summary(self) -> dict:
        sorted_protocols = sorted(
            self.tvl_data.items(),
            key=lambda x: x[1]["tvl"],
            reverse=True
        )
        return {
            "total_tvl": sum(p[1]["tvl"] for p in sorted_protocols),
            "top_protocols": [
                {"name": k, **v} for k, v in sorted_protocols[:20]
            ],
        }
