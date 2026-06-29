# Foundry Local Nedir?

Foundry Local, büyük dil modellerini bulut bağlantısı olmadan doğrudan kullanıcının
cihazında çalıştıran uçtan uca bir yerel yapay zeka çözümüdür. Hafif bir çalışma
zamanı (runtime) ve bir SDK sunar.

Foundry Local model indirme ve yönetimini otomatik yapar. Modelleri CPU, GPU veya NPU
hızlandırması ile çalıştırır, böylece uygulamalar hiçbir ağ çağrısı yapmadan yerel ve
çevrimdışı yapay zeka sunabilir.

Foundry Local, model çıkarımı için ONNX Runtime kullanır. Bu sayede modeller hem CPU
hem de GPU üzerinde verimli biçimde çalışır.

Model kataloğu, indirilip yerel olarak çalıştırılabilen önceden optimize edilmiş
modeller sağlar. Geliştirici katalogdan bir model takma adı (alias) seçer, indirir ve
belleğe yükler.

Foundry Local SDK Python, C#, JavaScript ve Rust dillerini destekler.
