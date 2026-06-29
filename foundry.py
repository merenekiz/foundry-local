"""Foundry Local SDK için ince bir sarmalayıcı katman.

Manager başlatma ve model indirme/yükleme adımları ingest ve sorgu akışlarında
tekrarlandığı için burada toplanmıştır.
"""

from foundry_local_sdk import Configuration, FoundryLocalManager

from config import APP_NAME


def get_manager():
    """SDK'yı (henüz başlatılmadıysa) başlatır ve manager örneğini döndürür."""
    config = Configuration(app_name=APP_NAME)
    FoundryLocalManager.initialize(config)
    return FoundryLocalManager.instance


def load_model(manager, alias, label):
    """Verilen takma ada sahip modeli indirir ve belleğe yükler.

    İndirme ilerlemesi yüzde olarak yazdırılır. Döndürülen model nesnesi,
    iş bittiğinde `unload()` ile boşaltılmalıdır.
    """
    model = manager.catalog.get_model(alias)
    model.download(
        lambda p: print(f"\r{label} indiriliyor: {p:.1f}%", end="", flush=True)
    )
    print()
    model.load()
    return model
