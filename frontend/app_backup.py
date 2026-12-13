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
    layout="centered"
)


# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.title {
    text-align: center;
    color: #164b8c;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}

</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="title">🇮🇳 BIS SAATHI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Intelligent Assistant for Indian Standards</div>',
    unsafe_allow_html=True
)

st.divider()

st.write("Hello! 👋 Welcome to BIS SAATHI.")

st.write(
    "Ask me anything about BIS, Indian Standards and BIS services."
)


# Separate answer, score and sources
def separate_details(answer):

    score = None
    sources = []

    score_match = re.search(
        r"### Retrieval Similarity Score:\s*([\d.]+)",
        answer
    )

    if score_match:
        score = float(score_match.group(1))

        answer = re.sub(
            r"\n*### Retrieval Similarity Score:.*",
            "",
            answer,
            count=1,
            flags=re.DOTALL
        )

    if "### Sources:" in answer:

        parts = answer.split("### Sources:", 1)

        answer = parts[0].strip()

        source_lines = parts[1].strip().splitlines()

        for line in source_lines:

            line = line.strip()

            if line.startswith("- "):
                sources.append(line[2:].strip())

    return answer.strip(), score, sources


# Display answer details
def display_answer(answer):

    main_answer, score, sources = separate_details(answer)

    st.markdown(main_answer)

    if score is not None:

        st.divider()

        st.subheader("📊 Retrieval Relevance")

        st.metric(
            label="Best Similarity Score",
            value=f"{score:.4f}"
        )

        st.caption(
            "This score measures similarity between your question "
            "and the retrieved document. It is not answer accuracy."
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


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":

            display_answer(message["content"])

        else:

            st.markdown(message["content"])


# User input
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

            answer = ask_bis_saathi(question)

            display_answer(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# Sidebar
with st.sidebar:

    st.title("🇮🇳 BIS SAATHI")

    st.write("Your intelligent BIS assistant.")

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.subheader("Powered by")

    st.write("🐍 Python")
    st.write("💬 Streamlit")
    st.write("🔍 RAG")
    st.write("🤖 Groq LLM")

    st.divider()

    st.caption("Bureau of Indian Standards Assistant")