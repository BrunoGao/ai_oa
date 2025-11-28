"""
LLM client wrapper
大模型客户端封装 - 统一接口支持多种 LLM 提供商
"""
from typing import List, Dict, Optional, Any, Protocol
from enum import Enum

from app.clients.http import http_client
from app.core.logging import get_logger
from app.core.config import settings
from app.core.exceptions import ExternalServiceException

logger = get_logger(__name__)


class LLMProvider(str, Enum):
    """LLM provider types"""

    OPENAI = "openai"
    OPENROUTER = "openrouter"
    OLLAMA = "ollama"
    QWEN = "qwen"
    DEEPSEEK = "deepseek"


class LLMClient(Protocol):
    """
    LLM client protocol

    All LLM clients should implement this interface
    """

    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: str,
        **kwargs: Any,
    ) -> str:
        """
        Send chat completion request

        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Model name
            **kwargs: Additional parameters (temperature, max_tokens, etc.)

        Returns:
            Generated text response
        """
        ...


class OpenAILLMClient:
    """
    OpenAI-compatible LLM client

    Supports: OpenAI, OpenRouter, DeepSeek, etc.
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.openai.com/v1",
        default_model: str = "gpt-3.5-turbo",
    ):
        """
        Initialize OpenAI client

        Args:
            api_key: API key
            base_url: Base URL for API
            default_model: Default model name
        """
        self.api_key = api_key
        self.base_url = base_url
        self.default_model = default_model

    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False,
        **kwargs: Any,
    ) -> str:
        """
        Send chat completion request

        Args:
            messages: List of messages [{"role": "user", "content": "..."}]
            model: Model name (optional, uses default if not provided)
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens to generate
            stream: Whether to stream the response
            **kwargs: Additional parameters

        Returns:
            Generated text response

        Example:
            client = OpenAILLMClient(api_key="sk-...")

            response = await client.chat(
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": "Hello, how are you?"}
                ],
                model="gpt-3.5-turbo",
            )

            print(response)  # "I'm doing well, thank you!"
        """
        model = model or self.default_model

        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "stream": stream,
            **kwargs,
        }

        if max_tokens:
            payload["max_tokens"] = max_tokens

        try:
            logger.info(f"Calling LLM API: model={model}, messages={len(messages)}")

            response = await http_client.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=60.0,  # LLM calls can take longer
            )

            data = response.json()
            content = data["choices"][0]["message"]["content"]

            logger.info(f"LLM response received: {len(content)} characters")

            return content

        except Exception as e:
            logger.error(f"LLM API call failed: {str(e)}")
            raise ExternalServiceException(f"LLM API call failed: {str(e)}")


class OllamaLLMClient:
    """
    Ollama local LLM client
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        default_model: str = "llama2",
    ):
        """
        Initialize Ollama client

        Args:
            base_url: Ollama server URL
            default_model: Default model name
        """
        self.base_url = base_url
        self.default_model = default_model

    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        **kwargs: Any,
    ) -> str:
        """
        Send chat request to Ollama

        Args:
            messages: List of messages
            model: Model name (optional)
            temperature: Sampling temperature
            **kwargs: Additional parameters

        Returns:
            Generated text response
        """
        model = model or self.default_model

        # Ollama uses a different format
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature,
            },
        }

        try:
            logger.info(f"Calling Ollama API: model={model}")

            response = await http_client.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=120.0,  # Ollama can be slower
            )

            data = response.json()
            content = data["message"]["content"]

            logger.info(f"Ollama response received: {len(content)} characters")

            return content

        except Exception as e:
            logger.error(f"Ollama API call failed: {str(e)}")
            raise ExternalServiceException(f"Ollama API call failed: {str(e)}")


# Factory function to create LLM client
def create_llm_client(
    provider: LLMProvider = LLMProvider.OPENAI,
    api_key: Optional[str] = None,
    base_url: Optional[str] = None,
    model: Optional[str] = None,
) -> LLMClient:
    """
    Factory function to create LLM client

    Args:
        provider: LLM provider type
        api_key: API key (required for cloud providers)
        base_url: Base URL (optional, provider-specific default used)
        model: Default model name (optional)

    Returns:
        LLM client instance

    Example:
        # OpenAI
        client = create_llm_client(
            provider=LLMProvider.OPENAI,
            api_key="sk-...",
        )

        # OpenRouter
        client = create_llm_client(
            provider=LLMProvider.OPENROUTER,
            api_key="sk-or-...",
            base_url="https://openrouter.ai/api/v1",
        )

        # Ollama (local)
        client = create_llm_client(
            provider=LLMProvider.OLLAMA,
            base_url="http://localhost:11434",
            model="llama2",
        )
    """
    if provider == LLMProvider.OLLAMA:
        return OllamaLLMClient(
            base_url=base_url or "http://localhost:11434",
            default_model=model or "llama2",
        )

    # OpenAI-compatible providers
    provider_defaults = {
        LLMProvider.OPENAI: {
            "base_url": "https://api.openai.com/v1",
            "model": "gpt-3.5-turbo",
        },
        LLMProvider.OPENROUTER: {
            "base_url": "https://openrouter.ai/api/v1",
            "model": "openai/gpt-3.5-turbo",
        },
        LLMProvider.DEEPSEEK: {
            "base_url": "https://api.deepseek.com/v1",
            "model": "deepseek-chat",
        },
        LLMProvider.QWEN: {
            "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
            "model": "qwen-turbo",
        },
    }

    defaults = provider_defaults.get(provider, provider_defaults[LLMProvider.OPENAI])

    if not api_key:
        raise ValueError(f"API key required for provider: {provider}")

    return OpenAILLMClient(
        api_key=api_key,
        base_url=base_url or defaults["base_url"],
        default_model=model or defaults["model"],
    )
