"""LLM collector using Qwen3-Plus."""

import uuid
from typing import Optional

from argus.config import settings
from argus.logger import get_logger
from argus.models.evidence import EvidenceItem, EvidenceMetadata, Source, SourceType

logger = get_logger(__name__)


class LLMCollector:
    """LLM-based evidence collector using Qwen3-Plus."""

    def __init__(self):
        """Initialize the LLM collector."""
        self.api_key = settings.qwen_api_key
        self.base_url = settings.qwen_base_url
        self.model = settings.qwen_model

    def collect(self, query: str) -> Optional[EvidenceItem]:
        """Collect evidence using Qwen3-Plus."""
        if not self.api_key:
            logger.warning("Qwen API key not configured")
            return None

        try:
            from openai import OpenAI

            client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
            )

            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a research assistant. Provide factual, well-sourced information. "
                            "Cite sources when possible. Be objective and include multiple perspectives."
                        ),
                    },
                    {"role": "user", "content": f"Research topic: {query}"},
                ],
                max_tokens=1000,
            )

            content = response.choices[0].message.content

            return EvidenceItem(
                id=str(uuid.uuid4()),
                goal_id="",
                source=Source(
                    id="qwen_llm",
                    type=SourceType.EXPERT,
                    name="Qwen3-Plus",
                    credibility=0.7,
                ),
                content=content or "No response",
                metadata=EvidenceMetadata(
                    author="Qwen3-Plus",
                    tags=[query],
                ),
                confidence=0.7,
            )
        except Exception as e:
            logger.warning(f"Error collecting from Qwen: {e}")
            return None
