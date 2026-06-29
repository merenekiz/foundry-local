"""Komut satırı arayüzü (Option A).

Asistanı başlatır ve kullanıcıdan gelen soruları bir döngüde yanıtlar.
Çıkmak için boş giriş ya da "quit" yazılır.
"""

from rag import RagAssistant


def main():
    assistant = RagAssistant()
    print('\nHazır. Soru sorun (çıkmak için "quit").\n')
    try:
        while True:
            question = input("Soru: ").strip()
            if not question or question.lower() == "quit":
                break
            print("Cevap: ", end="", flush=True)
            assistant.answer_query(question)
            print()
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        assistant.close()
        print("Modeller boşaltıldı. Hoşça kalın.")


if __name__ == "__main__":
    main()
