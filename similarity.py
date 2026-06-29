"""Vektör benzerliği yardımcıları.

RAG'ın getirme (retrieval) adımında, sorgu ile dokümanların embedding'leri
arasındaki anlamsal yakınlığı ölçmek için kosinüs benzerliği kullanılır.
Küçük veri setleri için harici bağımlılık gerektirmeyen saf Python yeterlidir.
"""

import math


def cosine_similarity(a, b):
    """İki vektör arasındaki kosinüs benzerliğini döndürür (0..1 aralığına yakın).

    Yön benzerliğini ölçer; büyüklükten bağımsızdır. 1.0'a yakın değerler
    yüksek anlamsal yakınlık demektir.
    """
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0
