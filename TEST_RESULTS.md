# Test Sonuçları

Bu dosya, asistanın fonksiyonel testlerini ve gözlemlerini kaydeder. Foundry Local
kurulup `python ingest.py` çalıştırıldıktan sonra `python main.py` ile aşağıdaki sorular
sorularak "Gerçek" ve "Geçti/Kaldı" sütunları doldurulur.

## Fonksiyonel testler

| # | Soru | Tür | Beklenen | Gerçek | Sonuç |
|---|------|-----|----------|--------|-------|
| 1 | Foundry Local SDK hangi dilleri destekler? | Cevaplanabilir | Python, C#, JavaScript, Rust | _(doldurulacak)_ | ⏳ |
| 2 | RAG hangi üç adımdan oluşur? | Cevaplanabilir | Getir, ekle (augment), üret | _(doldurulacak)_ | ⏳ |
| 3 | Kosinüs benzerliği neyi ölçer? | Cevaplanabilir | İki vektörün yön benzerliği | _(doldurulacak)_ | ⏳ |
| 4 | Bu projede hangi chat modeli kullanılır? | Cevaplanabilir | qwen2.5-0.5b | _(doldurulacak)_ | ⏳ |
| 5 | İstanbul'un nüfusu kaçtır? | Cevaplanamaz | "Bu konuda elimde bilgi yok." | _(doldurulacak)_ | ⏳ |
| 6 | (boş giriş) | Edge case | Döngüden çıkar | _(doldurulacak)_ | ⏳ |

## Otomatik doğrulanan birim

- Getirme hattı (`db.py` + `retrieve.py` + `similarity.py`) sahte embedding'lerle test
  edildi: sorgu vektörüne en yakın chunk doğru şekilde ilk sırada döndü. **PASS**

## Performans gözlemleri

- Yanıt süresi (soru başına): _(ölçülecek — hedef ~1–3 sn küçük modelle)_
- Yavaşsa: `config.py` içinde `TOP_K` azalt, daha küçük model dene, embedding'ler
  zaten ingestion'da önbelleğe alındığı için sorgu anında yeniden üretilmez.

## Notlar

- Modeller ilk çalıştırmada indirilir; sonraki çalıştırmalarda önbellekten yüklenir.
