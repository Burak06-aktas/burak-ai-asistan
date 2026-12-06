
"""GGUF tabanlı sohbet modeli."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from llama_cpp import Llama


SYSTEM_PROMPT = (
    "Sen Türkçe konuşan, bilgili, nazik ve güvenilir bir yapay zekâ asistanısın. "
    "Soruları açık, anlaşılır ve doğru cevapla. "
    "Bilmediğin bilgileri uydurma. "
    "Gerçek olmayan uygulama, kişi veya kaynak isimleri üretme. "
    "Gereksiz ayrıntılardan kaçın ve kullanıcının sorusuna odaklan."
)


def build_messages(
    history: list[dict[str, str]],
    user_message: str,
) -> list[dict[str, str]]:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    messages.extend(
        {
            "role": item["role"],
            "content": item["content"],
        }
        for item in history
        if item.get("role") in {"user", "assistant"}
        and isinstance(item.get("content"), str)
    )

    messages.append({"role": "user", "content": user_message})
    return messages


@dataclass
class ChatModel:
    max_new_tokens: int = 450

    def __post_init__(self):
        model_path = (
            Path(__file__).resolve().parents[2]
            / "models"
            / "qwen2.5-3b-instruct-q4_k_m.gguf"
        )

        if not model_path.exists():
            raise FileNotFoundError(
                f"Model dosyası bulunamadı: {model_path}"
            )

        try:
            self.model = Llama(
                model_path=str(model_path),
                n_ctx=4096,
                n_threads=2,
                n_gpu_layers=0,
                verbose=False,
            )
        except Exception as exc:
            raise RuntimeError(
                "Qwen 3B modeli yüklenemedi."
            ) from exc

    def generate(
        self,
        user_message: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        messages = build_messages(history or [], user_message)

        try:
            response = self.model.create_chat_completion(
                messages=messages,
                max_tokens=self.max_new_tokens,
                temperature=0.3,
                top_p=0.85,
                repeat_penalty=1.1,
            )

            return response["choices"][0]["message"]["content"].strip()

        except Exception as exc:
            raise RuntimeError(
                "Yanıt oluşturulurken bir hata meydana geldi."
            ) from exc
