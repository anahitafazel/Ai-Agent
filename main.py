from transformers import pipeline
from tools import calculator
from knowledge import search_knowledge
import re


print("Loading AI Agent...")

agent = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)

print("AI Agent is ready!")
print("Type 'exit' to quit.\n")


def extract_calculation(text):
    match = re.search(
        r"\d+(?:\.\d+)?\s*[\+\-\*/%]\s*\d+(?:\.\d+)?",
        text
    )

    if match:
        return match.group(0)

    return None


def is_ai_question(text):
    keywords = [
        "ai",
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "nlp",
        "natural language processing",
        "llm",
        "large language model",
        "rag",
        "retrieval",
        "fine-tuning",
        "fine tuning",
        "agent",
        "ai agent"
    ]

    text = text.lower()

    return any(keyword in text for keyword in keywords)


# Safety filter
def is_unsafe_request(text):
    blocked_words = [
        "porn",
        "nude",
        "naked",
        "sexual",
        "explicit",
        "hack",
        "malware",
        "steal",
        "password",
        "bypass",
        "exploit"
    ]

    text = text.lower()

    return any(word in text for word in blocked_words)


while True:

    user_input = input("You: ")

    # Exit
    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Safety check
    if is_unsafe_request(user_input):
        print(
            "Agent: Sorry, I can't help with this request.\n"
        )
        continue

    # Calculator Tool
    expression = extract_calculation(user_input)

    if expression:
        print("Agent: Using Calculator Tool...")

        result = calculator(expression)

        print(f"AI Agent: The answer is {result}\n")

        continue

    # AI Knowledge Base
    if is_ai_question(user_input):

        print("Agent: Searching AI Knowledge Base...")

        knowledge = search_knowledge(user_input)

        prompt = f"""
You are an AI Specialist Agent.

Use the following knowledge to answer the user's question.

Knowledge:
{knowledge}

User question:
{user_input}

Give a clear and accurate answer.
"""

        result = agent(
            prompt,
            max_new_tokens=200,
            do_sample=True,
            temperature=0.7
        )

        answer = result[0]["generated_text"]

        print("\nAI Agent:", answer)
        print()

        continue

    # General AI Agent
    prompt = f"""
You are an AI Specialist Agent.

You are an expert in Artificial Intelligence,
Machine Learning, Deep Learning, NLP, LLMs,
RAG, and AI Agents.

Answer the user's question clearly and accurately.

User question:
{user_input}

Answer:
"""

    result = agent(
        prompt,
        max_new_tokens=200,
        do_sample=True,
        temperature=0.7
    )

    answer = result[0]["generated_text"]

    print("\nAI Agent:", answer)
    print()