from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = Chroma(
    persist_directory="vectorstore",
    embedding_function=embeddings
)

retriever = vector_db.as_retriever(search_type="mmr",
    search_kwargs={"k": 15,}
)