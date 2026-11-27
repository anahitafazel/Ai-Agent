from transformers import pipeline
print("Loading AI model...")
agent = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)
print("AI Agent is ready!")