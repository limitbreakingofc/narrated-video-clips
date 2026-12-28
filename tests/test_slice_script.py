import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "scripts"))
from slice_script import slice_script


class SliceScriptTest(unittest.TestCase):
    def test_short_script_one_chunk(self):
        self.assertEqual(len(slice_script("Uma frase curta. Outra também.")), 1)

    def test_long_script_slices_at_sentences(self):
        text = " ".join(["Palavra " * 10 + "fim."] * 6)
        chunks = slice_script(text, max_words=26)
        self.assertGreater(len(chunks), 1)
        for chunk in chunks:
            self.assertTrue(chunk.endswith("."))

    def test_no_words_lost(self):
        text = "Primeira frase aqui. Segunda frase também. Terceira fecha."
        joined = " ".join(slice_script(text, max_words=4))
        self.assertEqual(joined.split(), text.split())


if __name__ == "__main__":
    unittest.main()
