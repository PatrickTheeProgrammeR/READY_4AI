import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import os
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

api_key = os.getenv("OPENAI_API_KEY")

class Question(BaseModel):
    question: str
    a: str
    b: str
    c: str
    d: str
    correct_answer: str = Field(..., pattern="^[abcd]$")


model = init_chat_model("gpt-4o-mini", model_provider="openai")
model_struct = model.with_structured_output(Question, method="json_schema")

wrong_answer = []

def generate_question(topic):
    prompt = f"Stwórz jedno pytanie quizowe na temat '{topic}' w formacie JSON z odpowiedziami a/b/c/d."
    return model_struct.invoke(prompt)

topic = input("Podaj temat quizu: ")

score = 0
for i in range(5):
    question = generate_question(topic)

    print(f"\nPytanie {i+1}: {question.question}")
    print(f"a) {question.a}")
    print(f"b) {question.b}")
    print(f"c) {question.c}")
    print(f"d) {question.d}")

    answer = input("Twoja odpowiedź: ").strip().lower()

    if answer == question.correct_answer.lower():
        score += 1
        print("Dobrze!")
    else:
        print("Źle!")
        wrong_answer.append(question)

print(f"Twój wynik to: {score} / 5")