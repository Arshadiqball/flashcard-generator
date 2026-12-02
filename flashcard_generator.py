"""Build flashcards from Q and A lines."""
from __future__ import annotations

def cards(lines: list[str]) -> list[dict]:
    rows = [line.strip() for line in lines if line.strip()]
    if not rows or len(rows) % 2:
        raise ValueError("pairs of Q and A required")
    deck = []
    for question, answer in zip(rows[0::2], rows[1::2]):
        if not question.startswith("Q:") or not answer.startswith("A:"):
            raise ValueError("lines must alternate Q and A")
        deck.append({"question": question[2:].strip(), "answer": answer[2:].strip()})
        if not deck[-1]["question"] or not deck[-1]["answer"]:
            raise ValueError("empty card")
    return deck

def main() -> None:
    print(cards(["Q: What is RAG?", "A: Retrieval before answering."]))

if __name__ == "__main__":
    main()
