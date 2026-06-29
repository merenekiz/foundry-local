# Chat Tamamlama (Chat Completions)

Chat tamamlama, bir komut ve bağlamdan doğal dilde yanıt üretir. Mesajlar rol bazlı bir
listedir; her mesajın "system", "user" veya "assistant" rolü vardır.

Foundry Local SDK'da chat istemcisi `model.get_chat_client()` ile elde edilir. Yanıt iki
şekilde alınabilir: tek seferde tüm yanıtı döndüren `complete_chat` veya yanıtı token token
akıtan `complete_streaming_chat`.

Akışlı (streaming) yanıt, her token üretildikçe ekrana yazıldığı için kullanıcıya daha
etkileşimli bir deneyim sunar.

Bu projede chat modeli olarak qwen2.5-1.5b kullanılır. Bu boyut, yanıt hızı ile cevap
kalitesi arasında iyi bir denge sunar; daha büyük modeller daha kaliteli ama daha yavaş
yanıt verir.
