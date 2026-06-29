"""Veri yükleme (ingestion) hattı.

`data/` klasöründeki dokümanları parçalara böler, her parça için embedding
üretir ve SQLite'a kaydeder. Tekrar çalıştırıldığında tablo önce temizlenir,
böylece sonuç idempotenttir.
"""

import glob
import os

from config import DATA_DIR, EMBEDDING_MODEL_ALIAS
from db import clear_chunks, count_chunks, get_connection, init_db, insert_chunk
from foundry import get_manager, load_model


def load_documents(folder=DATA_DIR):
    """Klasördeki tüm metin dosyalarını (ad, içerik) çiftleri olarak okur."""
    docs = []
    for path in sorted(glob.glob(os.path.join(folder, "*.*"))):
        with open(path, "r", encoding="utf-8") as f:
            docs.append((os.path.basename(path), f.read()))
    return docs


def chunk_text(text):
    """Metni boş satırla ayrılmış paragraflara böler.

    Basit ama RAG için etkili bir strateji: her paragraf bağımsız bir bilgi
    parçası olarak getirme adımında değerlendirilir.
    """
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def main():
    init_db()
    con = get_connection()
    clear_chunks(con)  # Her çalıştırmada baştan kur

    manager = get_manager()
    emb_model = load_model(manager, EMBEDDING_MODEL_ALIAS, "Embedding modeli")
    emb_client = emb_model.get_embedding_client()

    total = 0
    for source, text in load_documents():
        chunks = chunk_text(text)
        if not chunks:
            continue
        # Bir dosyanın tüm parçalarını tek çağrıda gömmek daha verimlidir.
        vectors = [item.embedding for item in emb_client.generate_embeddings(chunks).data]
        for chunk, vector in zip(chunks, vectors):
            insert_chunk(con, source, chunk, vector)
            total += 1

    con.commit()
    con.close()
    emb_model.unload()

    print(f"{total} chunk kaydedildi. Veritabanındaki toplam: {count_chunks()}")


if __name__ == "__main__":
    main()
