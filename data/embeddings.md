# Embedding'ler ve Vektör Arama

Embedding, bir metnin anlamını yakalayan sayısal vektör temsilidir. Embedding modelleri
metni, benzerlik aramasında kullanılabilen sayı dizilerine dönüştürür.

Anlamca benzer metinler, vektör uzayında birbirine yakın embedding'ler üretir. Bu özellik
anlamsal aramanın temelini oluşturur.

İki vektörün ne kadar benzer olduğunu ölçmek için kosinüs benzerliği kullanılır. Kosinüs
benzerliği iki vektörün yönünü karşılaştırır ve büyüklükten etkilenmez. Değer 1.0'a
yaklaştıkça benzerlik artar.

Vektör benzerlik araması, bir sorguya anlamca yakın olan dokümanları bulur. Küçük veri
setlerinde tüm vektörleri belleğe alıp tek tek karşılaştırmak yeterlidir; büyük veri
setlerinde ise özel bir vektör veritabanı tercih edilir.

Bu projede embedding modeli olarak qwen3-embedding-0.6b kullanılır.
