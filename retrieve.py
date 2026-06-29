"""Getirme (retrieval) katmanı.

Bir sorgu vektörüne anlamca en yakın chunk'ları SQLite'tan bulur. Küçük veri
setleri için tüm vektörleri belleğe alıp kosinüs benzerliği hesaplamak yeterlidir.
"""

from config import TOP_K
from db import fetch_all_chunks
from similarity import cosine_similarity


def get_top_chunks(query_embedding, top_k=TOP_K):
    """Sorgu embedding'ine en benzer top_k chunk'ı döndürür.

    Her sonuç (score, source, content) üçlüsüdür ve skora göre azalan sıradadır.
    """
    rows = fetch_all_chunks()
    scored = [
        (cosine_similarity(query_embedding, embedding), source, content)
        for source, content, embedding in rows
    ]
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:top_k]
