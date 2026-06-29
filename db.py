"""SQLite veri katmanı.

Doküman parçaları (chunk) ve bunların embedding vektörleri burada saklanır.
Embedding'ler JSON metni olarak tutulur; küçük veri setleri için yeterlidir.
"""

import json
import sqlite3

from config import DB_PATH


def get_connection():
    """Veritabanına bir bağlantı açar."""
    return sqlite3.connect(DB_PATH)


def init_db(con=None):
    """`chunks` tablosunu (yoksa) oluşturur."""
    own = con is None
    con = con or get_connection()
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT NOT NULL  -- JSON olarak serileştirilmiş float listesi
        )
        """
    )
    con.commit()
    if own:
        con.close()


def clear_chunks(con):
    """Tablodaki tüm satırları siler (ingestion'ı idempotent yapmak için)."""
    con.execute("DELETE FROM chunks")
    con.commit()


def insert_chunk(con, source, content, embedding):
    """Tek bir chunk'ı kaynak adı ve embedding'i ile birlikte ekler."""
    con.execute(
        "INSERT INTO chunks (source, content, embedding) VALUES (?, ?, ?)",
        (source, content, json.dumps(embedding)),
    )


def fetch_all_chunks(con=None):
    """Tüm chunk'ları (source, content, embedding) olarak döndürür.

    Embedding'ler JSON'dan tekrar float listesine çözülür.
    """
    own = con is None
    con = con or get_connection()
    rows = con.execute("SELECT source, content, embedding FROM chunks").fetchall()
    if own:
        con.close()
    return [(source, content, json.loads(emb)) for source, content, emb in rows]


def count_chunks(con=None):
    """Tablodaki chunk sayısını döndürür."""
    own = con is None
    con = con or get_connection()
    count = con.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    if own:
        con.close()
    return count
