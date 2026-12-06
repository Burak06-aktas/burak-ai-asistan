
from unittest.mock import MagicMock

from yzo205_chat.model import (
    ChatModel,
    SYSTEM_PROMPT,
    build_messages,
)


def test_build_messages_includes_system_history_and_current_user():
    history = [
        {"role": "user", "content": "Merhaba"},
        {"role": "assistant", "content": "Merhaba!"},
        {"role": "system", "content": "ignore"},
        {"role": "other", "content": "ignore"},
    ]

    messages = build_messages(history, "Nasılsın?")

    assert messages == [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Merhaba"},
        {"role": "assistant", "content": "Merhaba!"},
        {"role": "user", "content": "Nasılsın?"},
    ]


def test_build_messages_without_history():
    messages = build_messages([], "Merhaba")

    assert len(messages) == 2
    assert messages[0]["role"] == "system"
    assert messages[1]["content"] == "Merhaba"


def test_generate_returns_trimmed_response():
    model = ChatModel.__new__(ChatModel)
    model.max_new_tokens = 450
    model.model = MagicMock()

    model.model.create_chat_completion.return_value = {
        "choices": [
            {"message": {"content": "  Merhaba Burak!  "}}
        ]
    }

    result = model.generate("Merhaba")

    assert result == "Merhaba Burak!"
    model.model.create_chat_completion.assert_called_once()
