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


def retrieve_context(query: str, k: int = 3) -> str:
    if not _vectorstore_ready():
        return ""
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    db = Chroma(persist_directory=config.VECTORSTORE_DIR, embedding_function=embeddings)
    results = db.similarity_search(query, k=k)
    return "\n\n".join(r.page_content for r in results)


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