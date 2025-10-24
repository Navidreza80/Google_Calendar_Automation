import asyncio
import httpx
import json
from app.config import settings

# Global lock to prevent concurrent requests to Ollama
_OLLAMA_LOCK = asyncio.Lock()

class OllamaClient:
    def __init__(self, base_url=None, model=None):
        self.base_url = str(base_url or settings.ollama_base_url)
        self.model = model or settings.ollama_model

    async def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.2) -> str:
        """
        Generate text from Ollama local API.
        Uses a global lock to prevent concurrent requests causing 503.
        Handles streaming JSON responses.
        """
        async with _OLLAMA_LOCK:
            async with httpx.AsyncClient(base_url=self.base_url, timeout=120.0) as client:
                payload = {
                    "model": self.model,
                    "prompt": prompt,
                    "max_tokens": max_tokens,
                    "temperature": temperature,
                }
                resp = await client.post("/api/generate", json=payload)
                resp.raise_for_status()

                text_parts = []
                for line in resp.text.splitlines():
                    try:
                        obj = json.loads(line)
                        if "response" in obj:
                            text_parts.append(obj["response"])
                    except json.JSONDecodeError:
                        continue

                return "".join(text_parts).strip()


# Singleton instance
ollama = OllamaClient()
