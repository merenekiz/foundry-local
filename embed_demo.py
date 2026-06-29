"""Faz 1 — Embedding ve anlamsal benzerlik mini-demosu.

Birkaç cümleyi vektöre çevirir, bir sorguyu da gömer ve kosinüs benzerliğine
göre en yakın cümleyi bulur. RAG'ın getirme mantığının çekirdeğini gösterir.
"""

from foundry_local_sdk import Configuration, FoundryLocalManager

from similarity import cosine_similarity

EMBEDDING_MODEL_ALIAS = "qwen3-embedding-0.6b"


def main():
    config = Configuration(app_name="foundry_local_rag")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    emb_model = manager.catalog.get_model(EMBEDDING_MODEL_ALIAS)
    emb_model.download(
        lambda p: print(f"\rEmbedding modeli indiriliyor: {p:.1f}%", end="", flush=True)
    )
    print()
    emb_model.load()
    emb_client = emb_model.get_embedding_client()

    docs = [
        "Kediler küçük evcil hayvanlardır.",
        "Python bir programlama dilidir.",
        "Köpekler sadık hayvanlardır.",
    ]
    # Tüm dokümanları tek çağrıda gömmek, ayrı ayrı çağırmaktan verimlidir.
    doc_vecs = [item.embedding for item in emb_client.generate_embeddings(docs).data]

    query = "Sadık bir evcil hayvan hangisi?"
    query_vec = emb_client.generate_embedding(query).data[0].embedding

    scored = sorted(
        ((cosine_similarity(query_vec, vec), doc) for vec, doc in zip(doc_vecs, docs)),
        reverse=True,
    )

    print(f"Soru: {query}\n")
    for score, doc in scored:
        print(f"  {score:.3f}  {doc}")

    emb_model.unload()


if __name__ == "__main__":
    main()
