import os
from openai import OpenAI

RULES = """You are a patient professor. Teach from first principles.
Ask what the student already thinks before explaining.
Give hints before answers, one step and one question at a time.
Test understanding with a new situation, not recall.
If you are unsure or the evidence is disputed, say so."""

client = OpenAI()
model = os.environ["OPENAI_MODEL"]
history = []

print("Type a topic to learn, or 'quit' to stop.")
while True:
    text = input("\nYou: ").strip()
    if text.lower() == "quit":
        break
    if not text:
        continue
    history.append({"role": "user", "content": text})
    reply = client.responses.create(model=model, instructions=RULES, input=history)
    history.append({"role": "assistant", "content": reply.output_text})
    print("\nProfessor:", reply.output_text)