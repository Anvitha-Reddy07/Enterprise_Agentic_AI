from rag_agent import ask_rag

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    answer = ask_rag(question)

    print("\nAnswer:")
    print(answer)