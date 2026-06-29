# Yerel RAG Asistanı

Tamamen cihaz üzerinde, **çevrimdışı** çalışan bir doküman Soru-Cevap (Q&A) asistanı.
Sorularınızı, yerel bir bilgi tabanından ilgili metin parçalarını getirip (retrieval)
bunları bir dil modeline bağlam olarak vererek (augmentation) yanıtlar (generation) —
yani **RAG (Retrieval-Augmented Generation)** desenini uygular.

Model çıkarımı **Microsoft Foundry Local** ile yapılır; modeller bir kez indikten sonra
internet bağlantısı gerekmez. Veri ve embedding'ler yerel bir **SQLite** dosyasında tutulur.

> Bulut yok, API anahtarı yok, veri dışarı çıkmaz.

---

## İçindekiler
- [Özellikler](#özellikler)
- [Mimari](#mimari)
- [Gereksinimler](#gereksinimler)
- [Kurulum](#kurulum)
- [Çalıştırma](#çalıştırma)
- [Kendi dokümanlarınızı eklemek](#kendi-dokümanlarınızı-eklemek)
- [Yapılandırma](#yapılandırma)
- [Proje yapısı](#proje-yapısı)
- [Nasıl çalışır?](#nasıl-çalışır)
- [Sorun giderme](#sorun-giderme)
- [Sınırlamalar](#sınırlamalar)
- [Kaynaklar](#kaynaklar)

---

## Özellikler

- 🔌 **Tamamen çevrimdışı** — modeller indikten sonra ağ erişimi gerekmez.
- 🧠 **RAG hattı** — anlamsal getirme + kaynağa dayalı cevap üretimi.
- 📚 **Kaynak gösterimi** — her cevap, bilgiyi hangi dokümandan aldığını belirtir.
- 🗄️ **Kalıcı depolama** — chunk'lar ve embedding'ler SQLite'ta saklanır.
- 🛡️ **Sorumlu çıktı** — bağlamda bilgi yoksa model "bilmiyorum" der, uydurmaz.
- 💻 **İki arayüz** — komut satırı (CLI) ve opsiyonel Streamlit web arayüzü.

## Mimari

```
            Kullanıcı sorusu
                  │
                  ▼
        Arayüz (main.py / app.py)
                  │
                  ▼
          RagAssistant (rag.py)
   ┌──────────────┼───────────────────────────┐
   │              │                            │
   ▼              ▼                            ▼
Soruyu göm   Benzer parçaları getir      Bağlam + soru ile cevap üret
(embedding)  (retrieve.py → SQLite)       (chat modeli)
   │              │                            │
   └─ Foundry Local ─┘   rag.db (ingest.py)    └─ Foundry Local
                  │
                  ▼
          Kaynağa dayalı cevap
```

## Gereksinimler

- **Python 3.11+**
- **macOS / Windows / Linux**, en az **8 GB RAM** (önerilen 16 GB)
- **~1 GB boş disk** (küçük modeller için; daha büyük modeller daha fazla yer ister)

> **Not:** Ayrı bir Foundry Local uygulaması kurmanız gerekmez. `foundry-local-sdk`
> paketi, çalışma zamanını (`foundry-local-core`) birlikte getirir ve modelleri ilk
> kullanımda otomatik indirir.

## Kurulum

```bash
# 1) Depoyu alın
git clone https://github.com/merenekiz/foundry-local.git
cd foundry-local

# 2) Sanal ortam oluşturun ve etkinleştirin
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3) Bağımlılıkları kurun
pip install -r requirements.txt
```

> Windows kullanıyorsanız, daha geniş donanım hızlandırması için `requirements.txt`
> içindeki `foundry-local-sdk` yerine `foundry-local-sdk-winml` paketini tercih edebilirsiniz.

## Çalıştırma

```bash
# 1) Bilgi tabanını oluşturun (data/ klasörünü gömüp SQLite'a yazar)
python ingest.py

# 2) Soru-cevap (komut satırı)
python main.py
```

İlk çalıştırmada embedding ve chat modelleri indirilir (birkaç dakika sürebilir);
sonraki çalıştırmalarda önbellekten yüklenir.

`python main.py` çalışırken:

```
Soru: Foundry Local SDK hangi dilleri destekler?
Cevap: ... [foundry-local.md] kaynağına dayalı yanıt ...

Soru: quit          # çıkmak için
```

**Opsiyonel web arayüzü:**

```bash
pip install streamlit
streamlit run app.py
```

## Kendi dokümanlarınızı eklemek

`data/` klasörüne `.txt` veya `.md` dosyalarınızı koyun, ardından yeniden çalıştırın:

```bash
python ingest.py
```

Yükleme **idempotenttir**: tablo her seferinde sıfırlanıp yeniden doldurulur, böylece
silinen dokümanlar veritabanında kalmaz.

## Yapılandırma

Tüm ayarlar [`config.py`](config.py) içindedir:

| Ayar | Varsayılan | Açıklama |
|---|---|---|
| `EMBEDDING_MODEL_ALIAS` | `qwen3-embedding-0.6b` | Metni vektöre çeviren model |
| `CHAT_MODEL_ALIAS` | `qwen2.5-0.5b` | Cevabı üreten dil modeli |
| `DB_PATH` | `rag.db` | SQLite veritabanı dosyası |
| `DATA_DIR` | `data` | Bilgi tabanı klasörü |
| `TOP_K` | `3` | Soru başına getirilecek chunk sayısı |

**Cevap kalitesini artırmak** için `CHAT_MODEL_ALIAS`'ı daha büyük bir modelle değiştirin
(ör. `qwen2.5-1.5b` veya `qwen2.5-7b`). Daha büyük model = daha iyi cevap, daha yavaş yanıt
ve daha fazla disk/RAM. Katalogdaki modelleri görmek için:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
Configuration(app_name="foundry_local_rag")
FoundryLocalManager.initialize(Configuration(app_name="foundry_local_rag"))
print([m.alias for m in FoundryLocalManager.instance.catalog.list_models()])
```

## Proje yapısı

| Dosya | Görev |
|---|---|
| `config.py` | Model takma adları, DB yolu, `TOP_K` |
| `foundry.py` | Foundry Local SDK sarmalayıcı (manager + model indir/yükle) |
| `db.py` | SQLite veri katmanı (şema, ekleme, okuma) |
| `ingest.py` | Dokümanları parçalara böl → göm → SQLite'a kaydet |
| `similarity.py` | Kosinüs benzerliği |
| `retrieve.py` | Sorguya en yakın chunk'ları getir |
| `rag.py` | RAG çekirdeği: soru → bağlam → cevap |
| `main.py` | Komut satırı arayüzü |
| `app.py` | Streamlit web arayüzü (opsiyonel) |
| `data/` | Örnek bilgi tabanı dokümanları |
| `hello_model.py`, `embed_demo.py`, `sqlite_demo.py` | Tek tek bileşenleri doğrulayan öğrenme/sağlama scriptleri |

## Nasıl çalışır?

1. **Yükleme (`ingest.py`):** `data/` içindeki her doküman paragraflara bölünür; her
   paragraf embedding modeliyle bir sayı vektörüne çevrilir ve `(kaynak, metin, vektör)`
   olarak SQLite'a yazılır.
2. **Getirme (`retrieve.py`):** Kullanıcının sorusu da bir vektöre çevrilir; veritabanındaki
   tüm vektörlerle kosinüs benzerliği hesaplanır ve en yakın `TOP_K` parça seçilir.
3. **Üretme (`rag.py`):** Seçilen parçalar bir sistem mesajına bağlam olarak yerleştirilir;
   chat modeli yalnızca bu bağlama dayanarak cevabı üretir ve kaynağı belirtir.

## Sorun giderme

| Belirti | Çözüm |
|---|---|
| `IndexError: list index out of range` (streaming) | Güncel sürümde giderildi; akışın boş `choices` parçaları atlanır. |
| Model takma adı bulunamadı | Katalogdaki adları listeleyin (yukarıdaki kod) ve `config.py`'yi güncelleyin. |
| Cevaplar dağınık / tutarsız | Çok küçük model kullanılıyordur; `CHAT_MODEL_ALIAS`'ı büyütün. |
| İlk çalıştırma çok yavaş | Model indiriliyordur; tek seferliktir, sonra önbellekten yüklenir. |
| Boş/alakasız getirme | `TOP_K`'yı artırın ya da dokümanları daha küçük paragraflara bölün. |

## Sınırlamalar

- Getirme, tüm vektörleri belleğe alıp tek tek karşılaştırır (brute-force). Küçük bilgi
  tabanları için yeterlidir; binlerce doküman için `sqlite-vec` gibi bir vektör uzantısı
  veya ayrı bir vektör veritabanı gerekir.
- Chunk'lama paragraf bazlıdır; çok uzun paragraflar tek parça olarak gömülür.
- Cevap kalitesi seçilen modele bağlıdır.

## Kaynaklar

- [Tutorial: Build a RAG application — Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [foundry-local-sdk (PyPI)](https://pypi.org/project/foundry-local-sdk/)
- [microsoft/Foundry-Local (GitHub)](https://github.com/microsoft/Foundry-Local)
