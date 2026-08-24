"""
RAG layer: retrieves relevant chunks from a local medical-knowledge
vectorstore and asks Groq (fast Llama inference) to explain a prediction
grounded only in that retrieved context (reduces hallucination risk).
"""
import os
from core import config

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def build_vectorstore():
    """Run once (or whenever data/medical_knowledge/ changes) to (re)index docs."""
    import glob
    try:
        from langchain_core.documents import Document
    except ImportError:
        from langchain.docstore.document import Document
    try:
        from langchain.text_splitter import RecursiveCharacterTextSplitter
    except ImportError:
        from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings

    # Read .txt files directly (avoids DirectoryLoader's dependency on the
    # optional 'unstructured' package for file-type auto-detection).
    txt_paths = glob.glob(os.path.join(config.KNOWLEDGE_DIR, "**", "*.txt"), recursive=True)
    docs = []
    for path in txt_paths:
        with open(path, "r", encoding="utf-8") as f:
            docs.append(Document(page_content=f.read(), metadata={"source": path}))

    splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    db = Chroma.from_documents(chunks, embeddings, persist_directory=config.VECTORSTORE_DIR)
    db.persist()
    print(f"Indexed {len(chunks)} chunks from {len(txt_paths)} files into {config.VECTORSTORE_DIR}")
    return len(chunks)


def _vectorstore_ready() -> bool:
    return os.path.exists(config.VECTORSTORE_DIR) and len(os.listdir(config.VECTORSTORE_DIR)) > 0


def _load_db():
    """Open the persisted Chroma DB. Cached per-process (via
    st.cache_resource when available) so this only actually runs once,
    not on every single retrieve_context() call."""
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    return Chroma(persist_directory=config.VECTORSTORE_DIR, embedding_function=embeddings)


def _get_db_self_healing():
    """Returns a working Chroma DB, auto-building it if missing and
    auto-REBUILDING it from scratch if the persisted files are corrupt
    or were created by an incompatible ChromaDB version (a real risk
    when a vectorstore/ built locally gets committed to git and then
    deployed onto a server with a different resolved chromadb version —
    ChromaDB's on-disk schema is not always cross-version compatible)."""
    import shutil

    if not _vectorstore_ready():
        build_vectorstore()
        return _load_db()

    try:
        db = _load_db()
        # Touch it immediately so a version-mismatch error surfaces here,
        # not later inside similarity_search().
        db.get()
        return db
    except Exception as e:
        print(f"Vectorstore appears corrupt/incompatible ({e}); rebuilding from scratch...")
        if os.path.exists(config.VECTORSTORE_DIR):
            shutil.rmtree(config.VECTORSTORE_DIR)
        build_vectorstore()
        return _load_db()


try:
    import streamlit as st
    _get_db_cached = st.cache_resource(show_spinner=False)(_get_db_self_healing)
except Exception:
    # Not running inside Streamlit (e.g. a plain CLI script) — fall back
    # to an uncached call.
    _get_db_cached = _get_db_self_healing


def retrieve_context(query: str, k: int = 3) -> str:
    try:
        db = _get_db_cached()
        results = db.similarity_search(query, k=k)
        return "\n\n".join(r.page_content for r in results)
    except Exception as e:
        print(f"RAG retrieval failed: {e}")
        return ""


def generate_explanation(condition: str, confidence: float, context: str) -> str:
    """Grounded explanation via Groq (fast Llama inference). Falls back to
    a static template if no API key is configured or no context was
    retrieved, so the app still returns something useful in demo mode."""
    if not context:
        return (
            f"No indexed reference material was found for '{condition}'. "
            "Add relevant .txt files to data/medical_knowledge/ and run "
            "core.rag.build_vectorstore() to enable grounded explanations."
        )

    if not config.RAG_ENABLED:
        return (
            f"[Demo mode — no GROQ_API_KEY set]\n\n"
            f"Retrieved reference context for '{condition}':\n{context}"
        )

    from groq import Groq

    client = Groq(api_key=config.GROQ_API_KEY)
    prompt = f"""A screening AI detected: {condition} (confidence: {confidence:.0%})

Reference medical information:
{context}

Based ONLY on the reference material above, explain this condition in
plain, reassuring language for a patient in 3-4 sentences. Include a clear
recommendation on whether/when to see a doctor. Do not add information
not present in the reference material."""

    response = client.chat.completions.create(
        model=config.GROQ_MODEL,
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content