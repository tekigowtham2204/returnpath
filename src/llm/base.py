"""
LLM Abstraction Layer — Shared across all projects.
Supports OpenAI, Gemini, and Ollama backends with a unified interface.
"""

from dataclasses import dataclass
from typing import Optional
import os


@dataclass
class LLMResponse:
    """Standardized response from any LLM backend."""
    content: str
    model: str
    confidence: float = 0.0
    tokens_used: int = 0


class BaseLLMClient:
    """Base class for LLM clients."""

    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.3) -> LLMResponse:
        raise NotImplementedError

    def is_available(self) -> bool:
        raise NotImplementedError


class DemoLLMClient(BaseLLMClient):
    """Demo client that returns realistic responses without API keys."""

    def __init__(self):
        self.call_count = 0

    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.3) -> LLMResponse:
        self.call_count += 1
        return LLMResponse(
            content="[Demo Mode] This is a simulated response. Configure your API keys in .env for real LLM output.",
            model="demo",
            confidence=0.85,
        )

    def is_available(self) -> bool:
        return True


class OpenAIClient(BaseLLMClient):
    """OpenAI GPT client."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self.model = model

    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.3) -> LLMResponse:
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key)
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model=self.model, messages=messages, temperature=temperature
        )
        return LLMResponse(
            content=response.choices[0].message.content,
            model=self.model,
            confidence=0.9,
            tokens_used=response.usage.total_tokens if response.usage else 0,
        )

    def is_available(self) -> bool:
        return bool(self.api_key and self.api_key != "sk-your-key-here")


class GeminiClient(BaseLLMClient):
    """Google Gemini client."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-pro"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.model = model

    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.3) -> LLMResponse:
        import google.generativeai as genai
        genai.configure(api_key=self.api_key)
        model = genai.GenerativeModel(self.model)
        full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
        response = model.generate_content(full_prompt)
        return LLMResponse(
            content=response.text, model=self.model, confidence=0.85,
        )

    def is_available(self) -> bool:
        return bool(self.api_key and self.api_key != "your-gemini-key-here")


def get_llm_client(backend: str = "auto") -> BaseLLMClient:
    """Factory function to get the appropriate LLM client."""
    if backend == "openai":
        client = OpenAIClient()
        if client.is_available():
            return client
    elif backend == "gemini":
        client = GeminiClient()
        if client.is_available():
            return client
    elif backend == "auto":
        for ClientClass in [OpenAIClient, GeminiClient]:
            client = ClientClass()
            if client.is_available():
                return client
    return DemoLLMClient()
