"""RAG çekirdeği.

Embedding ve chat modellerini yükler; bir soruyu alıp ilgili bağlamı getirir
ve yalnızca bu bağlama dayanan bir cevap üretir.
"""

from config import CHAT_MODEL_ALIAS, EMBEDDING_MODEL_ALIAS, TOP_K
from foundry import get_manager, load_model
from retrieve import get_top_chunks

SYSTEM_PROMPT = (
    "Sen yalnızca verilen bağlamı kullanan bir asistansın. Cevabını SADECE aşağıdaki "
    "bağlamdan üret. Bağlamda yeterli bilgi yoksa 'Bu konuda elimde bilgi yok.' de. "
    "Mümkünse cevapta kaynağı (köşeli parantezdeki dosya adını) belirt.\n\nBağlam:\n{context}"
)


class RagAssistant:
    """Modelleri bir kez yükleyip birden çok soruyu yanıtlayan asistan."""

    def __init__(self):
        manager = get_manager()
        self.emb_model = load_model(manager, EMBEDDING_MODEL_ALIAS, "Embedding modeli")
        self.emb_client = self.emb_model.get_embedding_client()
        self.chat_model = load_model(manager, CHAT_MODEL_ALIAS, "Chat modeli")
        self.chat_client = self.chat_model.get_chat_client()

    def _build_messages(self, question, context):
        return [
            {"role": "system", "content": SYSTEM_PROMPT.format(context=context)},
            {"role": "user", "content": question},
        ]

    def retrieve_context(self, question, top_k=TOP_K):
        """Soruyu gömer, en ilgili chunk'ları getirir ve bağlam metnini döndürür."""
        query_vec = self.emb_client.generate_embedding(question).data[0].embedding
        results = get_top_chunks(query_vec, top_k=top_k)
        context = "\n".join(f"- [{source}] {content}" for _, source, content in results)
        return context, results

    def answer_query(self, question, top_k=TOP_K, stream=True):
        """Soruyu yanıtlar.

        stream=True ise yanıtı token token ekrana yazar (CLI için). Her durumda
        tam yanıt metnini string olarak döndürür.
        """
        context, _ = self.retrieve_context(question, top_k=top_k)
        messages = self._build_messages(question, context)

        if not stream:
            response = self.chat_client.complete_chat(messages)
            return response.choices[0].message.content

        parts = []
        for chunk in self.chat_client.complete_streaming_chat(messages):
            # Akışın son/özet parçalarında choices boş gelebilir; atla.
            if not chunk.choices:
                continue
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
                parts.append(content)
        print()
        return "".join(parts)

    def close(self):
        """Modelleri bellekten boşaltır."""
        self.emb_model.unload()
        self.chat_model.unload()
