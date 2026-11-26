import unittest

from exemplo.numeros import media, somar


class NumerosTests(unittest.TestCase):
    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)

    def test_media(self):
        self.assertEqual(media([1, 2, 3, 4]), 2.5)

    def test_media_vazia_recusa(self):
        with self.assertRaises(ValueError):
            media([])


if __name__ == "__main__":
    unittest.main()
