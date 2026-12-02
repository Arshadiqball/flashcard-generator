import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import flashcard_generator as m
class T(unittest.TestCase):
    def test_pair(self):
        deck = m.cards(["Q: What is RAG?", "A: Retrieval before answering."])
        self.assertEqual(deck[0]["answer"], "Retrieval before answering.")
    def test_order(self):
        with self.assertRaises(ValueError):
            m.cards(["A: no", "Q: backwards"])
    def test_odd(self):
        with self.assertRaises(ValueError):
            m.cards(["Q: only"])
