import sys
import re
from pathlib import Path
import streamlit as st

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PDF_FOLDER = PROJECT_ROOT / "data" / "pdfs"

sys.path.append(str(PROJECT_ROOT / "backend" / "rag"))
sys.path.append(str(PROJECT_ROOT / "backend" / "services"))

from ask_bis import ask_bis_saathi


# Page configuration
st.set_page_config(
    page_title="BIS SAATHI",
    page_icon="🇮🇳",
    layout="wide"
)


# Professional CSS
st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

header {
    background-color: transparent;
}

.main-title {
    text-align: center;
    color: #123c69;
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}

.info-box {
    background-color: #e8f1fc;
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    color: #123c69;
    margin-bottom: 20px;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">🇮🇳 BIS SAATHI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Intelligent Assistant for Indian Standards</div>',
    unsafe_allow_html=True
)

st.divider()


# Introduction
st.markdown("""
<div class="info-box">
    <h3>Welcome to BIS SAATHI 👋</h3>
    Ask questions about BIS, Indian Standards,
    product certification and consumer services.
</div>
""", unsafe_allow_html=True)


# Parse answer, similarity score and sources
def separate_details(answer):

    score = None
    sources = []

    if "### Sources:" in answer:

        parts = answer.split("### Sources:", 1)

        answer = parts[0].strip()

        for line in parts[1].strip().splitlines():

            line = line.strip()

            if line.startswith("- "):
                sources.append(line[2:].strip())

    score_match = re.search(
        r"### Retrieval Similarity Score:\s*([\d.]+)",
        answer
    )

    if score_match:

        score = float(score_match.group(1))

        answer = re.sub(
            r"\n*### Retrieval Similarity Score:\s*[\d.]+\s*",
            "",
            answer,
            count=1
        )

    return answer.strip(), score, sources


# Display answer
def display_answer(answer):

    main_answer, score, sources = separate_details(answer)

    st.markdown(main_answer)

    if score is not None:

        st.divider()

        st.subheader("📊 Retrieval Relevance")

        st.metric(
            "Best Similarity Score",
            f"{score:.4f}"
        )

        st.caption(
            "This score measures similarity between your question "
            "and retrieved BIS documents. It is not answer accuracy."
        )

    if sources:

        with st.expander("📚 View Sources and Page Numbers"):

            for index, source in enumerate(sources):

                st.write("📄", source)

                pdf_name = source.split(" - Page ")[0]

                pdf_path = PDF_FOLDER / pdf_name

                if pdf_path.exists():

                    with open(pdf_path, "rb") as pdf_file:

                        st.download_button(
                            label=f"⬇️ Download {pdf_name}",
                            data=pdf_file.read(),
                            file_name=pdf_name,
                            mime="application/pdf",
                            key=f"download_{index}_{pdf_name}"
                        )


# Chat history
if "messages" not in st.session_state:

    st.session_state.messages = []


# Previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":

            display_answer(message["content"])

        else:

            st.markdown(message["content"])


# User question
question = st.chat_input("Ask your BIS question here...")


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("BIS SAATHI is thinking..."):

            try:

                answer = ask_bis_saathi(question)

                display_answer(answer)

            except Exception as error:

                answer = "Sorry! Something went wrong. Please try again."

                st.error(answer)

                print("Error:", error)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# Sidebar
with st.sidebar:

    st.title("🇮🇳 BIS SAATHI")

    st.caption("Indian Standards AI Assistant")

    st.divider()

    st.subheader("About BIS SAATHI")

    st.write(
        "An AI-powered assistant that helps users "
        "understand BIS information and services."
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.subheader("Technology")

    st.write("🐍 Python")
    st.write("💬 Streamlit")
    st.write("🔍 Retrieval Augmented Generation")
    st.write("🤖 Groq AI")

    st.divider()

    st.caption("Bureau of Indian Standards Assistant")
