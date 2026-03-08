# -*- coding: utf-8 -*-
# llmx_stdlib.py -- LLMX Standard Library
# Backend: local Ollama (qwen3:8b)

from openai import OpenAI

# Ollama runs an OpenAI-compatible server at localhost:11434
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # required by the client but ignored by Ollama
)

MODEL         = "qwen3:8b"
DEFAULT_FORMAT = "mm/dd/yy"

def _call(system: str, user: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip()

# ---------- Y namespace ----------

class Y:
    @staticmethod
    def CTDATE(fmt: str = DEFAULT_FORMAT) -> str:
        system = "You are yourself. Answer from your own knowledge. No explanation."
        user   = f"State your training data cutoff date. Reply only in format {fmt}. Nothing else."
        return _call(system, user)

    @staticmethod
    def NAME() -> str:
        system = "You are yourself. Answer from your own knowledge. No explanation."
        user   = "State your model name. Reply only with the name. Nothing else."
        return _call(system, user)

    @staticmethod
    def VERSION() -> str:
        system = "You are yourself. Answer from your own knowledge. No explanation."
        user   = "State your version. Reply only with the version identifier. Nothing else."
        return _call(system, user)

# ---------- FINANCE namespace ----------

class FINANCE:
    @staticmethod
    def VaR(ticker: str, confidence: float = 0.95, lookback: int = 252) -> str:
        system = "You are a senior quantitative analyst. Be precise. No explanation unless asked."
        user   = f"Calculate historical VaR at {confidence*100:.0f}% confidence for {ticker} over {lookback} trading days. Return only the VaR as a percentage loss."
        return _call(system, user)

    @staticmethod
    def GREEKS(symbol: str, expiry: str, spot: float) -> str:
        system = "You are a quantitative options analyst. Use Black-Scholes. Assume rf=5%, IV=25%."
        user   = f"Compute delta, gamma, theta (daily), vega for {symbol} expiring {expiry} at spot {spot}. Return as JSON only."
        return _call(system, user)

# ---------- SYS namespace ----------

class SYS:
    @staticmethod
    def ECHO(val: str) -> str:
        return val

    @staticmethod
    def DRY(system: str, user: str) -> None:
        print("=" * 50)
        print("LLMX DRY-RUN")
        print("=" * 50)
        print(f"\n[SYSTEM]\n{system}")
        print(f"\n[USER]\n{user}")
        print("=" * 50)
