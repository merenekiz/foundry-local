# Yerel RAG Asistanı (Microsoft Foundry Local)

Tamamen cihaz üzerinde, çevrimdışı çalışan bir doküman Soru-Cevap (Q&A) asistanı.
Sorularınızı, yerel bir bilgi tabanından ilgili parçaları getirip (retrieval) bunları
yerel bir dil modeline bağlam olarak vererek (augmentation) yanıtlar (generation) —
yani **RAG** desenini uygular. Model çıkarımı **Microsoft Foundry Local** ile yapılır;
modeller bir kez indikten sonra internet gerekmez.

## Mimari

```
Kullanıcı sorusu
      │
      ▼
  Arayüz (CLI / Streamlit)
      │
      ▼
  RagAssistant (rag.py)
      ├─ Soruyu göm  ──────────────►  Embedding modeli (Foundry Local)
      ├─ Benzer parçaları getir  ──►  SQLite (rag.db)  ◄── ingest.py ile doldurulur
      └─ Bağlam + soru ───────────►  Chat modeli (Foundry Local)
      │
      ▼
  Kaynağa dayalı cevap
```

| Katman | Dosya | Görev |
|---|---|---|
| Yapılandırma | `config.py` | Model takma adları, DB yolu, top_k |
| SDK sarmalayıcı | `foundry.py` | Manager başlatma, model indir/yükle |
| Veri katmanı | `db.py` | SQLite şeması, chunk ekleme/okuma |
| Yükleme | `ingest.py` | Dokümanları chunk'la, göm, kaydet |
| Getirme | `retrieve.py`, `similarity.py` | Kosinüs benzerliğiyle en ilgili chunk'lar |
| RAG çekirdeği | `rag.py` | Soru → bağlam → cevap |
| Arayüz | `main.py` (CLI), `app.py` (Streamlit) | Kullanıcı etkileşimi |

## Kullanılan modeller

- Embedding: `qwen3-embedding-0.6b`
- Chat: `qwen2.5-0.5b`

Hız öncelikli olduğu için küçük modeller seçilmiştir. Takma adları `config.py`'den
değiştirebilirsiniz (mevcut katalog için `foundry model list`).

## Kurulum

Gereksinimler: **Python 3.11+** ve **Foundry Local** (macOS/Windows/Linux, en az 8 GB RAM).

```bash
# 1) Foundry Local
#  macOS:
brew tap microsoft/foundrylocal && brew install foundrylocal
#  Windows:
#  winget install Microsoft.FoundryLocal
foundry --version
foundry model list

# 2) Python ortamı
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Çalıştırma

```bash
# 1) Bilgi tabanını oluştur (data/ klasöründeki dokümanları göm ve SQLite'a yaz)
python ingest.py

# 2) Soru-cevap (komut satırı)
python main.py
```

Opsiyonel web arayüzü:

```bash
pip install streamlit
streamlit run app.py
```

## Kendi dokümanlarınızı eklemek

`data/` klasörüne `.txt` veya `.md` dosyalarınızı koyun, ardından `python ingest.py`
komutunu tekrar çalıştırın. Yükleme idempotenttir: tablo her seferinde sıfırlanıp
yeniden doldurulur.

## Sınırlamalar

- Getirme, tüm vektörleri belleğe alıp tek tek karşılaştırır (brute-force). Bu, küçük
  bilgi tabanları için yeterlidir; binlerce doküman için `sqlite-vec` gibi bir vektör
  uzantısı veya ayrı bir vektör veritabanı gerekir.
- Chunk'lama paragraf bazlıdır; çok uzun paragraflar tek parça olarak gömülür.
- Cevap kalitesi seçilen küçük modelle sınırlıdır; daha büyük modeller `config.py`'den
  denenebilir (yanıt süresi artar).

## Proje yapısı (Faz 1 demoları)

`hello_model.py`, `embed_demo.py`, `sqlite_demo.py` dosyaları, ana uygulamadan bağımsız,
SDK / embedding / SQLite parçalarını tek başına doğrulayan öğrenme/sağlama scriptleridir.

## Kaynaklar

- [Tutorial: Build a RAG application — Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [foundry-local-sdk (PyPI)](https://pypi.org/project/foundry-local-sdk/)
- [microsoft/Foundry-Local (GitHub)](https://github.com/microsoft/Foundry-Local)
