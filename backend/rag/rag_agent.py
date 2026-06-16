from langchain_groq import ChatGroq
from dotenv import load_dotenv

from rag.retriever import retriever

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def ask_rag(question):

    search_query = f"""
    Question: {question}

    Search for:
    - indicators
    - triggers
    - risk signals
    - fraud detection rules
    - account takeover controls
    """

    docs = retriever.invoke(search_query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are an Enterprise Knowledge Assistant.

Rules:
1. Answer using ONLY the provided context.
2. Provide detailed professional explanations.
3. Use bullet points.
4. Do not invent information.
5. If information is missing, say:
'I could not find this information in the enterprise knowledge base.'

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content