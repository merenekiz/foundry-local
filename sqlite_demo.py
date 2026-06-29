"""Faz 1 — SQLite mini-demosu.

Yerel, sunucusuz bir veritabanına satır ekleyip okumayı gösterir. Asıl
projede embedding'ler bu şekilde kalıcı olarak saklanacak.
"""

import sqlite3


def main():
    con = sqlite3.connect("demo.db")
    con.execute(
        "CREATE TABLE IF NOT EXISTS documents "
        "(id INTEGER PRIMARY KEY, content TEXT, embedding TEXT)"
    )
    con.execute(
        "INSERT INTO documents (content, embedding) VALUES (?, ?)",
        ("örnek metin", "[0.1, 0.2]"),
    )
    con.commit()

    for row in con.execute("SELECT id, content FROM documents"):
        print(row)

    con.close()


if __name__ == "__main__":
    main()
