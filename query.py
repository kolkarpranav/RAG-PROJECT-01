from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

DB_PATH = "embeddings/"

def load_vector_db():
    embedding = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding
    )

    return db


def get_answer(query):
    db = load_vector_db()

    retriever = db.as_retriever(search_kwargs={"k": 3})

    docs = retriever.invoke(query)

    if not docs:
        return "I don't know", [], 0

    context = "\n\n".join([doc.page_content for doc in docs])

    llm = init_chat_model("groq:llama-3.1-8b-instant")

    prompt = f"""
You are an enterprise AI assistant.

Answer ONLY from the given context.
If answer is not found, say "I don't know".

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)

    # Confidence (simple but effective)
    confidence = len(docs) / 3  

    return response.content, docs, confidence


if __name__ == "__main__":
    while True:
        query = input("\nAsk: ")

        if query.lower() == "exit":
            break

        answer, docs, confidence = get_answer(query)

        print("\n🧠 Answer:\n", answer)

        print("\n📄 Sources:")
        for doc in docs:
            print(f"- {doc.metadata.get('source')} (Page {doc.metadata.get('page')})")

        print(f"\n📊 Confidence: {round(confidence * 100, 2)}%")

        if confidence < 0.4:
            print("⚠️ Low confidence answer")