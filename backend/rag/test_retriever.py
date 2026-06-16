from rag.retriever import retriever

docs = retriever.invoke(
    "What are the indicators of account takeover?"
)

for i, doc in enumerate(docs):
    print(f"\n--- Result {i+1} ---")
    print(doc.page_content)