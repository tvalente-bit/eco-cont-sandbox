import unittest

from exemplo.numeros import media, mediana, somar


class NumerosTests(unittest.TestCase):
    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)

    def test_media(self):
        self.assertEqual(media([1, 2, 3, 4]), 2.5)

    def test_media_vazia_recusa(self):
        with self.assertRaises(ValueError):
            media([])

    def test_mediana_impar(self):
        self.assertEqual(mediana([3, 1, 2]), 2)

    def test_mediana_par(self):
        self.assertEqual(mediana([1, 2, 3, 4]), 2.5)

    def test_mediana_vazia_recusa(self):
        with self.assertRaises(ValueError) as ctx:
            mediana([])
        self.assertEqual(str(ctx.exception), "mediana de sequencia vazia")


if __name__ == "__main__":
    unittest.main()
