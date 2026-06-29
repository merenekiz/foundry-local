# SQLite ile Yerel Veri Saklama

SQLite, sunucusuz ve kendi kendine yeten bir SQL veritabanıdır. Tüm veri tek bir dosyada
tutulur ve ayrı bir sunucu kurulumu gerektirmez.

SQLite dünyanın en yaygın kullanılan veritabanı motorudur. Avantajları arasında sunucu
gerektirmemesi, çapraz platform desteği ve kolay entegrasyon sayılabilir.

Bu projede SQLite, doküman parçalarını (chunk) ve bunların embedding vektörlerini saklamak
için kullanılır. Her satır bir kaynak dosya adı, metin içeriği ve JSON olarak serileştirilmiş
embedding vektörü tutar.

Python'un yerleşik sqlite3 modülü ek bir kurulum gerektirmeden SQLite veritabanlarıyla
çalışmayı sağlar.
