# Soru-Cevap için Prompt Mühendisliği

İlgili dokümanları getirmek tek başına yeterli değildir; bilgiyi modele nasıl sunduğunuz
da önemlidir. Bunun için sistem (system) ve kullanıcı (user) mesajları kullanılır.

Sistem mesajı modele rolünü ve kurallarını anlatır. İyi bir RAG sistem mesajı, modele
yalnızca verilen bağlamı kullanmasını ve bağlamda bilgi yoksa "bilmiyorum" demesini söyler.

Kullanıcı mesajı ise kullanıcının asıl sorusunu içerir. Model, sistem mesajındaki bağlam ve
kullanıcının sorusunu birlikte değerlendirerek cevabı üretir.

Sorumlu çıktı için modele, bağlamda yeterli bilgi yoksa cevap uydurmaması gerektiği açıkça
söylenmelidir. Ayrıca cevapta kaynağın belirtilmesi istenebilir.
