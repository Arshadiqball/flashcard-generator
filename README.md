# AI Flashcard Generator

Turn study notes into flashcards. Each card is a Q line and the A line under it.

People look this up as `ai flashcard generator github` when they want source code they can run, read, and change.

## Features

- Q and A lines must alternate.
- Blank cards are rejected.
- The deck keeps note order.
- A dangling question is rejected.

## Quick start

```bash
python flashcard_generator.py
python test_flashcard_generator.py
```

## Example

```python
from flashcard_generator import cards
print(cards(["Q: What is RAG?", "A: Retrieval before answering."])[0]["answer"])
```

## How it fits together

cards() returns the deck. Export it to Anki or study it in the terminal.

## Limits

The questions come from your notes. The generator does not invent facts.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
