# Chat Tamamlama (Chat Completions)

Chat tamamlama, bir komut ve bağlamdan doğal dilde yanıt üretir. Mesajlar rol bazlı bir
listedir; her mesajın "system", "user" veya "assistant" rolü vardır.

Foundry Local SDK'da chat istemcisi `model.get_chat_client()` ile elde edilir. Yanıt iki
şekilde alınabilir: tek seferde tüm yanıtı döndüren `complete_chat` veya yanıtı token token
akıtan `complete_streaming_chat`.

Akışlı (streaming) yanıt, her token üretildikçe ekrana yazıldığı için kullanıcıya daha
etkileşimli bir deneyim sunar.

Bu projede chat modeli olarak qwen2.5-0.5b kullanılır. Küçük modeller daha hızlı yanıt
verdiğinden, hızlı geri bildirim için tercih edilir.
