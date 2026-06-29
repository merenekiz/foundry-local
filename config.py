"""Proje genelinde paylaşılan sabitler.

Model takma adları, veritabanı yolu ve getirme parametreleri tek bir yerden
yönetilir; böylece bir değişiklik tüm modüllere yansır.
"""

# Foundry Local SDK için uygulama adı (servis/önbellek ayrımı için kullanılır).
APP_NAME = "foundry_local_rag"

# Model katalog takma adları.
# Hız öncelikli olduğundan küçük modeller seçilmiştir.
# Takma adlar değişirse `foundry model list` çıktısına göre güncelleyin.
EMBEDDING_MODEL_ALIAS = "qwen3-embedding-0.6b"
CHAT_MODEL_ALIAS = "qwen2.5-0.5b"

# SQLite veritabanı dosyası (proje köküne göre).
DB_PATH = "rag.db"

# Bilgi tabanı dokümanlarının bulunduğu klasör.
DATA_DIR = "data"

# Bir soru için getirilecek en benzer chunk sayısı.
TOP_K = 3
