from app.core.errors import ExternalServiceError
from app.repositories.chat_messages import ChatMessageRepository
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    def __init__(self, msg_repo: ChatMessageRepository, llm: OpenRouterClient):
        self._msg_repo = msg_repo
        self._llm = llm

    async def ask(self, user_id: int, request: ChatRequest) -> ChatResponse:
        messages: list[dict] = []

        if request.system:
            messages.append({"role": "system", "content": request.system})

        history = await self._msg_repo.get_last_n(user_id, request.max_history)
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

        messages.append({"role": "user", "content": request.prompt})

        await self._msg_repo.add(user_id, "user", request.prompt)

        try:
            answer = await self._llm.chat(messages, temperature=request.temperature)
        except ExternalServiceError:
            raise

        await self._msg_repo.add(user_id, "assistant", answer)

        return ChatResponse(answer=answer)

    async def get_history(self, user_id: int) -> list[dict]:
        messages = await self._msg_repo.get_last_n(user_id, n=1000)
        return [
            {"role": m.role, "content": m.content, "created_at": m.created_at.isoformat()}
            for m in messages
        ]

    async def clear_history(self, user_id: int) -> None:
        await self._msg_repo.delete_all(user_id)
