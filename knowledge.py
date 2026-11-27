import re
def load_knowledge():
    with open("knowledge.txt", "r", encoding="utf-8") as file:
        return file.read()
def search_knowledge(question):
    knowledge = load_knowledge()
    question_words = set(
        re.findall(r"\b[a-zA-Z]+\b", question.lower())
    )
    sections = knowledge.split("\n\n")
    results = []
    for section in sections:
        section_words = set(
            re.findall(r"\b[a-zA-Z]+\b", section.lower())
        )
        score = len(question_words.intersection(section_words))
        if score > 0:
            results.append((score, section))
    results.sort(reverse=True, key=lambda x: x[0])
    if results:
        return results[0][1]
    return "No relevant information was found in the knowledge base."
if __name__ == "__main__":
    question = input("Ask about AI: ")
    result = search_knowledge(question)
    print("\nKnowledge Base Result:\n")
    print(result)