"""Faz 1 — "Hello Model" testi.

Foundry Local SDK'nın çalıştığını, modelin indirilip yüklenebildiğini ve
chat istemcisinin yanıt döndürdüğünü kanıtlar. Asıl uygulamadan bağımsız,
tek seferlik bir doğrulama scriptidir.
"""

from foundry_local_sdk import Configuration, FoundryLocalManager

CHAT_MODEL_ALIAS = "qwen2.5-0.5b"


def main():
    # SDK'yı başlat; manager tüm model işlemlerinin giriş noktasıdır.
    config = Configuration(app_name="foundry_local_rag")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    # Chat modelini indir (ilk seferde uzun sürebilir) ve belleğe yükle.
    chat_model = manager.catalog.get_model(CHAT_MODEL_ALIAS)
    chat_model.download(
        lambda p: print(f"\rChat modeli indiriliyor: {p:.1f}%", end="", flush=True)
    )
    print()
    chat_model.load()

    chat_client = chat_model.get_chat_client()
    messages = [{"role": "user", "content": "Merhaba, kısaca kendini tanıt."}]

    # Yanıtı token token akıtarak yazdır; etkileşimli his verir.
    print("Cevap: ", end="", flush=True)
    for chunk in chat_client.complete_streaming_chat(messages):
        # Akışın son/özet parçalarında choices boş gelebilir; atla.
        if not chunk.choices:
            continue
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
    print("\n")

    chat_model.unload()
    print("Bitti.")


if __name__ == "__main__":
    main()
