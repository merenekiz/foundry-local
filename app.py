"""Streamlit web arayüzü (Option B — opsiyonel).

Çalıştırmak için:
    pip install streamlit
    streamlit run app.py

Modeller, oturum boyunca yeniden yüklenmemesi için önbelleğe alınır.
"""

import streamlit as st

from rag import RagAssistant


@st.cache_resource
def get_assistant():
    """Asistanı (ve dolayısıyla modelleri) bir kez yükleyip önbelleğe alır."""
    return RagAssistant()


def main():
    st.set_page_config(page_title="Yerel RAG Asistanı", page_icon="📚")
    st.title("📚 Yerel RAG Asistanı")
    st.caption("Foundry Local ile cihaz üzerinde, çevrimdışı doküman Soru-Cevap")

    with st.spinner("Modeller yükleniyor..."):
        assistant = get_assistant()

    question = st.text_input("Sorunuz", placeholder="Örn: RAG nedir?")

    if st.button("Sor") and question.strip():
        with st.spinner("Cevap üretiliyor..."):
            context, results = assistant.retrieve_context(question)
            answer = assistant.answer_query(question, stream=False)

        st.subheader("Cevap")
        st.write(answer)

        with st.expander("Kullanılan kaynaklar"):
            for score, source, content in results:
                st.markdown(f"**[{source}]** _(benzerlik: {score:.3f})_")
                st.write(content)


if __name__ == "__main__":
    main()
