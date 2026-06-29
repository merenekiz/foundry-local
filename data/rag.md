# Retrieval-Augmented Generation (RAG)

RAG, bir yapay zeka tasarım desenidir. Üç adımdan oluşur: bir doküman kümesinden ilgili
bilgiyi getirmek (retrieve), bu bilgiyi modelin girdisine bağlam olarak eklemek (augment)
ve modelle cevabı üretmek (generate).

RAG, modelin cevaplarını kendi verinize dayandırır. Bu sayede modelin uydurma (halüsinasyon)
yapma olasılığı azalır ve kaynak gösterimi mümkün olur.

RAG, anlamsal arama (embedding tabanlı) ile bir dil modelini birleştirir. Önce sorguya en
yakın doküman parçaları bulunur, ardından bu parçalar modele verilir.

RAG kullanmanın temel faydası, modelin eğitildiği genel bilgiyle sınırlı kalmamasıdır.
Modelin görmediği, özel ya da güncel belgelerden de doğru cevaplar üretilebilir.
